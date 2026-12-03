'use strict';
// Fixture source: exact Stage6 rules (same Stage4 hash); genuine creation,
// lobby/seat, economy/build, spawn and damage histories. Controlled copies of
// naturally spawned actors arrange simultaneous 6/12 density; no HP assigned.
const fs=require('node:fs'),path=require('node:path'),Module=require('node:module'),A=require('node:assert/strict'),{createHash}=require('node:crypto');
const root=path.resolve(process.argv[2]||'.'),N=path.join(root,'kitchen-next-20261203'),C=path.join(N,'restore-git-ui-8f2ad82'),G=path.join(N,'restore-git-game-22c99c9'),host=path.join(root,'R50-restored-clean/wechat/rules.js');
const read=p=>fs.readFileSync(p,'utf8'),sha=x=>createHash('sha256').update(typeof x==='string'?x:JSON.stringify(x)).digest('hex'),cp=x=>JSON.parse(JSON.stringify(x));
let text=require(path.join(C,'aid/r50-aid-adapter')).applyR50(read(host),read(path.join(C,'aid/aid-priority.js')));text=require(path.join(C,'combat/receipt/r50-receipt-adapter')).applyReceipts(text,read(path.join(C,'combat/receipt/battle-receipt.js')));text=require(path.join(G,'freeze-seal/r50-freeze-seal-adapter')).applyFreezeSeal(text,read(path.join(G,'freeze-seal/freeze-seal.js')));
A.equal(sha(text),'7537a8f6e987cffa7710d91b419e00c2a67ee67d83ffef019a06b5672eff7de9');const m=new Module(host,module);m.filename=host;m.paths=Module._nodeModulePaths(path.dirname(host));m._compile(text,host);const R=m.exports;
function start(kind='橘猫',classic=false){const s=R.create(18,false,{wins:0,rounds:0,muted:true});if(classic)R.seat(s,0);else{A(R.trailCalibrate(s,'standard',101));R.trailLobbyInit(s);R.trailLobbyAim(s,3);for(let j=0;j<100&&s.status==='seat';j++)R.trailLobbyStep(s,.08);}A(s.status==='live'&&s.player===0);s.workshop=true;s.sceneUIVersion=42;delete s.foyer;s.rooms.forEach((r,i)=>r.worldRoom=i);s.openingCat=kind;return s;}
const templates={};for(const k of ['橘猫','锅盖猫','蒸汽猫','雪团猫','米袋猫','长舌猫']){const s=start(k);while(s.t<30)R.second(s);const a=s.cats.find(c=>c.kind===k&&c.room===0);A(a,k);templates[k]={actor:cp(a),t:s.t};}
let wounded=null,history=[];for(const kind of ['橘猫']){const s=start(kind,true);A(R.build(s,0,0,'ice'));for(let i=0;i<65&&s.status==='live';i++){R.second(s);const c=s.cats.find(c=>c.kind===kind&&c.room===0&&c.hp>0);if(c){history.push({t:s.t,hp:c.hp,walk:c.walk,door:s.rooms[0].door});if(c.hp<=5&&!c.walk){wounded=cp(c);break;}}}}A(wounded,'no legally wounded template');
function controlled(kind,arrive=true){const a=kind==='wounded'?cp(wounded):cp(templates[kind].actor);return {...a,walk:arrive?0:a.walk,delay:0,room:0,inside:false,entryStep:0,dig:0,stun:0,spawnAt:30};}
function fixture(count){const s=start();A(R.finance(s,false));while(s.t<31)R.second(s);A(s.status==='live');const purchases=['spray','ice','power','spray','spray'];purchases.forEach((k,j)=>A(R.build(s,0,j,k),k));
 const kinds=['wounded','蒸汽猫','橘猫',count===6?'锅盖猫':'橘猫','米袋猫','雪团猫'];if(count===12)kinds.push('锅盖猫','橘猫','蒸汽猫','橘猫','米袋猫','雪团猫');
 s.cats=kinds.map((k,j)=>controlled(k,j!==count-1)); // one independent approaching actor
 // Sorting near[] by HP then original stable index is the actual rule. No forced outcomes.
 const initial=R.restore(cp(s)),after=R.restore(cp(initial)),ids=new Map(after.cats.map((a,j)=>[a,j])),shots=[],contacts=[];
 const cb=()=>{};cb.actorMeta=true;cb.shotResultMeta=(actor,event,d)=>shots.push({actor:ids.get(actor),kind:actor.kind,detail:d});cb.contactResultMeta=(actor,event,d)=>contacts.push({actor:ids.get(actor),kind:actor.kind,detail:d});R.second(after,cb);
 A.equal(after.t,32);A.equal(after.status,'live');A.equal(shots.length,4);A(shots.some(x=>x.detail.shotKilled),JSON.stringify(shots));A(shots.some(x=>x.detail.miss));A(shots.some(x=>x.detail.iceLevels>0&&(count===6?!x.detail.freezeApplied:x.detail.freezeApplied)),JSON.stringify(shots));A(shots.every(x=>Array.isArray(x.detail.actualFireSlots)));
 return {count,controlledDensity:true,kinds,initial,after,shots,contacts,initialSHA:sha(initial),afterSHA:sha(after)};
}
console.log(JSON.stringify({rulesSHA:sha(text),templates,actualWoundHistory:history,wounded,fixtures:[fixture(6),fixture(12)]}));
