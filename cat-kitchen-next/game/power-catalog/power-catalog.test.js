const assert=require('node:assert/strict');
const path=require('node:path');
const R=require(path.resolve(process.argv[2]||'R50-restored-clean/wechat/rules.js'));
const P=require('./power-catalog')(R);
function fresh(){const s=R.create(0,false,{wins:0,rounds:0,firstGuide:'skipped'});R.trailCalibrate(s,'novice');R.seat(s,3);s.rooms.forEach((r,j)=>{r.worldRoom=j;r.worldMap=0;r.layoutVersion=2});s.workshop=true;s.sceneUIVersion=42;return s;}
let n=0,changed=0;
for(const k of Object.keys(R.devices)){
 const s=fresh(),r=s.rooms[3],raw=JSON.stringify(s),q=P.energyForecast(r,5,k,1);
 assert(q&&JSON.stringify(s)===raw);assert.deepEqual(q.before,R.energy(r));
 assert(R.build(s,3,5,k),k+' should have no progression unlock in a fresh legal room with funds');
 assert.deepEqual(q.after,R.energy(r),k);n++;if(q.relevant)changed++;
}
assert.equal(n,68);assert(changed>=5);
let s=fresh(),r=s.rooms[3];
assert(R.finance(s,false)&&R.action(s,3,'stove')&&R.build(s,3,5,'ice'));
for(let i=0;i<14;i++)R.second(s);
assert.equal(r.food,78);
let q=P.energyForecast(r,5,'ice',2);assert.deepEqual(q.before,{made:1,need:1,ice:1});assert.deepEqual(q.after,{made:1,need:2,ice:1});
assert.equal(q.flow,'供/需 1/1→1/2');assert.equal(q.ice,'有效冰喷 1→1级');
assert(R.build(s,3,5,'ice'));assert.deepEqual(q.after,R.energy(r));assert.equal(r.food,2);
assert.equal(P.afterNote('已升级 冰霜喷头',r,'ice'),'已升级 冰霜喷头 · 供1/需2 · 有效冰喷1级');
for(let i=0;i<5;i++)R.second(s);assert.equal(r.food,22);
q=P.visibleForecast(r,0,'power',1);assert.deepEqual(q.before,{made:1,need:2,ice:1});assert.deepEqual(q.after,{made:3,need:2,ice:2});
assert.equal(q.flow,'供/需 1/2→3/2');assert.equal(q.ice,'有效冰喷 1→2级');
assert(R.build(s,3,0,'power'));assert.deepEqual(R.energy(r),q.after);assert.equal(r.food,2);
assert.equal(P.afterNote('发电机 已建造',r,'power'),'发电机 已建造 · 供3/需2 · 有效冰喷2级');
assert.equal(P.visibleForecast(r,1,'spray'),null);
s=fresh();r=s.rooms[3];assert(R.build(s,3,0,'power'));
const j=r.floor.findIndex((c,k)=>k!==0&&Math.abs(c%3-r.floor[0]%3)+Math.abs(Math.floor(c/3)-Math.floor(r.floor[0]/3))===1);assert(j>=0);
q=P.energyForecast(r,j,'bridge');assert(q.after.made>q.before.made);assert(R.build(s,3,j,'bridge'));assert.deepEqual(q.after,R.energy(r));
s=fresh();r=s.rooms[3];while(s.status==='live'&&r.door>0)R.second(s);
assert(s.status==='live'&&r.door===0);q=P.energyForecast(r,0,'crank');assert(q.after.made>q.before.made);assert(R.build(s,3,0,'crank'));assert.deepEqual(q.after,R.energy(r));
assert.equal(P.energyForecast(r,-1,'power'),null);assert.equal(P.energyForecast(r,0,'power'),null);assert(P.visibleForecast(r,1,'charcoal'));
const ctx={selectedGroup:'维修',devicePage:1,catPage:1,bookCats:false};assert.deepEqual(P.bookContext(ctx),ctx);assert.notEqual(P.bookContext(ctx),ctx);
console.log(JSON.stringify({pass:true,catalog:n,relevant:changed,checks:['68 actual fresh builds no unlock and exact energy projection','real ice upgrade1/2 effective1','real power build3/2 effective2','bridge actual adjacency','crank actual broken door','current charcoal state only','context copy','invalid slot/type']}));
