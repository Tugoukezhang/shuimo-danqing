'use strict';
// Use exact production Stage4 rule adapters in memory. No altered state,
// externally supplied resource, or forced terminal outcome. The model uses
// fixed explicit seed APIs and a blind held-out seed; browser does not.
const fs=require('node:fs'),path=require('node:path'),Module=require('node:module'),A=require('node:assert/strict'),{createHash}=require('node:crypto');
const root=path.resolve(process.argv[2]||'.'),N=path.join(root,'kitchen-next-20261203'),C=path.join(N,'restore-git-ui-8f2ad82'),G=path.join(N,'restore-git-game-22c99c9'),host=path.join(root,'R50-restored-clean/wechat/rules.js');
const read=p=>fs.readFileSync(p,'utf8'),hash=x=>createHash('sha256').update(typeof x==='string'?x:JSON.stringify(x)).digest('hex'),cp=x=>JSON.parse(JSON.stringify(x));
let source=require(path.join(C,'aid/r50-aid-adapter')).applyR50(read(host),read(path.join(C,'aid/aid-priority.js')));source=require(path.join(C,'combat/receipt/r50-receipt-adapter')).applyReceipts(source,read(path.join(C,'combat/receipt/battle-receipt.js')));source=require(path.join(G,'freeze-seal/r50-freeze-seal-adapter')).applyFreezeSeal(source,read(path.join(G,'freeze-seal/freeze-seal.js')));
const SHA='7537a8f6e987cffa7710d91b419e00c2a67ee67d83ffef019a06b5672eff7de9';A.equal(hash(source),SHA);const m=new Module(host,module);m.filename=host;m.paths=Module._nodeModulePaths(path.dirname(host));m._compile(source,host);const R=m.exports;
const seedList=[101,758329],quick=[],real=[];
function unchangedDef(s,pre){A.deepEqual(s.rooms,pre);}
function fresh(map=0,partner=''){return R.create(map,false,{wins:0,rounds:0,raidPartner:partner});}
function restore(s){return R.restore(cp(s));}
function readyPartner(a){return a.partner&&!a.partnerUsed&&(a.partner==='拆闩'?a.door>0:a.hp<5);}
function quickRound(kind,map,seed,policy,partner){
 let s=fresh(map,partner),def=cp(s.rooms);A(R.startRaid(s,kind,seed));A.equal(s.raid.partner||'',partner);A(!R.startRaid(s,kind,seed+1));const actions=[];
 for(let j=0;j<12&&s.raid.result==='live';j++){
  let a=s.raid,b=cp(a),action='paw';
  if(policy==='timed'){
   if(R.raidSprayIn(a)===1&&!(a.kind==='灵巧猫'&&!a.cooldown))action='hide';
   else if(readyPartner(a))action='partner';else if(!a.cooldown)action='skill';
  }else if(policy==='skill'&&!a.cooldown)action='skill';
  if(!readyPartner(a)){A(!R.raidTurn(s,'partner'));A.deepEqual(s.raid,b);}
  if(a.cooldown){A(!R.raidTurn(s,'skill'));A.deepEqual(s.raid,b);}
  A(R.raidTurn(s,action));A.equal(a.t,b.t+1);A.equal(a.cooldown,action==='skill'?2:Math.max(0,b.cooldown-1));
  A(a.food>=0&&a.hp>=0&&a.hp<=5&&a.door>=0);actions.push({move:action,t:a.t,food:a.food,hp:a.hp,door:a.door,cooldown:a.cooldown,partnerUsed:!!a.partnerUsed,event:a.event});
  if(j===2){let p=cp(a);s=restore(s);A.deepEqual(s.raid,p);}
 }
 let a=s.raid;A.notEqual(a.result,'live');let saved=cp(a),record=cp(s.record);for(const action of ['paw','hide','skill','partner'])A(!R.raidTurn(s,action));A.deepEqual(s.raid,saved);A.deepEqual(s.record,record);A(!s.record.nightWins&&!s.record.nightSnacks);unchangedDef(s,def);
 // Day-mode replacement preserves the night-run snapshot and results.
 let next=R.newKitchen(s,(map+1)%27,false);A.deepEqual(next.raid,saved);A.deepEqual(restore(next).raid,saved);
 quick.push({kind,map,seed,policy,partner,profile:a.raidProfile,result:a.result,t:a.t,hp:a.hp,food:a.food,actions,stateSHA:hash(a)});
}
function realRound(kind,map,seed,tier){
 let s=fresh(map),def=cp(s.rooms);A(R.startRaid(s,'橘猫',seed));let held=cp(s.raid);A(R.nightStart(s,kind,tier,seed));A(!R.nightStart(s,kind,tier,seed+1));let n=s.night,cast=[],midSave=false,attempts=0,foodTargets=[0,1,2,3];
 A.equal(n.kind,kind);A.equal(R.nightQuota(n),tier==='advanced'?2:1);
 const castLegal=(label)=>{let old=cp(n),ok=R.nightCast(n);if(ok){A.equal(n.cd,6);attempts++;cast.push({where:label,time:n.time,at:n.at,kind,foodBefore:old.food,food:n.food,hpBefore:old.hp,hp:n.hp,cd:n.cd,event:n.event});let p=cp(n);A(!R.nightCast(n));A.deepEqual(n,p);}else A.equal(n.cd,old.cd);return ok;};
 const key=R.nightSkills[R.cats.indexOf(kind)][1];
 // Gate skills rejected from actual exit, full-health healing rejected.
 if(['bash','dig','reach','heal'].includes(key))A(!castLegal('actual exit'));
 A(R.nightDodge(n));let dodge=cp(n);A(!R.nightDodge(n));A.deepEqual(n,dodge);A.equal(n.dodgeCd,1.5);
 let target=foodTargets.shift();R.nightAim(n,7+target);
 for(let j=0;j<1201&&n.result==='live';j++){
  const gate=n.at>=3&&n.at<=6&&n.at===n.next,room=gate&&n.rooms[n.at-3];
  if(n.cd<=0){
   if(gate&&(['bash','dig'].includes(key)&&room.door&&!room.tunnel||key==='reach'&&!room.looted))castLegal('actual gate');
   else if((key==='heal'&&n.hp<n.maxHp||['guard','dash','jam'].includes(key)&&n.at!==0&&n.goal!==0))castLegal('actual traverse');
  }
  R.nightTick(s,.05);
  if(n.food>=R.nightQuota(n)&&n.goal!==0)R.nightAim(n,0);
  else if(n.goal!==0&&n.rooms[target].looted&&foodTargets.length){target=foodTargets.shift();R.nightAim(n,7+target);}
  if(!midSave&&n.time>=3){const p=cp(n);s=restore(s);n=s.night;A.deepEqual(n,p);A.deepEqual(s.raid,held);midSave=true;}
 }
 A.notEqual(n.result,'live');const b=cp(n),record=cp(s.record);if(n.result==='won'){A.equal(n.finishReason,'escaped');A.equal(n.at,0);A.equal(record.nightWins,1);A.equal(record.nightSnacks,n.food);}else{A(!record.nightWins&&!record.nightSnacks);A(['hit','timeout'].includes(n.finishReason));}
 for(let j=0;j<20;j++)R.nightTick(s,.1);A(!R.nightCast(n));A(!R.nightDodge(n));A.deepEqual(n,b);A.deepEqual(s.record,record);unchangedDef(s,def);
 const newDay=R.newKitchen(s,(map+1)%27,false);A.deepEqual(newDay.night,b);A.deepEqual(newDay.raid,held);A.deepEqual(restore(newDay).night,b);A.deepEqual(restore(newDay).record,record);
 real.push({kind,map,seed,tier,result:n.result,reason:n.finishReason,hp:n.hp,food:n.food,time:n.time,cast,attempts,midSave,stateSHA:hash(n)});
}
for(const kind of R.cats)for(const seed of seedList){const map=seed===101?0:18;for(const policy of ['paw','timed','skill'])for(const partner of ['','拆闩','照料'])quickRound(kind,map,seed,policy,partner);for(const tier of ['novice','standard','advanced'])realRound(kind,map,seed,tier);}
console.log(JSON.stringify({source:SHA,scope:'Exact Stage4 actual Rules; two explicit seed APIs (101/758329 held out with different map), 19 cats; legal policies; not H5/human/device evidence',quick,real}));
