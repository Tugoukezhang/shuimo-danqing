const assert=require('node:assert/strict');
const path=require('node:path');
const R=require(path.resolve(process.argv[2]||'R50-restored-clean/wechat/rules.js'));
const v=require('./commerce-hud')(R);
function fresh(){const s=R.create(0,false,{wins:0,rounds:0,firstGuide:'skipped'});R.trailCalibrate(s,'novice');R.seat(s,3);s.rooms.forEach((r,i)=>{r.worldRoom=i;r.worldMap=0;r.layoutVersion=2});s.sceneUIVersion=42;return s;}
let s=fresh(),r=s.rooms[3],initial=JSON.stringify(s);
const count=Object.keys(R.devices).length;assert.equal(count,68);
for(const type of Object.keys(R.devices)){
 const q=v.quote(s,3,5,type);assert(q&&q.name===R.devices[type].name&&q.effect===R.calibratedEffectText(s,type,1,r));
 assert.equal(q.price,R.constructionCost(r,5,type,1));assert.equal(q.wallet,50);assert.equal(q.shortfall,Math.max(0,q.price-50));
 assert(v.confirmation(s,{kind:'build',room:3,slot:5,quoteType:type},q));
 assert(!v.confirmation(s,{kind:'build',room:3,slot:4,quoteType:type},q));
}
assert.equal(JSON.stringify(s),initial);
assert(R.build(s,3,5,'repair'));let q=v.quote(s,3,0,'spray');assert.equal(q.price,27);assert.equal(q.wallet,18);assert.equal(q.shortfall,9);assert.equal(v.cardPrice(q.price,q.wallet,r.hp),'价27 差9');assert.equal(v.payLabel(q),'缺 9 食材');
assert(!v.confirmation(s,{kind:'build',slot:0,room:3,quoteType:'spray'},q));
const before=JSON.stringify(s);v.quote(s,3,0,'spray');assert.equal(JSON.stringify(s),before);
while(r.food<q.price)R.second(s);
assert(v.confirmation(s,{kind:'build',slot:0,room:3,quoteType:'spray'},q));
assert(R.build(s,3,0,'spray'));assert.equal(r.food,1);assert(!v.confirmation(s,{kind:'build',slot:0,room:3,quoteType:'spray'},q));
s=fresh();r=s.rooms[3];const near=5,adj=r.floor.findIndex((x,j)=>j!==near&&Math.abs(x%3-r.floor[near]%3)+Math.abs(Math.floor(x/3)-Math.floor(r.floor[near]/3))===1);
q=v.quote(s,3,near,'spray');assert.equal(q.price,27);
assert(R.build(s,3,adj,'bench'));const q2=v.quote(s,3,near,'spray');assert.equal(q2.price,24);
assert(!v.confirmation(s,{kind:'build',room:3,slot:near,quoteType:'spray'},q));assert(v.confirmation(s,{kind:'build',room:3,slot:near,quoteType:'spray'},q2));
assert(R.build(s,3,near,'spray'));assert.equal(r.food,2);
s=fresh();const ally=s.trail.occupancy.findIndex(x=>x==='helper');assert(ally>=0);
q=v.quote(s,ally,0,'repair');assert.equal(q.wallet,s.rooms[s.player].food);
assert(R.build(s,ally,0,'repair'));assert.equal(s.rooms[s.player].food,18);
assert.equal(v.quote(s,3,-1,'spray'),null);assert.equal(v.quote(s,3,0,'no-such'),null);
s=fresh();while(s.status==='live'&&s.rooms[3].hp>=25)R.second(s);
const st=v.statuses(s,3);assert(st.doorDanger&&st.hpDanger);assert.equal(st.door,s.rooms[3].door+'/90');assert.equal(st.hp,s.rooms[3].hp+'/65');assert.equal(st.wallet,String(s.rooms[3].food));assert.equal(st.power,R.energy(s.rooms[3]).made+'/'+R.energy(s.rooms[3]).need);
s.status='lost';q=v.quote(s,3,0,'spray');assert(!q.active&&!q.allowed);
console.log(JSON.stringify({pass:true,catalog:count,checks:['68 real quotes/effects no mutation','wrong slot blocks','actual repair shortage 9','actual production and purchase','stale price rejects changed bench discount','allied wallet','current HUD values','terminal inactive']}));
