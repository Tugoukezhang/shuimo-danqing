/* Exact paired stage7/stage8 rule behavioral gate:
 * real Rules APIs, no money/HP edits or forced outcomes. The optional new
 * observers are tested absent, collecting and throwing; all states and returns
 * must remain identical. This is a model test, not a player or device. */
'use strict';
const fs=require('node:fs'),path=require('node:path'),Module=require('node:module'),A=require('node:assert/strict');
const input=JSON.parse(fs.readFileSync(0,'utf8')),file=path.resolve(process.argv[2]),cp=x=>JSON.parse(JSON.stringify(x));
function load(code){const m=new Module(file,module);m.filename=file;m.paths=Module._nodeModulePaths(path.dirname(file));m._compile(code,file);return m.exports;}
const B=load(input.before),N=load(input.after),legacy=load(fs.readFileSync(file,'utf8'));
A.deepEqual(Object.keys(B),Object.keys(N));
const eq=(a,b,tag)=>A.equal(JSON.stringify(a),JSON.stringify(b),tag);
const counts={},names=input.observerNames;
let frozenValues=0,throws=0,invalidPayload=0;
function verifyValue(v,seen=new WeakSet()){
 if(v&&typeof v==='object'){if(seen.has(v)){invalidPayload++;return;}seen.add(v);if(!Object.isFrozen(v))invalidPayload++;frozenValues++;for(const q of Object.values(v))verifyValue(q,seen);}
}
function observer(mode){
 const fn=()=>{};fn.actorMeta=true;fn.shotResultMeta=()=>{};fn.contactResultMeta=()=>{};
 if(mode!=='absent')for(const name of names)fn[name]=(...args)=>{
   counts[mode+'/'+name]=(counts[mode+'/'+name]||0)+1;
   if(mode==='throw'){throws++;throw Error('controlled observer throw after committed mutation');}
   args.forEach(v=>verifyValue(v));
 };
 return fn;
}
function initial(R,map,tier,seed,room,old=false){
 const s=R.create(map,false,{wins:0,rounds:0,firstGuide:'done',muted:true});
 if(!old)A(R.trailCalibrate(s,tier,seed));
 A(R.seat(s,room)!==false);A.equal(s.status,'live');A.equal(s.player,room);
 s.workshop=true;s.sceneUIVersion=42;
 s.rooms.forEach((r,i)=>{r.worldRoom=i;r.worldMap=map;r.layoutVersion=s.layoutVersion||1;});
 return s;
}
const strategies=[
 ['spray','repair','power','ice','broth','garden','relay','pulley','bento'],
 ['spray','garden','relay','broth','power','ice','repair','pump','basket'],
 ['spray','aegis','valve','power','ice','repair','broth','relay','cart']
];
function policy(R,s,order){
 const i=s.player,r=s.rooms[i],ret=[];
 if(!r.door)ret.push(R.action(s,i,'door'));
 if(r.hp<45)ret.push(R.invokeGuardian(s,i,'heal'));
 if(r.door&&r.door<45)ret.push(R.invokeGuardian(s,i,'mend'));
 if(r.hp<36&&!r.shield)ret.push(R.action(s,i,'shield'));
 if(s.t<18&&r.stove<2&&r.food>=R.stoveCost(r))ret.push(R.action(s,i,'stove'));
 const want=order.find(k=>!R.levels(r,k)),j=r.slots.indexOf(null);
 if(want&&j>=0)ret.push(R.build(s,i,j,want));
 if(j<0){const k=r.slots.findIndex(x=>x?.type==='spray'&&x.level<3);if(k>=0)ret.push(R.build(s,i,k,'spray'));}
 if(s.t===4)ret.push(R.finance(s,false));
 if(s.t>20&&s.debt&&r.food>=s.debt)ret.push(R.finance(s,true));
 return ret;
}
const cases=[];
function pair(map,tier,policyIndex,seed,old=false){
 const room=map%4,raw=old?initial(legacy,map,tier,seed,room,true):initial(B,map,tier,seed,room);
 if(old)for(let i=0;i<9;i++)legacy.second(raw);
 const a=B.restore(cp(raw)),b=N.restore(cp(raw)),c=N.restore(cp(raw)),d=N.restore(cp(raw));
 eq(a,b,'initial');eq(a,c,'initial with observer');eq(a,d,'initial throwing observer');
 let ticks=0;
 while(a.status==='live'&&a.t<120){
  const x=policy(B,a,strategies[policyIndex]),y=policy(N,b,strategies[policyIndex]),z=policy(N,c,strategies[policyIndex]),q=policy(N,d,strategies[policyIndex]);
  eq(x,y,'return');eq(x,z,'return');eq(x,q,'return');
  eq(a,b,'before beat');eq(a,c,'before beat');eq(a,d,'before beat');
  B.second(a,observer('absent'));N.second(b,observer('absent'));N.second(c,observer('collect'));N.second(d,observer('throw'));
  eq(a,b,'after beat');eq(a,c,'after observed beat');eq(a,d,'after throwing observer');ticks++;
  if(ticks%17===0){const oldRestored=B.restore(cp(a)),newRestored=N.restore(cp(c));eq(oldRestored,newRestored,'new restore parity');}
 }
 cases.push({map,tier,seed,policyIndex,old,ticks,result:a.status,time:a.t,marker:raw.freezeRuleVersion??null});
}
for(let map=0;map<27;map++)for(let j=0;j<3;j++)pair(map,j===0?'novice':j===1?'standard':'advanced',j,123456+map*31+j);
for(const map of [0,9,18])pair(map,'classic',map%3,928731,true);
A.equal(cases.length,84);A.equal(invalidPayload,0,'Observer payload is mutable');
for(const name of names){A((counts['collect/'+name]||0)>0,'no actual coverage '+name);A.equal(counts['collect/'+name],counts['throw/'+name],name);}
console.log(JSON.stringify({scope:'84 legal model histories, not human play; before/after four independent states, observer throws controlled',cases:cases.length,ticks:cases.reduce((n,x)=>n+x.ticks,0),oldCases:cases.filter(x=>x.old).length,wins:cases.filter(x=>x.result==='won').length,losses:cases.filter(x=>x.result==='lost').length,counts,frozenValues,throws,exact:true}));
