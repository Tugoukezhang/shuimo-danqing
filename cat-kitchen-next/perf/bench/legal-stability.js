/* One bounded legal-policy search for durable stress fixtures; no score or
 * performance data enters selection. Same map0/room3/advanced seed123456.
 * Cats, HP, time, result, and rule fields are never assigned by the search. */
const fs=require('node:fs'),vm=require('node:vm'),ctx=vm.createContext({console});
vm.runInContext(fs.readFileSync(0,'utf8')+'\n;globalThis.R=Rules;',ctx);
const R=ctx.R,seed=123456,map=0,room=3;
const variants=[
 {name:'original',order:['repair','brace','safe','garden','pouch','bench','power','medicine'],shieldAt:null,healBelow:50,upgrade:false},
 {name:'proactive',order:['repair','brace','safe','garden','pouch','bench','power','medicine'],shieldAt:42,healBelow:50,upgrade:false},
 {name:'broth-aegis',order:['repair','brace','broth','garden','aegis','bench','power','medicine'],shieldAt:42,healBelow:50,upgrade:false},
 {name:'durable',order:['repair','brace','broth','aegis','medicine','garden','bench','power'],shieldAt:34,healBelow:58,upgrade:true}
];
const copy=s=>JSON.parse(JSON.stringify(s));
const summarize=s=>{const all=s.cats.filter(c=>!c.delay&&c.hp>0),local=all.filter(c=>c.room===room),r=s.rooms[room];
 return {t:s.t,status:s.status,local:local.length,total:all.length,near:local.filter(c=>!c.walk).length,door:r.door,hp:r.hp,food:r.food,shield:r.shield,
  cats:local.map(c=>({kind:c.kind,hp:c.hp,maxHp:c.maxHp,rank:c.trailRank,captain:!!c.trailCaptain,walk:c.walk,inside:!!c.inside})),
  slots:r.slots,shots:s.shots?.length??0,contacts:s.contacts?.length??0};};
const attempts=[],winners={};
for(const v of variants){
 const s=R.create(map,false,{wins:0,rounds:0,firstGuide:'done'});
 if(!R.trailCalibrate(s,'advanced',seed))throw Error('tier');R.seat(s,room);s.workshop=true;s.sceneUIVersion=42;
 s.rooms.forEach((r,i)=>{r.worldRoom=i;r.worldMap=map;r.layoutVersion=2});
 const actions=[],candidateInfo=[];let next=0;
 function act(name,fn){const r=s.rooms[room],a={food:r.food,door:r.door,hp:r.hp};if(!fn())return false;actions.push({t:s.t,name,before:a,after:{food:r.food,door:r.door,hp:r.hp}});return true}
 for(let k=0;k<=115&&s.status==='live';k++){
  const r=s.rooms[room];
  if(k===0)act('stove',()=>R.action(s,room,'stove'));
  if(!r.door&&r.food>=R.doorCost(r))act('door',()=>R.action(s,room,'door'));
  if(r.hp<v.healBelow&&R.guardianReady(s,room,'heal'))act('heal',()=>R.invokeGuardian(s,room,'heal'));
  if(r.door<55&&r.door>0&&R.guardianReady(s,room,'mend'))act('mend',()=>R.invokeGuardian(s,room,'mend'));
  if(!r.shield&&r.food>=R.shieldCost(r)&&(r.hp<40||v.shieldAt!==null&&s.t>=v.shieldAt))act('shield',()=>R.action(s,room,'shield'));
  if(next<r.slots.length&&act('build '+v.order[next]+' slot '+next,()=>R.build(s,room,next,v.order[next])))next++;
  if(v.upgrade&&next>=r.slots.length){
   for(const type of ['broth','repair','aegis','medicine']){
    const j=r.slots.findIndex(x=>x?.type===type&&x.level<2);
    if(j>=0&&r.food>=Math.max(25,R.constructionCost(r,j,type,r.slots[j].level+1)+12)){act('upgrade '+type,()=>R.build(s,room,j,type));break}
   }
  }
  const sum=summarize(s);
  if([6,12].includes(sum.local)){
   const z=R.restore(copy(s)),continuation=[];
   for(let i=0;i<5&&z.status==='live';i++){R.second(z);continuation.push(summarize(z))}
   const ok=continuation.length===5&&continuation.every(x=>x.status==='live'&&x.local>=sum.local);
   candidateInfo.push({t:sum.t,local:sum.local,hp:sum.hp,shield:sum.shield,ok,tail:continuation.map(x=>[x.t,x.status,x.local,x.hp,x.door])});
   const id=sum.local===6?'six':'twelve';
   // First acceptable candidate in fixed policy order and earliest natural t.
   if(ok&&!winners[id])winners[id]={spec:{id,map,room,t:s.t,count:sum.local},seed,policy:v.name,actions:copy(actions),summary:sum,state:copy(s),continuation};
  }
  if(k===115)break;R.second(s);
 }
 attempts.push({policy:v,ended:{t:s.t,status:s.status},candidates:candidateInfo});
 if(winners.six&&winners.twelve)break;
}
console.log(JSON.stringify({criteria:'First in fixed policy order, earliest time; at least five rule ticks remain live and local count >= initial. No performance data used.',attempts,fixtures:Object.values(winners)}));
