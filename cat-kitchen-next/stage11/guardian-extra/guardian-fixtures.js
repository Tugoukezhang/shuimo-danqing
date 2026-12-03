'use strict';
// Exact composed Rules in stdin. Genuine legal purchases, daily prep, and
// actual attacks from previously spawned species. Controlled arrival/room
// placements only; no direct writes of HP, door, food or charges.
const fs=require('node:fs'),Module=require('node:module'),path=require('node:path'),assert=require('node:assert/strict'),{createHash}=require('node:crypto');
const file=path.resolve(process.argv[2]),text=fs.readFileSync(0,'utf8'),m=new Module(file,module);m.filename=file;m.paths=Module._nodeModulePaths(path.dirname(file));m._compile(text,file);const R=m.exports;
assert.equal(createHash('sha256').update(text).digest('hex'),'8e91bde3ddbf76029493b14f2ae2b2e43501c01295b762400313e3a6fe25a941');
const clone=v=>JSON.parse(JSON.stringify(v)),advance=(s,t)=>{while(s.status==='live'&&s.t<t)R.second(s);assert.equal(s.t,t);assert.equal(s.status,'live');};
function start(map=18,kind='橘猫'){const s=R.create(map,false,{wins:0,rounds:0,muted:true,firstGuide:'done'});R.seat(s,0);s.openingCat=kind;return setup(s);}
function setup(s){s.workshop=true;s.sceneUIVersion=42;s.rooms.forEach((r,i)=>{r.worldRoom=i;r.worldMap=s.map;r.layoutVersion=s.layoutVersion||2;});return s;}
const templates={};function visitor(map,kind,room){
 const k=map+'/'+kind;if(!templates[k]){
  const s=start(map,kind);advance(s,30);const c=s.cats.find(c=>c.kind===kind&&c.room===0);assert(c,k);templates[k]=clone(c);
 }
 return {...clone(templates[k]),room,walk:0,delay:0,inside:false,entryStep:0,dig:0,stun:0,spawnAt:30};
}
function buy(s,types){for(const [i,v] of types.entries())assert(R.build(s,0,i,v),v+':'+s.rooms[0].food);}
function prepare(s,types,arrivals,at=30){
 assert(R.finance(s,false));advance(s,at);buy(s,types);
 s.cats=arrivals.map(([kind,room])=>visitor(s.map,kind,room));return s;
}
const nums=s=>s.rooms.map(r=>({hp:r.hp,door:r.door,food:r.food}));
const fixtures=[];
function capture(name,s,kind){
 assert(R.guardianReady(s,0,kind),name+':'+JSON.stringify(nums(s)));
 const pre=R.restore(clone(s)),post=R.restore(clone(pre));assert(R.invokeGuardian(post,0,kind));
 const summary={name,kind,t:pre.t,map:pre.map,perk:pre.chapterRun?.perk??null,before:nums(pre),after:nums(post),chargesBefore:pre.guardian.charges,chargesAfter:post.guardian.charges,slots:pre.rooms[0].slots.map(v=>v?.type??null)};
 fixtures.push({name,kind,controlledArrival:true,pre,post,summary});
}
{
 const s=prepare(start(),['glaze','bandage','pickle','medicine'],[['橘猫',0],['长舌猫',0],['长舌猫',1],['长舌猫',1],['长舌猫',2]]);
 advance(s,31);assert(s.rooms[0].door>0&&s.rooms[0].door<90&&s.rooms[0].hp<65&&s.rooms[1].hp<s.rooms[2].hp);
 capture('heal-glaze-bandage-pickle',s,'heal');
 const a=fixtures.at(-1).summary;assert(a.after[0].door>a.before[0].door&&a.after[1].hp>a.before[1].hp&&a.after[2].hp===a.before[2].hp&&a.after[0].food-a.before[0].food===3,a);
}
{
 const RealDate=Date;let fixed=null;for(let day=1;day<=28;day++){const d=new RealDate(2026,11,day);if(R.dailyOptions(R.localDay(d)).includes(17)){fixed=+d;break;}}
 assert(fixed!==null);globalThis.Date=class extends RealDate{constructor(...a){super(...(a.length?a:[fixed]));}static now(){return fixed;}};
 const prev=R.create(0,false,{wins:0,rounds:0,muted:true,firstGuide:'done'});assert(R.chooseDaily(prev,17));const s=R.startChapter(prev,0);assert(s&&s.chapterRun.perk===17);R.seat(s,0);setup(s);
 globalThis.Date=RealDate;
 prepare(s,['bandage','pickle'],[['长舌猫',0],['长舌猫',1],['长舌猫',1],['长舌猫',1],['长舌猫',2]]);advance(s,31);
 capture('chapter-bandage-plus-perk17',s,'heal');
 const a=fixtures.at(-1).summary;assert.equal(a.after[1].hp-a.before[1].hp,Math.min(10,65-a.before[1].hp));assert(a.after[1].hp-a.before[1].hp>4);
}
{
 const s=prepare(start(),['rivets','pickle'],[['橘猫',0],['橘猫',0]]);advance(s,31);
 capture('mend-pickle',s,'mend');const a=fixtures.at(-1).summary;assert(a.after[0].door>a.before[0].door&&a.after[0].food-a.before[0].food===3);
}
{
 const s=prepare(start(),['glaze','bandage'],[['长舌猫',0]]);advance(s,31);
 capture('heal-full-door-no-ally',s,'heal');const a=fixtures.at(-1).summary;assert.equal(a.before[0].door,90);assert.equal(a.before[0].food,a.after[0].food);assert(a.before.slice(1).every((v,i)=>v.hp===a.after[i+1].hp));
}
{
 const s=prepare(start(),['pickle'],[['橘猫',0]]);capture('chill-pickle',s,'chill');
 const a=fixtures.at(-1).summary;assert(a.after[0].food-a.before[0].food===3);
}
console.log(JSON.stringify(fixtures));
