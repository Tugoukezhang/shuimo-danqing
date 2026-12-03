/* Fixed lawful model setup through unchanged rule APIs, not a claim of
 * full human play or natural native setup. No forced HP, counts, currency,
 * victory, cat visits, marker or other game-state injection. */
'use strict';
const fs=require('node:fs'),vm=require('node:vm'),ctx=vm.createContext({console});
vm.runInContext(fs.readFileSync(0,'utf8')+';globalThis.R=Rules;',ctx);
const R=ctx.R,fixtures=[],failures=[];
const requests=[
 {id:'six-mixed',map:0,room:3,t:62,count:6},
 {id:'twelve',map:0,room:3,t:110,count:12},
 {id:'middle-six',map:9,room:1,t:null,count:6},
 {id:'edge-danger-six',map:18,room:1,t:67,count:6}
];
const ordered=['repair','brace','safe','garden','pouch','bench','power','medicine','rivets'];
for(const spec of requests){
 const {map,room,t}=spec,seed=123456+map,s=R.create(map,false,{wins:0,rounds:0,firstGuide:'done'});
 if(!R.trailCalibrate(s,'advanced',seed))throw Error('tier');
 R.seat(s,room);s.workshop=true;s.sceneUIVersion=42;
 s.rooms.forEach((r,i)=>{r.worldRoom=i;r.worldMap=map;r.layoutVersion=2});
 const actions=[];let next=0;
 const r=s.rooms[room],snap=()=>({t:s.t,food:r.food,door:r.door,hp:r.hp,shield:r.shield||0,count:s.cats.filter(c=>!c.delay&&c.hp>0&&c.room===room).length});
 function act(name,run){const before=snap();if(!run())return false;actions.push({name,before,after:snap()});return true;}
 while(s.t<=Math.min(t??100,120)&&s.status==='live'){
  if(s.t===0&&r.food>=R.stoveCost(r))act('stove',()=>R.action(s,room,'stove'));
  if(!r.door&&r.food>=R.doorCost(r))act('door',()=>R.action(s,room,'door'));
  if(r.hp<50&&R.guardianReady(s,room,'heal'))act('heal',()=>R.invokeGuardian(s,room,'heal'));
  if(r.door<55&&r.door>0&&R.guardianReady(s,room,'mend'))act('mend',()=>R.invokeGuardian(s,room,'mend'));
  if(r.hp<40&&!r.shield&&r.food>=R.shieldCost(r))act('shield',()=>R.action(s,room,'shield'));
  if(next<r.slots.length&&act('build '+ordered[next]+' slot '+next,()=>R.build(s,room,next,ordered[next])))next++;
  if((t===null&&s.t>=58&&snap().count===spec.count)||(t!==null&&s.t===t))break;
  R.second(s);
 }
 const sm=snap();
 if(s.status!=='live'||sm.count!==spec.count||(t!==null&&sm.t!==t)){failures.push({spec,seed,summary:sm,status:s.status,actions});continue;}
 fixtures.push({spec:{...spec,t:sm.t},seed,actions,summary:sm,state:s,controlled:false});
}
console.log(JSON.stringify({fixtures,failures}));
