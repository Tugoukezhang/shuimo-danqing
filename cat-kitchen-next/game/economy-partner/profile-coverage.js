// Explicit supplemental profile coverage, *not* part of fixed/held-out seed results.
const fs=require('node:fs'),Module=require('module'),path=require('node:path'),assert=require('node:assert/strict');
const file=path.resolve(process.argv[2]),m=new Module(file,module);m.filename=file;m.paths=Module._nodeModulePaths(path.dirname(file));m._compile(fs.readFileSync(0,'utf8'),file);const R=m.exports;
const init=partner=>R.create(0,false,{wins:0,rounds:0,raidPartner:partner});
let warm=null;
for(let seed=1;seed<100000;seed++){const s=init('拆闩');R.startRaid(s,'橘猫',seed);if(s.raid.raidProfile==='warm'){warm=seed;break}}
assert(warm);
const results=[];
for(const mode of ['warm','legacy-format'])for(const partner of ['拆闩','照料']){
 const s=init(partner);
 if(mode==='warm'){assert(R.startRaid(s,'橘猫',warm));assert.equal(s.raid.raidProfile,'warm')}
 else s.raid={kind:'橘猫',hp:5,door:4,food:0,t:0,cooldown:0,event:'旧版夜访',pose:0,result:'live',partner};
 if(partner==='照料'){const b=structuredClone(s);assert(!R.raidTurn(s,'partner'));assert.deepEqual(s,b);while(s.raid.hp===5)assert(R.raidTurn(s,'paw'))}
 while(R.raidSprayIn(s.raid)>1)assert(R.raidTurn(s,'hide'));
 const pre=structuredClone(s.raid);assert(R.raidTurn(s,'partner'));const a=s.raid;
 assert.equal(a.t,pre.t+1);assert.equal(a.food,pre.food);assert.equal(a.hitTurn,a.t);
 assert.equal(a.hp,partner==='拆闩'?pre.hp-2:Math.min(5,pre.hp+2)-2);
 if(partner==='拆闩')assert.equal(a.door,Math.max(0,pre.door-2));
 const terminal=structuredClone(s);assert(!R.raidTurn(s,'partner'));assert.deepEqual(s,terminal);
 results.push({mode,partner,seed:mode==='warm'?warm:null,pre,after:a});
}
console.log(JSON.stringify({supplemental:true,warmCoverageSeed:warm,results},null,2));
