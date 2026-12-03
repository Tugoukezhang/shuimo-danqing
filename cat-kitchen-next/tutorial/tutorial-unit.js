const assert=require('node:assert/strict');
const path=require('node:path');
const R=require(path.resolve(process.argv[2]||'R50-restored-clean/wechat/rules.js'));
const tutorial=require('./tutorial-guide')(R);
function fresh(guide='edge'){
 const s=R.create(0,false,{wins:0,rounds:0,firstGuide:guide});
 R.trailCalibrate(s,'novice'); R.seat(s,3);
 s.rooms.forEach((r,j)=>{r.worldRoom=j;r.worldMap=s.map;r.layoutVersion=2;});
 return s;
}
const state=s=>JSON.stringify(s);
let s=fresh(),r=s.rooms[3],door=tutorial.recommended(s,3)[0].slot;
assert(r.floor.map((_,i)=>R.nearDoor(r,i)).filter(Boolean).length===1);
assert.equal(tutorial.quote(s,3,door).price,27);
assert.equal(tutorial.select(s,3,0),false);assert.equal(s.record.firstGuide,'edge');
assert.equal(tutorial.select(s,1,door),false);assert.equal(s.record.firstGuide,'edge');
assert(tutorial.select(s,3,door));assert.equal(s.record.firstGuide,'build');
assert.match(tutorial.hint(s,3,{kind:'build',room:3,slot:door}),/^3\/3/);
tutorial.close(s,{kind:'build',room:3,slot:door});assert.equal(s.record.firstGuide,'edge');
tutorial.select(s,3,door);
assert(tutorial.build(s,3,door,'repair'));assert.equal(s.record.firstGuide,'build');assert.equal(r.food,18);
tutorial.close(s,{kind:'build',room:3,slot:door});assert.equal(s.record.firstGuide,'edge');
let q=tutorial.recommended(s,3)[0];assert.equal(q.price,27);assert.equal(q.shortfall,9);assert.equal(q.nearDoor,false);
tutorial.select(s,3,q.slot);assert.equal(tutorial.shortageBadge(s,3,q.slot,'spray'),'价27 差9');
const before=state(s);assert(!tutorial.build(s,3,q.slot,'spray'));assert.equal(state(s),before);
while(r.food<q.price)R.second(s);
assert(tutorial.build(s,3,q.slot,'spray'));assert.equal(s.record.firstGuide,'done');assert.equal(r.slots[q.slot].type,'spray');
const outcomes=[{case:'repair/shortfall/recovery',ticks:s.t,repairPrice:32,foodAfterRepair:18,sprayPrice:27,shortfall:9,returnedFood:r.food,guide:s.record.firstGuide}];
for(const guide of ['skipped','done',undefined,'build','edge']){
 const cs=fresh(guide);if(guide===undefined)delete cs.record.firstGuide;
 const baseline=JSON.parse(state(cs));const j=cs.rooms[3].slots.indexOf(null);
 const old=state(cs);tutorial.hint(cs,3,null);tutorial.recommended(cs,3);assert.equal(state(cs),old);
 assert(tutorial.build(cs,3,j,'spray'));assert(R.build(baseline,3,j,'spray'));
 if(guide==='build'||guide==='edge')baseline.record.firstGuide='done';
 assert.deepEqual(cs,baseline);outcomes.push({case:'preserve/complete '+String(guide),actualGuide:cs.record.firstGuide??null});
}
s=fresh();assert(tutorial.firstSprayer(s,false));assert.equal(s.record.firstGuide,'done');outcomes.push({case:'legacy quick successful',food:s.rooms[3].food});
s=fresh();r=s.rooms[3];assert(R.build(s,3,0,'repair'));assert.equal(r.food,18);
let raw=state(s);assert(!tutorial.firstSprayer(s,false));assert.equal(state(s),raw);assert(tutorial.firstSprayer(s,true));assert.equal(s.record.firstGuide,'done');assert.equal(s.debt,30);
outcomes.push({case:'legacy quick borrow',food:r.food,debt:s.debt});
s=fresh();r=s.rooms[3];
const cells=r.floor;door=tutorial.recommended(s,3)[0].slot;
const neighbour=cells.findIndex((v,j)=>j!==door&&Math.abs(v%3-cells[door]%3)+Math.abs(Math.floor(v/3)-Math.floor(cells[door]/3))===1);
assert(neighbour>=0);assert(R.build(s,3,neighbour,'bench'));
q=tutorial.quote(s,3,door);assert.equal(q.price,24);assert.equal(q.wallet,26);
tutorial.select(s,3,door);assert.equal(tutorial.hint(s,3,{kind:'build',room:3,slot:door}),'3/3 建喷水器24粮 · 库26');
assert(tutorial.build(s,3,door,'spray'));assert.equal(r.food,2);
outcomes.push({case:'real bench discount',price:q.price,paid:q.wallet-r.food,remaining:r.food});
console.log(JSON.stringify({passed:true,outcomes},null,2));
