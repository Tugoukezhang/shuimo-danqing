/* Exact Stage10/11 rule parity. Optional observers only, no state injection.
 * Real legal model histories across all maps, old save and manual API calls.
 * New observer values must be deeply immutable; a throwing presentation
 * callback cannot change committed rules or save. */
'use strict';
const fs=require('node:fs'),path=require('node:path'),Module=require('node:module'),A=require('node:assert/strict');
const input=JSON.parse(fs.readFileSync(0,'utf8')),file=path.resolve(process.argv[2]),cp=x=>JSON.parse(JSON.stringify(x));
function load(code){const m=new Module(file,module);m.filename=file;m.paths=Module._nodeModulePaths(path.dirname(file));m._compile(code,file);return m.exports;}
const B=load(input.before),N=load(input.after),L=load(fs.readFileSync(file,'utf8'));
A.deepEqual(Object.keys(B),Object.keys(N));
const eq=(a,b,tag)=>A.equal(JSON.stringify(a),JSON.stringify(b),tag);
const names=['repairResultMeta','productionResultMeta',...input.newNames],novel=new Set(input.newProductionKinds||[]);
const counts={},kindCounts={};let frozen=0,invalid=0,throws=0;
function verify(v,seen=new WeakSet()){
 if(v&&typeof v==='object'){if(seen.has(v)){invalid++;return;}seen.add(v);if(!Object.isFrozen(v))invalid++;frozen++;for(const q of Object.values(v))verify(q,seen);}
}
function observer(mode,log){
 if(mode==='absent')return undefined;
 const f=()=>{};f.actorMeta=true;f.shotResultMeta=()=>{};f.contactResultMeta=()=>{};
 for(const n of names)f[n]=(...args)=>{
  counts[mode+'/'+n]=(counts[mode+'/'+n]||0)+1;
  if(n==='productionResultMeta'){const k=args[0]?.kind;kindCounts[mode+'/'+k]=(kindCounts[mode+'/'+k]||0)+1;}
  if(mode==='throw'){throws++;throw Error('controlled observer failure');}
  for(const v of args)verify(v);
  if(log&&(n==='repairResultMeta'||n==='productionResultMeta'&&!novel.has(args[0]?.kind)))log.push([n,...args]);
 };
 return f;
}
function init(R,map,tier,seed,room,old=false){
 const s=R.create(map,false,{wins:0,rounds:0,firstGuide:'done',muted:true});
 if(!old)A(R.trailCalibrate(s,tier,seed));
 if(old)s.openingCat='擀面猫';
 A(R.seat(s,room)!==false);A.equal(s.status,'live');A.equal(s.player,room);
 s.workshop=true;s.sceneUIVersion=42;s.rooms.forEach((r,i)=>{r.worldRoom=i;r.worldMap=map;r.layoutVersion=s.layoutVersion||1});
 return s;
}
const orders=[
 ['spray','repair','power','ice','dynamo','gutter','thimble','broth','garden'],
 ['spray','garden','relay','broth','bandage','glaze','pickle','power','ice'],
 ['thimble','spray','aegis','valve','power','ice','gutter','dynamo','repair']
];
function policy(R,s,order,v){
 const i=s.player,r=s.rooms[i],ret=[];
 if(!r.door)ret.push(R.action(s,i,'door',v));
 if(r.hp<45)ret.push(R.invokeGuardian(s,i,'heal',v));
 if(r.door&&r.door<45)ret.push(R.invokeGuardian(s,i,'mend',v));
 if(r.hp<36&&!r.shield)ret.push(R.action(s,i,'shield',v));
 if(s.cats.some(c=>c.room===i&&c.dig>0))ret.push(R.action(s,i,'net',v));
 if(s.t%7===0)ret.push(R.invokeGuardian(s,i,'chill',v));
 if(s.t<18&&r.stove<2&&r.food>=R.stoveCost(r))ret.push(R.action(s,i,'stove',v));
 const want=order.find(k=>!R.levels(r,k)),j=r.slots.indexOf(null);
 if(want&&j>=0)ret.push(R.build(s,i,j,want,v));
 if(j<0){const k=r.slots.findIndex(x=>x?.type==='spray'&&x.level<3);if(k>=0)ret.push(R.build(s,i,k,'spray',v));}
 if(s.t===4)ret.push(R.finance(s,false));
 if(s.t>25&&s.debt&&r.food>=s.debt)ret.push(R.finance(s,true));
 // Legal attempted allied aid using public API, never direct inventory edits.
 if(s.t>30&&s.t%4===0){
  const j=(i+1)%4,ally=s.rooms[j],slot=ally.slots.findIndex(x=>x?.type==='trowel');
  if(ally.hp&&r.food>40){
   if(slot<0){const free=ally.slots.indexOf(null);if(free>=0)ret.push(R.build(s,j,free,'trowel',v));}
   else if(ally.door>0&&ally.door<90&&ally.slots[slot].level<R.maxLevel('trowel'))ret.push(R.build(s,j,slot,'trowel',v));
  }
 }
 return ret;
}
const cases=[];
function pair(map,tier,j,seed,old=false){
 const room=map%4,raw=old?init(L,map,tier,seed,room,true):init(B,map,tier,seed,room);
 if(old)for(let i=0;i<9;i++)L.second(raw);
 const a=B.restore(cp(raw)),b=N.restore(cp(raw)),c=N.restore(cp(raw)),d=N.restore(cp(raw));eq(a,b,'initial');eq(a,c,'initial');eq(a,d,'initial');
 let ticks=0;
 while(a.status==='live'&&a.t<120){
  const l0=[],l1=[],o0=observer('baseline',l0),o1=observer('collect',l1),bad=observer('throw');
  const x=policy(B,a,orders[j],o0),y=policy(N,b,orders[j]),z=policy(N,c,orders[j],o1),q=policy(N,d,orders[j],bad);
  eq(x,y,'return absent');eq(x,z,'return observed');eq(x,q,'return throwing');
  eq(a,b,'before beat absent');eq(a,c,'before beat observed');eq(a,d,'before beat throwing');
  B.second(a,o0);N.second(b);N.second(c,o1);N.second(d,bad);
  eq(a,b,'after beat absent');eq(a,c,'after beat observed');eq(a,d,'after beat throwing');
  eq(l0,l1,'exact prior Stage8 receipts unchanged (novel kinds excluded)');ticks++;
  if(ticks%17===0)eq(B.restore(cp(a)),N.restore(cp(c)),'restore');
 }
 cases.push({map,tier,j,seed,old,ticks,result:a.status,time:a.t,marker:raw.freezeRuleVersion??null});
}
for(let map=0;map<27;map++)for(let j=0;j<3;j++)pair(map,j===0?'novice':j===1?'standard':'advanced',j,133456+map*31+j);
for(const map of [0,9,18])pair(map,'classic',map%3,928731,true);
A.equal(cases.length,84);A.equal(invalid,0,'non-frozen observer values');
for(const n of names)A.equal(counts['collect/'+n]||0,counts['throw/'+n]||0,n);
console.log(JSON.stringify({scope:'84 legal paired models, actual rules API, not human play; existing observer receipts exact; manual and automatic callbacks absent, collecting, throwing',cases:cases.length,ticks:cases.reduce((n,x)=>n+x.ticks,0),oldCases:cases.filter(x=>x.old).length,wins:cases.filter(x=>x.result==='won').length,losses:cases.filter(x=>x.result==='lost').length,counts,kindCounts,frozen,throws,exact:true}));
