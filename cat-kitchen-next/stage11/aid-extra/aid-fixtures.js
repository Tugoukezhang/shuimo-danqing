'use strict';
// Natural legitimate histories: real finance, construction and actual
// incoming attacks; no HP/food assignments, no visitor injection.
const fs=require('node:fs'),path=require('node:path'),Module=require('node:module'),A=require('node:assert/strict'),{createHash}=require('node:crypto');
const file=path.resolve(process.argv[2]),src=fs.readFileSync(0,'utf8'),sha=x=>createHash('sha256').update(typeof x==='string'?x:JSON.stringify(x)).digest('hex'),cp=x=>JSON.parse(JSON.stringify(x));
A.equal(sha(src),'8e91bde3ddbf76029493b14f2ae2b2e43501c01295b762400313e3a6fe25a941');
const m=new Module(file,module);m.filename=file;m.paths=Module._nodeModulePaths(path.dirname(file));m._compile(src,file);const R=m.exports,Old=require(file);
function fixture(legacy){
 const B=legacy?Old:R,own=2,ally=3,s=B.create(0,!legacy,{wins:0,rounds:0,firstGuide:'skipped',muted:true});
 B.seat(s,own);A(s.status==='live'&&s.player===own);s.workshop=true;s.sceneUIVersion=42;delete s.foyer;s.rooms.forEach((r,i)=>r.worldRoom=i);
 A(B.finance(s,false));A(B.build(s,ally,0,'trowel'));A(B.build(s,own,0,'spray'));
 while(s.status==='live'&&s.t<83){
  const a=s.rooms[own],lv=a.slots[0].level;
  if(lv<5&&a.food>=B.constructionCost(a,0,'spray',lv+1))A(B.build(s,own,0,'spray'));
  if(a.door<20&&a.door>0)B.action(s,own,'shield');
  B.second(s);
 }
 A.equal(s.t,83);A.equal(s.status,'live');const pre=R.restore(cp(s)),post=R.restore(cp(pre)),a=pre.rooms[own],r=pre.rooms[ally],price=R.constructionCost(r,0,'trowel',2);
 A.equal(r.door,78);A.equal(r.slots[0].level,1);A.equal(a.food,71);A.equal(price,46);
 A(R.build(post,ally,0,'trowel'));A.equal(post.rooms[ally].door,82);A.equal(post.rooms[own].food,25);A.equal(post.rooms[ally].slots[0].level,2);
 A.equal(Object.hasOwn(pre,'freezeRuleVersion'),!legacy);A.equal(Object.hasOwn(post,'freezeRuleVersion'),!legacy);
 return {legacy,own,ally,slot:0,price,pre,post,preSHA:sha(pre),postSHA:sha(post),history:'actual original old ordinary or current escort start, loan, ally trowel, own spray upgrades and natural 83 beats; no state assignments other than UI mode/scene metadata'};
}
console.log(JSON.stringify({rulesSHA:sha(src),new:fixture(false),old:fixture(true)}));
