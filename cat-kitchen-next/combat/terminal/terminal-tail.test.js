const assert=require('node:assert/strict'),T=require('./terminal-tail');
const a={room:3,kind:'橘猫',hp:20},b={room:3,kind:'橘猫',hp:20},point=()=>({x:10,y:20});
const mark={room:3,kind:a.kind,target:'chef'},record={actor:a,room:3,nominalTarget:'chef',actualTarget:'chef',damage:7,shieldEffect:false};
function make(marks=[mark],records){const t=T.create();t.begin(1000,'workshop',3,[],marks,[a,b],[],point,records);return t;}
let t=make([],[]);assert.equal(t.sample(1000),null);
t=make([mark],[{...record,actualTarget:null,damage:0}]);assert.equal(t.sample(1000),null);
t=make([mark],[record]);assert.equal(t.sample(1000).duration,728);assert.deepEqual(t.sample(1240).receipts.map(r=>r.actor),[a]);assert.equal(t.sample(1727).active,true);assert.equal(t.sample(1728).active,false);assert.equal(t.sample(1728).receipts.length,0);
t=make([mark],[{...record,actualTarget:'shield',damage:0,shieldEffect:true}]);assert.equal(t.sample(1240).active,true);assert.equal(t.sample(1240).receipts[0].actor,a);t.clear();assert.equal(t.sample(1250),null);
t=T.create();t.begin(1000,'workshop',3,[],[mark],[],[],point);assert.equal(t.sample(1000),null);
t=T.create();t.begin(1000,'workshop',3,[],[],[],[{room:3,actor:{room:3,hp:0},target:{x:3,y:2},at:1075,duration:280,miss:false}],point);assert.equal(t.sample(1355).duration,565);assert.equal(t.sample(1355).receipts[0].arrival,355);assert.equal(t.sample(1565).active,false);
console.log('Terminal tail unit checks: exact actor identity, no zero-effect/fallback, shield, bounded contact/shot, hide clear passed');
