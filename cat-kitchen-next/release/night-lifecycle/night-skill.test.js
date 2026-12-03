'use strict';
// Use exact production Stage4 rule adapters in memory. No altered state,
// externally supplied resource, or forced terminal outcome. The model uses
// fixed explicit seed APIs and a blind held-out seed; browser does not.
const fs=require('node:fs'),path=require('node:path'),Module=require('node:module'),A=require('node:assert/strict'),{createHash}=require('node:crypto');
const root=path.resolve(process.argv[2]||'.'),N=path.join(root,'kitchen-next-20261203'),C=path.join(N,'restore-git-ui-8f2ad82'),G=path.join(N,'restore-git-game-22c99c9'),host=path.join(root,'R50-restored-clean/wechat/rules.js');
const read=p=>fs.readFileSync(p,'utf8'),hash=x=>createHash('sha256').update(typeof x==='string'?x:JSON.stringify(x)).digest('hex'),cp=x=>JSON.parse(JSON.stringify(x));
let source=require(path.join(C,'aid/r50-aid-adapter')).applyR50(read(host),read(path.join(C,'aid/aid-priority.js')));source=require(path.join(C,'combat/receipt/r50-receipt-adapter')).applyReceipts(source,read(path.join(C,'combat/receipt/battle-receipt.js')));source=require(path.join(G,'freeze-seal/r50-freeze-seal-adapter')).applyFreezeSeal(source,read(path.join(G,'freeze-seal/freeze-seal.js')));
const SHA='7537a8f6e987cffa7710d91b419e00c2a67ee67d83ffef019a06b5672eff7de9';A.equal(hash(source),SHA);const m=new Module(host,module);m.filename=host;m.paths=Module._nodeModulePaths(path.dirname(host));m._compile(source,host);const R=m.exports;
const Q=require('./night-skill-reason.js');
const counts={},examples={},quickCounts={};let checks=0;
function check(n,mode){
 const [ability,key]=R.nightSkills[R.cats.indexOf(n.kind)],p=R.nightPosition(n),worlds=R.mapLayout(n.map??0,n.layoutVersion??1).worlds,before=cp(n),quote=Q.realtime(n,key,ability,R,p,worlds);A.deepEqual(n,before);
 const test=cp(n),ok=R.nightCast(test);A.equal(quote.disabled,!ok,JSON.stringify({mode,key,n:n.kind,note:quote.note,at:n.at,next:n.next,goal:n.goal,cd:n.cd,hp:n.hp,p,ok}));checks++;
 const id=mode+'/'+quote.note;counts[id]=(counts[id]||0)+1;if(!examples[id])examples[id]={kind:n.kind,at:n.at,next:n.next,goal:n.goal,time:n.time,cd:n.cd,hp:n.hp,quote};if(ok)A.equal(test.cd,6);return !quote.disabled;
}
// Full natural paths with real rule methods. Legacy branch check separately
// uses a controlled copy of each legal state with missing historical markers;
// it is not claimed as a historical retrieved save.
for(const kind of R.cats)for(const seed of [101,758329])for(const tier of ['novice','standard','advanced']){
 const s=R.create(seed===101?0:18);A(R.nightStart(s,kind,tier,seed));const n=s.night;let target=0;R.nightAim(n,7+target);
 for(let j=0;j<601&&n.result==='live';j++){
  const ok=check(n,'new');if(j%3===0){const no49=cp(n);delete no49.closureVersion;check(no49,'47-no-closure');const legacy=cp(no49);delete legacy.balanceVersion;check(legacy,'legacy');}
  const key=R.nightSkills[R.cats.indexOf(kind)][1];if(ok&&(['bash','dig','reach'].includes(key)||n.at!==0&&n.goal!==0&&key!=='heal'||key==='heal'&&n.hp<n.maxHp))R.nightCast(n);
  R.nightTick(s,.1);
  if(n.food>=R.nightQuota(n)&&n.goal!==0)R.nightAim(n,0);
  else if(n.goal!==0&&n.rooms[target].looted&&target<3)R.nightAim(n,7+(++target));
 }
 check(n,'new');
}
for(const seed of [101,758329])for(const policy of ['paw','skill','timed','hold-food']){
 const s=R.create();A(R.startRaid(s,'尝汤猫',seed));let a=s.raid;
 while(a.result==='live'){
  const before=cp(a),label=Q.quick(a,'舀汤或疗伤');A.deepEqual(a,before);
  const k=a.cooldown?'冷却':(a.food>0&&a.hp<5?'伤且有食':'其他');quickCounts[k]=(quickCounts[k]||0)+1;
  const v=R.restore(cp(s));const ok=R.raidTurn(v,'skill');A.equal(ok,!a.cooldown);
  if(ok){const heal=a.food>0&&a.hp<5;A.equal(v.raid.food-a.food,heal?-1:1);A.equal(label,heal?'耗1份 · 回'+Math.min(3,5-a.hp)+'体力':'舀汤 · +1份');}
  else A.equal(label,'技能冷却 '+a.cooldown+'步');
  const move=policy==='paw'?'paw':policy==='timed'&&R.raidSprayIn(a)===1?'hide':!a.cooldown?'skill':policy==='hold-food'?'hide':'paw';A(R.raidTurn(s,move));
 }
}
// Deliberately hold at the actual gate rather than immediately retreating so
// spent-food and repeated-dig reasons can be reached after six-second cooldown.
const coverageBeforeHold={...counts};
for(const kind of ['长舌猫','掘地猫','橘猫'])for(const seed of [101,758329,1911])for(const profile of kind==='长舌猫'?['swift','lock']:[kind==='橘猫'?'swift':'lock']){
 const s=R.create();A(R.nightStart(s,kind,'novice',seed));const n=s.night;
 const i=n.rooms.findIndex(r=>r.nightProfile===profile);A(i>=0);
 R.nightAim(n,3+i);
 for(let j=0;j<301&&n.result==='live';j++){
  const ok=check(n,'new');
  if(j%3===0){const no49=cp(n);delete no49.closureVersion;check(no49,'47-no-closure');const legacy=cp(no49);delete legacy.balanceVersion;check(legacy,'legacy');}
  if(ok)R.nightCast(n);
  R.nightTick(s,.1);
 }
 check(n,'new');
}
const expectedReasons=['靠近门口','门已开','本房已取','食柜上锁','地道已通','体力已满','附近无厨房','技能'];
const uncoveredReasons=expectedReasons.filter(n=>!counts['new/'+n]);
// Actual legal coverage requirement. Failure here is a test-coverage issue,
// not an observed discrepancy; all checked quotes must agree with APIs.
A.deepEqual(uncoveredReasons,[]);
console.log(JSON.stringify({source:SHA,method:'quote equality to actual R.nightCast on copies of API-generated path states; legacy missing-marker branch controlled, no production rule modification; quick soup actual cost/turn on copies',checks,counts,examples,quickCounts,coverageBeforeHold,uncoveredReasons},null,2));
