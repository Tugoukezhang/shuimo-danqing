'use strict';
// In-memory exact old/new Rules and real fixture states only.
const A=require('node:assert/strict'),fs=require('node:fs'),vm=require('node:vm'),path=require('node:path'),Module=require('node:module'),sha=x=>require('node:crypto').createHash('sha256').update(typeof x==='string'?x:JSON.stringify(x)).digest('hex');
const {old,next,fixtures,presentation,repairFeedback}=JSON.parse(fs.readFileSync(0,'utf8')),host=path.resolve(process.argv[2]);
A.equal(sha(old),'8e91bde3ddbf76029493b14f2ae2b2e43501c01295b762400313e3a6fe25a941');
function load(s){const m=new Module(host,module);m.filename=host;m.paths=Module._nodeModulePaths(path.dirname(host));m._compile(s,host);return m.exports;}
const B=load(old),C=load(next),cp=x=>JSON.parse(JSON.stringify(x)),frozen=v=>!v||typeof v!=='object'||Object.isFrozen(v)&&Object.values(v).every(frozen);
const expected={
 'heal-glaze-bandage-pickle':[['glaze','door',0,78,81,[0]],['bandage','chef',1,47,51,[1]],['pickle','food',0,39,42,[2]]],
 'chapter-bandage-plus-perk17':[['bandage','chef',1,38,42,[0]],['perk17','chef',1,42,48,[]],['pickle','food',0,94,97,[1]]],
 'mend-pickle':[['pickle','food',0,96,99,[1]]],
 'heal-full-door-no-ally':[],
 'chill-pickle':[['pickle','food',0,120,123,[0]]],
};
const simplify=d=>[d.mechanism,d.target,d.targetRoom,d.before,d.after,d.sourceSlots.map(v=>v.slot)];
const cases=[];let allReceipts={};
for(const f of fixtures){
 const l=cp(f.pre);A(B.invokeGuardian(l,0,f.kind));A.deepEqual(l,f.post);
 const r=cp(f.pre),got=[];A(C.invokeGuardian(r,0,f.kind,{guardianExtraMeta(d){A(frozen(d));got.push(d)}}));A.deepEqual(l,r);
 A.deepEqual(got.map(simplify),expected[f.name]);A(got.every(v=>v.t===f.pre.t&&v.sourceRoom===0&&v.castKind===f.kind&&v.gain===v.after-v.before));
 for(const visual of [undefined,null,{}, {guardianExtraMeta(){throw Error('expected test')}}, {get guardianExtraMeta(){throw Error('expected getter')}}, {guardianExtraMeta(d){d.gain=999;}}]){
  const s=cp(f.pre);A(C.invokeGuardian(s,0,f.kind,visual));A.deepEqual(s,l);
 }
 const failed=cp(r),reject=[];A.equal(B.invokeGuardian(l,0,f.kind),false);A.equal(C.invokeGuardian(failed,0,f.kind,{guardianExtraMeta:d=>reject.push(d)}),false);A.deepEqual(l,failed);A.deepEqual(reject,[]);
 allReceipts[f.name]=got;cases.push({name:f.name,resultSHA:sha(r),receipts:got,sameNoObserver:true,throwGetterParity:true,rejectedEmitsNone:true});
}
// True second manual cast in same rule-second, preserving two distinct cast
// stages; actual capped glaze+ally heal and later primary mend/pickle.
const f=fixtures.find(v=>v.name==='heal-glaze-bandage-pickle'),bs=cp(f.pre),cs=cp(f.pre),double=[];
for(const kind of ['heal','mend']){
 A(B.invokeGuardian(bs,0,kind));const got=[];A(C.invokeGuardian(cs,0,kind,{guardianExtraMeta:d=>got.push(d)}));A.deepEqual(bs,cs);double.push(got);
}
A.equal(double[0].length,3);A.equal(double[1].length,1);A.equal(double[1][0].mechanism,'pickle');A.equal(double[0][0].t,double[1][0].t);
// Actual additional legal pickle device: all source slots observed, not
// falsely singled out. Do not manually assign food/HP for this boundary.
const b2=cp(f.pre),c2=cp(f.pre),newSlot=b2.rooms[0].slots.findIndex(v=>!v);
A(B.build(b2,0,newSlot,'pickle'));A(C.build(c2,0,newSlot,'pickle'));A.deepEqual(b2,c2);const multiple=[];
A(B.invokeGuardian(b2,0,'heal'));A(C.invokeGuardian(c2,0,'heal',{guardianExtraMeta:d=>multiple.push(d)}));A.deepEqual(b2,c2);
const p=multiple.find(v=>v.mechanism==='pickle');A.deepEqual(p.sourceSlots.map(v=>v.slot),[2,newSlot]);A.equal(p.gain,6);
const ctx=vm.createContext({});vm.runInContext(presentation+'\n'+repairFeedback+'\n;globalThis.present=KitchenGuardianExtraView;globalThis.rep=KitchenRepairFeedback;',ctx);
const view=ctx.present.create(),repair=ctx.rep.create(),emits=[];
const deliver=(r,sites,now)=>{emits.push({r,sites});repair.receive(r,now,{x:10+r.targetRoom,y:12},sites.map(v=>({room:r.sourceRoom,slot:v.slot,point:{x:v.slot,y:1}})));};
view.commit(allReceipts['chapter-bandage-plus-perk17'],100,deliver);
let q=repair.visible(150);A.equal(q.length,1);A.equal(q[0].targetRoom,1);A.deepEqual(Array.from(q[0].receipts,v=>v.mechanism),['bandage','perk17']);A.equal(q[0].source,null);A.equal(q[0].receipts.reduce((n,v)=>n+v.gain,0),10);
A.equal(view.pickle(0,150).slot,1);A.equal(view.pickle(0,520),null);
A.equal(repair.visible(440).length,0);
view.clear();repair.clear();emits.length=0;
view.commit(double[0],200,deliver);view.commit(double[1],210,deliver);
A.equal(repair.visible(250).length,2);A(repair.visible(250).every(v=>v.stage==='guardian-extra:1'));A.equal(view.pickle(0,250).receipt.before,42);
A.equal(view.choices([{kind:'power',rank:4}],0,0,true,250)[0].kind,'power');A.equal(view.choices([{kind:'stove',rank:1}],0,0,true,250)[0].kind,'pickle');
A.equal(view.choices([{kind:'power',rank:4},{kind:'stove',rank:1}],0,0,false,250).length,2);
view.commit(multiple,300,deliver);A.equal(view.pickle(0,330).slot,null);
view.clear();repair.clear();A.equal(view.pickle(0,335),null);A.equal(repair.visible(335).length,0);
console.log(JSON.stringify({baseline:sha(old),candidate:sha(next),cases,actualSameSecondCasts:double.map(v=>v.map(simplify)),multipleSourceActual:multiple.map(simplify),presentation:{groupedTarget:true,ambiguousSourceSuppressed:true,expiryClear:true,primaryExcluded:true,normalFlowCap:true,criticalFlowPriority:true}}));
