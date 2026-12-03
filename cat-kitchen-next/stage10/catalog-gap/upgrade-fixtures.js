'use strict';
// Actual fixed rules source passed in memory on stdin; old fixture uses
// original historical API, not an edited save. No assigned wallet/health.
const fs=require('node:fs'),path=require('node:path'),Module=require('node:module'),A=require('node:assert/strict'),{createHash}=require('node:crypto');
const file=path.resolve(process.argv[2]),source=fs.readFileSync(0,'utf8'),sha=x=>createHash('sha256').update(typeof x==='string'?x:JSON.stringify(x)).digest('hex'),cp=x=>JSON.parse(JSON.stringify(x));
A.equal(sha(source),'8e91bde3ddbf76029493b14f2ae2b2e43501c01295b762400313e3a6fe25a941');const m=new Module(file,module);m.filename=file;m.paths=Module._nodeModulePaths(path.dirname(file));m._compile(source,file);const R=m.exports,Old=require(file);
function fixture(legacy){const B=legacy?Old:R,s=B.create(0,false,{wins:0,rounds:0,firstGuide:'skipped',muted:true});
 if(legacy)B.seat(s,3);else{A(B.trailCalibrate(s,'standard',101));B.trailLobbyInit(s);B.trailLobbyAim(s,6);for(let j=0;j<100&&s.status==='seat';j++)B.trailLobbyStep(s,.08);}
 A(s.status==='live'&&s.player===3);s.workshop=true;s.sceneUIVersion=42;delete s.foyer;s.rooms.forEach((r,i)=>r.worldRoom=i);
 A(B.finance(s,false));A(B.build(s,3,1,'ice'));A.equal(s.rooms[3].food,42);const price=B.constructionCost(s.rooms[3],1,'ice',2);A.equal(price,76);
 while(s.rooms[3].food<price-2&&s.status==='live')B.second(s);
 A(s.rooms[3].food===price-2);A(s.t<30);const pre=R.restore(cp(s)),ready=R.restore(cp(pre));R.second(ready);A.equal(ready.rooms[3].food,price);const post=R.restore(cp(ready));const beforeEnergy=R.energy(post.rooms[3]);A(R.build(post,3,1,'ice'));const afterEnergy=R.energy(post.rooms[3]);A.deepEqual(beforeEnergy,{made:1,need:1,ice:1});A.deepEqual(afterEnergy,{made:1,need:2,ice:1});A.equal(post.rooms[3].food,0);A.equal('freezeRuleVersion' in pre,!legacy);A.equal('freezeRuleVersion' in post,!legacy);
 return {legacy,pre,ready,post,price,beforeEnergy,afterEnergy,preSHA:sha(pre),readySHA:sha(ready),postSHA:sha(post),history:'actual create/seat/finance/build ice and ordinary positive production until shortfall 2; old marker preserved'};
}
console.log(JSON.stringify({rulesSHA:sha(source),new:fixture(false),old:fixture(true)}));
