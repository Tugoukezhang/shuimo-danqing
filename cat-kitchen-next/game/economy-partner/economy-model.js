/* Exact Stage3 rules via stdin. Fixed + predeclared held-out seeds.
 * No forced HP, time, wallet, victory, or saved-user data; controlled calendar
 * sets the date only. Genuine legal Rules calls produce test histories. */
const {readFileSync}=require('node:fs'),Module=require('module'),path=require('node:path'),assert=require('node:assert/strict');
const ruleFile=path.resolve(process.argv[2]);const m=new Module(ruleFile,module);
m.filename=ruleFile;m.paths=Module._nodeModulePaths(path.dirname(ruleFile));m._compile(readFileSync(0,'utf8'),ruleFile);const R=m.exports;
const clone=s=>structuredClone(s),same=(a,b)=>assert.deepEqual(a,b);
const fixedSeeds=[1,7,23,41,123456],heldSeeds=[20261203,2654435769,8675309,314159,4294967295];
const fixedMaps=[0,9,18],heldMaps=[4,13,25];
const result={finance:{fixed:[],held:[]},daily:{all:[],details:{}},partner:{fixed:[],held:[]},skill:[]};
function classic(map=0,record={wins:0,rounds:0}){const s=R.create(map,false,record);R.seat(s,0);s.workshop=true;s.sceneUIVersion=42;return s}
function finance(map){
 const s=classic(map),p=s.rooms[s.player],others=s.rooms.map(r=>r.food);
 assert.equal(p.food,50);assert(R.finance(s,false));assert.equal(p.food,80);assert.equal(s.debt,30);
 let raw=clone(s);assert(!R.finance(s,false));same(s,raw);
 assert(R.finance(s,true));assert.equal(p.food,50);assert.equal(s.debt,0);
 assert(R.finance(s,false));assert.equal(s.debt,30);
 const j=p.floor.findIndex((_,j)=>R.nearDoor(p,j));assert(j>=0);assert(R.build(s,s.player,j,'spray'));
 const other=p.slots.findIndex(x=>x===null);assert(R.build(s,s.player,other,'spray'));assert(R.action(s,s.player,'stove'));
 assert.equal(p.food,6);raw=clone(s);assert(!R.finance(s,true));same(s,raw);
 for(let i=0;i<4;i++)if(i!==s.player)assert.equal(s.rooms[i].food,others[i]);
 while(p.food<30){assert.equal(s.status,'live');R.second(s)}
 const before=p.food;assert(R.finance(s,true));assert.equal(p.food,before-30);assert.equal(s.debt,0);
 return {map,borrow:30,outstanding:30,insufficient:6,repayAt:s.t,after:p.food};
}
for(const [label,maps] of [['fixed',fixedMaps],['held',heldMaps]])for(const map of maps)result.finance[label].push(finance(map));
const RealDate=Date;
function dateFor(id){
 for(let d=1;d<=31;d++){const day=20261200+d;if(R.dailyOptions(day).includes(id))return {day,d}}
 throw Error('no day');
}
function onDate(d,fn){
 global.Date=class extends RealDate {constructor(...a){super(...(a.length?a:[Date.UTC(2026,11,d,12)]))}static now(){return Date.UTC(2026,11,d,12)}};
 try{return fn()}finally{global.Date=RealDate}
}
function chapter(id,room=0){
 const {day,d}=dateFor(id);return onDate(d,()=>{
  const p=R.create();assert(R.chooseDaily(p,id,day));let snap=clone(p);const next=R.dailyOptions(day).find(x=>x!==id);
  assert(!R.chooseDaily(p,next,day));same(p,snap);
  const s=R.startChapter(p,0);assert(s?.chapterRun?.perk===id);assert(R.preparationLocked(s));
  snap=clone(s);assert(!R.chooseDaily(s,next,day));same(s,snap);
  R.seat(s,room);s.workshop=true;s.sceneUIVersion=42;assert(s.status==='live'&&s.chapterRun.perk===id);
  return {s,day};
 });
}
for(let id=0;id<R.dailyPerks.length;id++){
 const {s,day}=chapter(id);result.daily.all.push({id,day,role:R.dailyPerks[id][0],selected:s.chapterRun.perk,initialFood:s.rooms[0].food,initialCharge:s.guardian.charges,starter:s.rooms[0].slots.at(-1)?.type||null});
 if(id===0)assert.equal(s.rooms[0].food,62);
 if(id===20)assert.equal(s.guardian.charges,2);
}
const evolve=(s,until)=>{while(s.t<until&&s.status==='live')R.second(s);assert.equal(s.t,until)};
let {s}=chapter(2);while(s.status==='live'&&s.rooms[s.player].hp===65)R.second(s);
assert(s.status==='live');const wounded=clone(s),hp=s.rooms[s.player].hp,c=s.guardian.charges;
assert(R.guardianReady(s,s.player,'heal'));assert(R.invokeGuardian(s,s.player,'heal'));assert.equal(s.guardian.charges,c);assert(s.chapterRun.teaUsed);assert(s.rooms[s.player].hp>hp);
while(s.status==='live'&&s.rooms[s.player].hp===65)R.second(s);
assert(s.status==='live'&&R.guardianReady(s,s.player,'heal'));const c2=s.guardian.charges;assert(R.invokeGuardian(s,s.player,'heal'));assert.equal(s.guardian.charges,c2-1);
result.daily.details.tea={firstBefore:c,firstAfter:c,secondBefore:c2,secondAfter:s.guardian.charges,woundedT:wounded.t};
// Search legal no-heal histories to reach the actual zero-charge/free-tea
// boundary; never assign health or charge. Start-time biases are fixed.
let found=null;
for(let room=0;room<4&&!found;room++)for(let start=30;start<=43&&!found;start++)for(const order of [['mend','chill'],['chill','mend']]){
 const z=chapter(2,room).s,spent=[];
 for(let i=0;i<60&&z.status==='live';i++){
  if(z.t>=start)for(let n=0;n<3&&z.guardian.charges>0;n++){
   let used=false;
   const targets=[...Array(4)].map((_,k)=>(room+1+k)%4);
   for(const to of targets)if(!used)for(const kind of order)
    if(R.guardianReady(z,to,kind)){assert(R.invokeGuardian(z,to,kind));spent.push({t:z.t,room:to,kind});used=true;break}
   if(!used)break;
  }
  if(z.rooms[z.player].hp<65&&!z.guardian.charges){
   assert(!z.chapterRun.teaUsed);const before=clone(z);assert(!R.guardianReady(z,z.player,'heal'));assert(!R.invokeGuardian(z,z.player,'heal'));same(z,before);
   found={room,start,order,t:z.t,spent,hp:z.rooms[z.player].hp,charges:z.guardian.charges,rejected:true};break;
  }
  R.second(z);
 }
}
assert(found,'no reachable zero-charge wound found');
result.daily.details.tea.zeroChargeReachable=found;
function control(){const p=R.create(),s=R.startChapter(p,0);R.seat(s,0);s.workshop=true;s.sceneUIVersion=42;return s}
function diffFood(a,b){return a.rooms.map((r,i)=>r.food-b.rooms[i].food)}
let relay=chapter(9).s,plain=control();assert.equal(relay.rooms[0].slots.at(-1).type,'relay');evolve(relay,4);evolve(plain,4);
let df=diffFood(relay,plain);assert.equal(df[0],-2);assert.equal(df.reduce((x,y)=>x+y),0);
result.daily.details.relay={t:4,roomFoodDiff:df};
relay=chapter(9).s;plain=control();
for(const x of [relay,plain]){const j=x.rooms[0].slots.findIndex(v=>!v);assert(R.build(x,0,j,'spray'));assert(R.action(x,0,'stove'))}
evolve(relay,4);evolve(plain,4);df=diffFood(relay,plain);assert.equal(relay.rooms[0].food,plain.rooms[0].food);assert(relay.rooms[0].food<20);
result.daily.details.relay.reserve={food:relay.rooms[0].food,diff:df};
let soup=chapter(11).s;plain=control();assert.equal(soup.rooms[0].slots.at(-1).type,'broth');evolve(soup,41);evolve(plain,41);
assert.equal(soup.rooms[0].hp,plain.rooms[0].hp);assert(soup.rooms[0].hp<65);assert(soup.rooms[0].food>=3);
evolve(soup,42);evolve(plain,42);assert.equal(soup.rooms[0].food-plain.rooms[0].food,-3);assert.equal(soup.rooms[0].hp-plain.rooms[0].hp,4);
result.daily.details.broth={t:42,foodDiff:-3,hpDiff:4};
const combo=chapter(13).s;assert(R.finance(combo,false));let j=combo.rooms[0].slots.findIndex(v=>!v);assert(R.build(combo,0,j,'relay'));let k=combo.rooms[0].slots.findIndex(v=>!v);assert(R.build(combo,0,k,'relay'));const f0=combo.rooms[0].food;assert(R.combine(combo,0,j));assert.equal(combo.rooms[0].food-f0,8);
result.daily.details.combo={normalReturn:8,trackedPaid:combo.rooms[0].slots[j].paidFood,capFormula:'min(total refund,floor(recorded paid/2))'};
function raid(kind,partner,seed){const s=R.create(0,false,{wins:0,rounds:0,raidPartner:partner});assert(R.startRaid(s,kind,seed));return s}
function move(s,k){assert(R.raidTurn(s,k));return s.raid}
function partner(seed,kind){
 const a=raid('橘猫',kind,seed);
 if(kind==='照料'){
  const raw=clone(a);assert(!R.raidTurn(a,'partner'));same(a,raw);
  while(a.raid.hp===5)move(a,'paw');
 }
 while(R.raidSprayIn(a.raid)>1)move(a,'hide');
 const before=clone(a.raid);assert(before.result==='live'&&R.raidSprayIn(before)===1);
 const after=move(a,'partner');assert.equal(after.t,before.t+1);assert(after.partnerUsed);assert.equal(after.food,before.food);assert.equal(after.hitTurn,after.t);
 if(kind==='拆闩'){assert.equal(after.door,Math.max(0,before.door-2));assert.equal(after.hp,before.hp-2)}
 else assert.equal(after.hp,Math.min(5,before.hp+2)-2);
 const raw=clone(a);assert(!R.raidTurn(a,'partner'));same(a,raw);
 return {seed,profile:after.raidProfile,kind,tBefore:before.t,tAfter:after.t,doorBefore:before.door,doorAfter:after.door,hpBefore:before.hp,hpAfter:after.hp,snacksBefore:before.food,snacksAfter:after.food};
}
for(const [label,seeds] of [['fixed',fixedSeeds],['held',heldSeeds]])for(const seed of seeds)for(const kind of ['拆闩','照料'])result.partner[label].push(partner(seed,kind));
for(const seed of [...fixedSeeds,...heldSeeds]){
 const agile=raid('灵巧猫','',seed);while(R.raidSprayIn(agile.raid)>1)move(agile,'hide');const a=clone(agile.raid);move(agile,'skill');assert.equal(agile.raid.hp,a.hp);
 const normal=raid('橘猫','',seed);while(R.raidSprayIn(normal.raid)>1)move(normal,'hide');const b=clone(normal.raid);move(normal,'skill');assert.equal(normal.raid.hp,b.hp-2);
 const tea=raid('尝汤猫','',seed);move(tea,'skill');assert.equal(tea.raid.food,1);
 // Spend actual turns until both wounded and cooldown is ready, preserving one
 // snack via paw while door not fully open or hide to avoid unnecessary hit.
 for(let i=0;i<8&&(!tea.raid.food||tea.raid.hp===5||tea.raid.cooldown);i++){
  if(tea.raid.hp===5&&R.raidSprayIn(tea.raid)===1)move(tea,'paw');else move(tea,'hide');
 }
 if(tea.raid.result==='live'&&tea.raid.food>0&&tea.raid.hp<5&&!tea.raid.cooldown){
  const pre=clone(tea.raid);move(tea,'skill');assert.equal(tea.raid.food,pre.food-1);assert.equal(tea.raid.t,pre.t+1);result.skill.push({seed,teaSnackBefore:pre.food,teaSnackAfter:tea.raid.food,hpBefore:pre.hp,hpAfter:tea.raid.hp});
 }
}
assert(result.skill.length>=5);
console.log(JSON.stringify(result,null,2));
