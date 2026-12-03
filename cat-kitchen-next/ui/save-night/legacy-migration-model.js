'use strict';
const fs=require('node:fs'),path=require('node:path'),A=require('node:assert/strict'),G=require('./save-night');
const root=path.resolve(process.argv[2]||'.'),R=require(path.join(root,'R50-restored-clean/wechat/rules.js')),cp=x=>JSON.parse(JSON.stringify(x));
const results=[];
for(const dir of ['room-defense','room-defense-r3','room-defense-r4','room-defense-r37','room-defense-r49','room-defense-r50','R50-restored-clean']){
 const p=path.join(root,dir,'wechat/rules.js');A(fs.existsSync(p),dir);const Q=require(p);const states=[];
 for(const map of [0,9,18]){
  let s=Q.create(map,false,{wins:0,rounds:0,muted:false});states.push(['seat'+map,cp(s)]);Q.seat(s,0);for(let j=0;j<31&&s.status==='live';j++)Q.second(s);states.push(['live'+map,cp(s)]);
  if(Q.nightStart){let n=Q.create(map);if(Q.nightStart(n,'橘猫',false,101)){Q.nightAim(n.night,7);for(let i=0;i<20;i++)Q.nightTick(n,.1);states.push(['night'+map,cp(n)]);}}
  if(Q.startRaid){let a=Q.create(map);if(Q.startRaid(a,'橘猫',101)){Q.raidTurn(a,'paw');states.push(['raid'+map,cp(a)]);}}
 }
 for(const [tag,s] of states){A(G.valid(s,R),dir+tag);const before=JSON.stringify(s);R.restore(cp(s));A.equal(JSON.stringify(s),before);}
 results.push({source:dir,legalCases:states.map(([tag])=>tag),rejected:0});
}
// Exact migration pattern exercised by R50 test.js: R2 missing debt/contact,
// and saved old missing guardian. Current baseline restoration remains owner.
const old=R.create();R.seat(old,0);delete old.debt;delete old.contacts;A(G.valid(old,R));R.restore(cp(old));delete old.guardian;A(G.valid(old,R));R.restore(cp(old));
console.log(JSON.stringify({actualRuleAPILegalSources:results,total:results.reduce((n,x)=>n+x.legalCases.length,0),r50TestR2MissingDebtContactsAccepted:true,missingGuardianAccepted:true,scope:'Model API legacy legal saves, no browser or original source writes'},null,2));
