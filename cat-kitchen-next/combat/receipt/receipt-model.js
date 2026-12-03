'use strict';
// Controlled dense fixtures are explicitly derived from real spawn templates.
// Not natural six-/twelve-wave gameplay; no rule constants are changed.
const fs=require('node:fs'),path=require('node:path'),Module=require('node:module'),A=require('node:assert/strict'),{createHash}=require('node:crypto');
const hostPath=path.resolve(process.argv[2]||'R50-restored-clean/wechat/rules.js');
const aidDir=path.resolve(process.argv[3]||'kitchen-next-20261203/restore-git-4a2830f/aid');
const orig=fs.readFileSync(hostPath,'utf8'),aid=require(path.join(aidDir,'r50-aid-adapter'));
const old=aid.applyR50(orig,fs.readFileSync(path.join(aidDir,'aid-priority.js'),'utf8'));
const P=require('./r50-receipt-adapter'),moduleText=fs.readFileSync(path.join(__dirname,'battle-receipt.js'),'utf8'),composed=P.applyReceipts(old,moduleText);
const sha=x=>createHash('sha256').update(typeof x==='string'?x:JSON.stringify(x)).digest('hex'),cp=x=>JSON.parse(JSON.stringify(x)),equal=(a,b)=>A.deepEqual(cp(a),cp(b));
A.equal(P.revertReceipts(composed,moduleText),old);A.throws(()=>P.applyReceipts(composed,moduleText),/hash/);A.throws(()=>P.applyReceipts(old+'\n',moduleText),/hash/);
function load(src){const m=new Module(hostPath,module);m.filename=hostPath;m.paths=Module._nodeModulePaths(path.dirname(hostPath));m._compile(src,hostPath);return m.exports;}
const B=load(old),N=load(composed);equal(Object.keys(B),Object.keys(N));
function classic(R,scene=true){
 const s=R.create(0,false,{wins:0,rounds:0});R.seat(s,0);
 if(scene){s.rooms.forEach((r,i)=>{r.worldRoom=i;});s.workshop=true;s.sceneUIVersion=42;}
 return s;
}
function trail(R,tier='standard'){
 const s=R.create(0,false,{wins:0,rounds:0});A(R.trailCalibrate(s,tier,101));R.trailLobbyInit(s);A(R.trailLobbyAim(s,3));
 for(let i=0;i<100&&s.status==='seat';i++)R.trailLobbyStep(s,.08);
 A.equal(s.player,0);s.rooms.forEach((r,i)=>r.worldRoom=i);s.workshop=true;s.sceneUIVersion=42;delete s.foyer;return s;
}
const spawnEvidence={};
function template(kind){
 if(spawnEvidence[kind])return cp(spawnEvidence[kind].cat);
 const s=classic(B);s.openingCat=kind;for(let i=0;i<30;i++)B.second(s);
 const cat=s.cats.find(c=>c.kind===kind&&c.room===0);A(cat,kind);
 spawnEvidence[kind]={source:'actual classic R50 R.create/seat + valid opening choice + 30 normal seconds',spawnT:s.t,cat:cp(cat)};
 return cp(cat);
}
function setCrowd(s,kinds,opts={}){
 // Only controlled arrival facts are set here. No invented power flags.
 // Charge flags are obtained by a real following attack beat.
 s.cats=kinds.map((kind,i)=>{const c=template(kind);Object.assign(c,{room:0,walk:0,delay:0,stun:0,inside:!!opts.inside});if(opts.hp!==undefined)c.hp=opts.hp;return c;});
}
function runStep(R,s,full){
 const pre=[],oldShots=[],contacts=[],shots=[],refs=[],shotRefs=[];
 const f=e=>{const {actor,...rest}=e;oldShots.push({...cp(rest),actorIndex:s.cats.indexOf(actor),actor:actor?cp(actor):null});if(full)shotRefs.push({event:e,actor});};
 f.actorMeta=true;f.contactMeta=(actor,mark)=>{pre.push({actorIndex:s.cats.indexOf(actor),mark:cp(mark),actor:cp(actor)});if(full)refs.push({actor,mark});};
 if(full){
  f.contactResultMeta=(actor,mark,detail)=>{const i=detail.index,early=refs[i];A(early&&early.actor===actor&&early.mark===mark);A.equal(mark,s.contacts[i]);A.equal(s.cats.indexOf(actor),pre[i].actorIndex);contacts.push({...cp(detail),actorIndex:pre[i].actorIndex});};
  f.shotResultMeta=(actor,event,detail)=>{const i=detail.index,early=shotRefs[i];A(early&&early.event===event&&early.actor===actor);A.equal(s.cats.indexOf(actor),oldShots[i].actorIndex);shots.push({...cp(detail),actorIndex:oldShots[i].actorIndex});};
 }
 R.second(s,f);
 if(full){A.equal(contacts.length,refs.length);A.equal(shots.length,shotRefs.length);contacts.forEach((d,i)=>{d.actorStillPresent=s.cats.includes(refs[i].actor);d.finalActorHp=refs[i].actor.hp;A.equal(d.legacyTarget,s.contacts[i].target);});shots.forEach((d,i)=>d.actorStillPresent=s.cats.includes(shotRefs[i].actor));}
 return {pre,oldShots,contacts,shots,stateSHA:sha(s),status:s.status,final:{t:s.t,hp:s.rooms[0].hp,door:s.rooms[0].door,shield:s.rooms[0].shield,barrier:s.rooms[0].barrier??0,cats:s.cats.length}};
}
function pair(tag,raw,beats=1){
 const a=B.restore(cp(raw)),b=N.restore(cp(raw)),plain=N.restore(cp(raw));equal(a,b);const rows=[];
 for(let k=0;k<beats;k++){
  const x=runStep(B,a,false),y=runStep(N,b,true);N.second(plain);
  equal(a,b);equal(a,plain);equal(x.pre,y.pre);equal(x.oldShots,y.oldShots);
  rows.push(y);
 }
 return {tag,fixture:'controlled arrived crowd from actual spawn templates; exact same saved model state',initialSHA:sha(raw),rows,exactState:true,legacyPreCallbacksExact:true,noObserverExact:true};
}
const cases=[];
const oranges=n=>Array(n).fill('橘猫');
{
 const s=classic(B);setCrowd(s,oranges(6));const v=pair('six-ordinary-door',s);const d=v.rows[0].contacts;A.equal(d.length,6);A(d.every(x=>x.appliedDamage===12&&x.attackKind==='normal'&&x.nominalTarget==='door'));A.equal(v.rows[0].final.door,18);cases.push(v);
}
{
 const s=classic(B,false);setCrowd(s,oranges(12));const v=pair('twelve-legacy-door-break-then-chef',s);const d=v.rows[0].contacts;A.equal(d.length,12);A.equal(d[7].doorBroken,true);A.equal(d[7].appliedDamage,6);A.equal(d[8].nominalTarget,'chef');A.equal(d[8].before.hp,65);A.equal(v.rows[0].final.hp,29);cases.push(v);
}
{
 const s=classic(B,true);setCrowd(s,oranges(12));const v=pair('twelve-scene-door-break-outsiders-entry-delay',s);const d=v.rows[0].contacts;A.equal(d.length,8);A.equal(d[7].doorBroken,true);A.equal(v.rows[0].final.hp,65);cases.push(v);
}
{
 const s=classic(B);s.rooms[0].hp=17;setCrowd(s,Array(6).fill('长舌猫'));const v=pair('fatal-chef-last-committed-contact',s);const d=v.rows[0].contacts;A.equal(d.length,2);A(d[1].fatalChef);A.equal(d[1].appliedDamage,8);A.equal(d[1].ruleDamage,9);A.equal(d[1].actorStillPresent,false);A.equal(v.rows[0].status,'lost');A.equal(v.rows[0].final.cats,0);cases.push(v);
}
{
 const s=classic(B);A(B.action(s,0,'shield'));setCrowd(s,['橘猫','长舌猫','橘猫','长舌猫','橘猫','长舌猫']);const v=pair('active-shield-real-protected-door-and-chef',s);const d=v.rows[0].contacts;A.equal(d.length,6);A(d.every(x=>x.activeShield&&x.actualTarget==='shield'&&x.appliedDamage===0&&x.ruleDamage===null));A.deepEqual([...new Set(d.map(x=>x.nominalTarget))],['door','chef']);A.equal(v.rows[0].final.shield,d[0].before.shield-1);cases.push(v);
}
{
 const s=classic(B);A(B.finance(s,false));A(B.build(s,0,0,'valve'));A(B.build(s,0,0,'valve'));for(let j=0;j<3;j++)B.second(s);setCrowd(s,['长舌猫',...oranges(5)]);const v=pair('valve-fully-blocks-chef-then-real-door-hit',s);const d=v.rows[0].contacts;A.equal(d[0].nominalTarget,'chef');A.equal(d[0].actualTarget,'shield');A.equal(d[0].valveReduction,9);A(d[0].valveUsed);A.equal(v.rows[0].pre[0].mark.target,'chef');A.equal(d[0].legacyTarget,'shield');A.equal(d[1].appliedDamage,12);cases.push(v);
}
{
 const s=classic(B);A(B.build(s,0,0,'aegis'));for(let j=0;j<12;j++)B.second(s);setCrowd(s,oranges(6));const v=pair('barrier-full-absorption-first-then-door',s);const d=v.rows[0].contacts;A.equal(d[0].barrierAbsorbed,12);A.equal(d[0].actualTarget,'shield');A.equal(d[0].nominalTarget,'door');A.equal(d[0].after.barrier,0);A.equal(d[1].appliedDamage,12);cases.push(v);
}
{
 const s=classic(B);A(B.build(s,0,0,'aegis'));for(let j=0;j<5;j++)B.second(s);setCrowd(s,oranges(6));const v=pair('barrier-partial-true-door-hit',s);const d=v.rows[0].contacts;A.equal(d[0].barrierAbsorbed,6);A.equal(d[0].appliedDamage,6);A.equal(d[0].actualTarget,'door');cases.push(v);
}
{
 const s=classic(B);A(B.finance(s,false));for(let j=0;j<23;j++)B.second(s);for(let j=0;j<5;j++)A(B.build(s,0,j,'felt'));setCrowd(s,Array(6).fill('长舌猫'));const v=pair('all-zero-crowded-felt-not-fake-shield',s);A.equal(v.rows[0].contacts.length,6);A(v.rows[0].contacts.every(d=>d.ruleDamage===0&&d.appliedDamage===0&&d.actualTarget===null&&d.outcome==='no-effect'));cases.push(v);
}
{
 const s=classic(B);setCrowd(s,['焖锅猫','擀面猫',...oranges(4)]);const v=pair('real-charge-then-pressure-and-slam',s,2);A.equal(v.rows[0].contacts.length,4);A(v.rows[0].contacts.every(d=>d.attackKind==='normal'));const d=v.rows[1].contacts;A.equal(d[0].attackKind,'pressure');A.equal(d[0].ruleDamage,24);A.equal(d[1].attackKind,'slam');A.equal(d[1].ruleDamage,30);cases.push(v);
}
{
 const s=classic(B);A(B.finance(s,false));A(B.build(s,0,0,'fan'));A(B.build(s,0,1,'spray'));for(let j=0;j<2;j++)B.second(s);setCrowd(s,['灵巧猫']);const v=pair('real-dodge-passive-damage-not-projectile',s);const d=v.rows[0].shots[0];A(d.miss);A.equal(d.passiveDamage,2);A.equal(d.committedProjectileDamage,0);A.equal(d.shotKilled,false);A(v.rows[0].oldShots[0].damaged);A.equal(d.actualFireSlots,null);cases.push(v);
}
for(const kind of ['橘猫','米袋猫']){
 const s=classic(B);A(B.build(s,0,0,'spray'));setCrowd(s,[kind],{hp:5});const v=pair(kind==='橘猫'?'projectile-real-last-actor-kill':'rice-revive-not-kill',s);const d=v.rows[0].shots[0];A.equal(d.committedProjectileDamage,5);A.equal(d.shotKilled,kind==='橘猫');A.equal(d.revived,kind==='米袋猫');A.equal(d.actorStillPresent,kind==='米袋猫');cases.push(v);
}
for(const n of [6,12]){
 const s=trail(B);A(B.finance(s,false));A(B.build(s,0,0,'spray'));A(B.build(s,0,1,'ice'));for(let j=0;j<3;j++)B.second(s);setCrowd(s,oranges(n));const v=pair(n+'-focused-physical-source-slots',s);const d=v.rows[0].shots;A.equal(d.length,2);const slots=d.flatMap(x=>x.actualFireSlots);A.deepEqual([...new Set(slots)].sort(),[0,1]);A.equal(slots.length,2);A(d.some(x=>x.freezeApplied&&x.iceLevels===1));cases.push(v);
}
// Independent natural trial, no controlled cats, money, or winner. Real policy
// selects legal purchases/actions; exact full state and old callbacks at every beat.
function policy(R,s){
 const i=s.player,r=s.rooms[i];
 if(!r.door)R.action(s,i,'door');if(r.hp<40)R.invokeGuardian(s,i,'heal');
 for(const type of ['spray','power','repair','ice']){const j=r.slots.indexOf(null);if(j>=0&&!R.levels(r,type))R.build(s,i,j,type);}
 const j=r.slots.findIndex(v=>v?.type==='spray'&&v.level<4);if(j>=0)R.build(s,i,j,'spray');
}
const a=trail(B,'advanced'),b=trail(N,'advanced'),natural=[];let contactCount=0,shotCount=0,normalOrange=0;
while(a.status==='live'&&a.t<120){policy(B,a);policy(N,b);equal(a,b);const x=runStep(B,a,false),y=runStep(N,b,true);equal(a,b);equal(x.pre,y.pre);equal(x.oldShots,y.oldShots);contactCount+=y.contacts.length;shotCount+=y.shots.length;normalOrange+=y.contacts.filter(d=>d.attackKind==='normal'&&y.pre[d.index].actor.kind==='橘猫').length;natural.push({t:b.t,status:b.status,stateSHA:sha(b),contacts:y.contacts.length,shots:y.shots.length,fatal:y.contacts.filter(d=>d.fatalChef).length,projectileKills:y.shots.filter(d=>d.shotKilled).length});}
A.equal(sha(fs.readFileSync(hostPath,'utf8')),sha(orig));
console.log(JSON.stringify({scope:'Actual R50+aid rules before/after optional receipt observer; controlled dense fixtures are not natural six/twelve-cat waves; model only, no product source/assets write',hostSHA:sha(old),composedSHA:sha(composed),moduleSHA:sha(moduleText),reversibleExact:true,apiKeysExact:true,spawnEvidence,cases,natural:{seed:101,tier:'advanced',exactStates:natural.length,contactCount,shotCount,normalOrange,status:b.status,terminalSHA:sha(b),trace:natural}},null,2));
