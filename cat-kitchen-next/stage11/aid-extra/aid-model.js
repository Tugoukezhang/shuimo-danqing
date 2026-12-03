'use strict';
const assert=require('node:assert/strict'),fs=require('node:fs'),Module=require('node:module'),path=require('node:path'),{createHash}=require('node:crypto');
const file=path.resolve(process.argv[2]),inJSON=JSON.parse(fs.readFileSync(0,'utf8')),sha=x=>createHash('sha256').update(typeof x==='string'?x:JSON.stringify(x)).digest('hex'),copy=x=>JSON.parse(JSON.stringify(x));
assert.equal(sha(inJSON.before),'8e91bde3ddbf76029493b14f2ae2b2e43501c01295b762400313e3a6fe25a941');
function load(src){const m=new Module(file,module);m.filename=file;m.paths=Module._nodeModulePaths(path.dirname(file));m._compile(src,file);return m.exports;}
const R=load(inJSON.before),A=load(inJSON.after),Old=require(file),out=[];
function deepFrozen(v){return !v||typeof v!=='object'||Object.isFrozen(v)&&Object.values(v).every(deepFrozen);}
function run(name,pre,room,slot,type,expected,success){
 const before=R.restore(copy(pre)),no=A.restore(copy(pre)),good=A.restore(copy(pre)),bad=A.restore(copy(pre)),getter=A.restore(copy(pre)),records=[];
 const prev=copy(good),r0=R.build(before,room,slot,type),r1=A.build(no,room,slot,type),r2=A.build(good,room,slot,type,{manualAidResultMeta(d){assert(deepFrozen(d));records.push(d);}}),r3=A.build(bad,room,slot,type,{manualAidResultMeta(){throw Error('observer fault');}}),r4=A.build(getter,room,slot,type,{get manualAidResultMeta(){throw Error('getter fault');}});
 for(const r of [r0,r1,r2,r3,r4])assert.equal(r,success,name);
 for(const s of [no,good,bad,getter])assert.deepEqual(s,before,name);
 assert.equal(Object.hasOwn(before,'freezeRuleVersion'),Object.hasOwn(pre,'freezeRuleVersion'));
 assert.equal(records.length,expected?1:0,name);
 if(expected){
  const d=records[0];assert.equal(d.t,pre.t);assert.equal(d.mechanism,'trowel');assert.equal(d.sourceRoom,room);assert.equal(d.targetRoom,room);assert.equal(d.target,'door');assert.equal(d.stage,'manual-aid');
  assert.equal(d.before,prev.rooms[room].door);assert.equal(d.after,good.rooms[room].door);assert.equal(d.gain,expected.gain);assert.deepEqual(d.sourceSlots,expected.sourceSlots);assert.equal(d.constructionSlot,slot);
  assert.equal(d.fromLevel,prev.rooms[room].slots[slot]?.level??0);assert.equal(d.toLevel,good.rooms[room].slots[slot].level);assert.equal(d.paidFood,prev.rooms[prev.player].food-good.rooms[good.player].food);
 }
 out.push({name,success,exactState:true,before:sha(prev),after:sha(before),receipt:records[0]||null,throwsParity:true,legacy:!Object.hasOwn(pre,'freezeRuleVersion')});
}
const src=(slot,level)=>({slot,type:'trowel',level});
for(const tag of ['new','old']){const f=inJSON.fixtures[tag];
 run(tag+' natural ally upgrade',f.pre,f.ally,0,'trowel',{gain:4,sourceSlots:[src(0,1)]},true);
 // Same history, real upgraded trowel and remaining25 cannot pay69.
 run(tag+' real insufficient funds',f.post,f.ally,0,'trowel',null,false);
 // Own purchase cannot trigger allied perk even with donor installation.
 const own=f.pre.rooms[f.own],j=own.slots.indexOf(null);assert(j>=0);
 run(tag+' own build not aid',f.pre,f.own,j,'trowel',null,true);
}
function start(legacy,map=0,own=2){const B=legacy?Old:R,s=B.create(map,true,{wins:0,rounds:0});B.seat(s,own);s.workshop=true;s.sceneUIVersion=42;s.rooms.forEach((r,i)=>r.worldRoom=i);assert(B.finance(s,false));return {B,s};}
for(const legacy of [false,true]){
 const {B,s}=start(legacy),r=s.rooms[3];assert.equal(r.door,90);run('full door first trowel '+legacy,R.restore(copy(s)),3,0,'trowel',null,true);
 assert(B.build(s,3,0,'trowel'));run('full door with trowel '+legacy,R.restore(copy(s)),3,0,'trowel',null,true);
}
for(const legacy of [false,true]){
 const ownId=legacy?2:1,allyId=ownId+1,{B,s}=start(legacy,legacy?0:2,ownId);let count=0,upgraded=false,found=false;if(!legacy){assert(B.build(s,allyId,0,'trowel'));count++;}assert(B.build(s,ownId,0,'spray'));
 while(s.t<110&&s.status==='live'){
  const own=s.rooms[ownId],ally=s.rooms[allyId],lv=own.slots[0].level;
  if(count<3){let j=ally.slots.indexOf(null);if(j>=0&&B.build(s,allyId,j,'trowel'))count++;}
  if(!upgraded&&count>=2&&B.build(s,allyId,0,'trowel'))upgraded=true;
  if(ally.door>0&&ally.door<90&&ally.slots[0]?.type==='trowel'&&own.food>=B.constructionCost(ally,0,'trowel',ally.slots[0].level+1)&&count===3){
   const slots=ally.slots.flatMap((v,j)=>v?.type==='trowel'?[src(j,v.level)]:[]);assert.equal(slots.length,3);assert(slots.reduce((n,v)=>n+4*v.level,0)>90-ally.door);
   run('natural multi-source capped '+legacy,R.restore(copy(s)),allyId,0,'trowel',{gain:90-ally.door,sourceSlots:slots},true);found=true;break;
  }
  if(lv<5&&own.food>=B.constructionCost(own,0,'spray',lv+1))B.build(s,ownId,0,'spray');if(own.door<20&&own.door>0)B.action(s,ownId,'shield');B.second(s);
 }
 assert(found,'natural capped history '+legacy);
}
console.log(JSON.stringify({beforeRulesSHA:sha(inJSON.before),afterRulesSHA:sha(inJSON.after),cases:out,summary:{cases:out.length,parityComparisons:out.length*4,immutableReceipts:out.filter(v=>v.receipt).length,scope:'actual legal Rules history, no assigned resources/HP; callback omitted/collected/throws/getter throws'}}));
