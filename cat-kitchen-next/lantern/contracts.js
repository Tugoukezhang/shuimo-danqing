/* Deterministic checks of the independent game. No old save or asset input. */
const fs=require("fs"),A=require("node:assert/strict"),P=Function(fs.readFileSync(__dirname+"/pantry.js","utf8")+";return Pantry")();
const fresh=(level=0,mode=0,avatar=0,diff=0,home=0,map=P.chapters[level]?.[1]||0)=>P.create({map,level,mode,avatar,diff,home,talent:1,ally:0});
const step=(s,n)=>{while(n-->0)P.tick(s)};
const play=(lvl,diff,auto=true)=>{
 let s=fresh(lvl,0,0,diff),r=s.squad[0],queue=[[0,0],[1,0],[2,39],[3,8],[4,41],[5,8],[6,56],[7,60]],j=0;
 for(let i=0;i<7300&&!s.ending;i++){
 if(auto&&i%20===0){
 const buy=(slot,id)=>P.order(s,{type:"buy",slot,id});
 if(r.door<50)P.spirit(s);if(r.door<35)P.order(s,{type:"fix"});
 if(j<=1||j===2&&r.stove>=2||j===3||j===4||j===5||j<8&&r.stove>=5){
 if(buy(...queue[j]))j++;
 }else if(r.stove<5){P.order(s,{type:"stove"})}
 else {for(let k of [0,5,3])if(P.order(s,{type:"up",slot:k}))break}
 }
 P.tick(s)
 }
 return [s.ending,s.t/1000,s.kills,s.food,P.task(s),s.why]
};
for(let diff=0;diff<3;diff++){
 const runs=Array.from({length:10},(_,lvl)=>play(lvl,diff));
 if(!diff)A.ok(runs.every(r=>r[0]==='won'));
 console.log('script',diff,runs.map(r=>r[0]==='won'?1:0).join(''))
}
console.log('idle',JSON.stringify(play(0,0,false)),P.menu.length,P.menu.reduce((u,m)=>u+m.cap,0));
for(let i=0;i<19;i++)for(let m of [3,4]){
 const s=fresh(-1,m,i,1);
 for(let j=0;j<2000&&!s.ending;j++){if(!P.raidAction(s,'special'))P.raidAction(s,'paw');P.tick(s)}
 A.equal(s.ending,'won')
}
console.log("raids 38")
const cast=Function(fs.readFileSync(__dirname+'/cast.js','utf8')+';return Cast')();
let levels=0;
for(const def of P.menu){
 const s=fresh(0),id=def.id,r=s.squad[0];
 A.ok(P.benefit(id,1).length>3);
 for(let l=1;l<=def.cap;l++){
  const a={type:l===1?'buy':'up',slot:0,id},b=P.bill(id,l-1);
  s.food=b-1;const snap=JSON.stringify(s);
  A.ok(!P.order(s,a));A.equal(JSON.stringify(s),snap);
  s.food=b;A.ok(P.order(s,a));A.equal(s.food,0);A.equal(r.tiles[0].l,l);
  A.equal(P.bill(id,l)===null,l===def.cap);
  if(l>1)A.ok(P.value(id,l)>P.value(id,l-1));
  levels++;
 }
 const refund=Math.floor(r.tiles[0].paid*.55);
 A.ok(P.order(s,{type:'sell',slot:0}));A.equal(s.food,refund);
 A.ok(!P.order(s,{type:'sell',slot:0}));A.equal(s.food,refund)
}
A.equal(levels,342);
for(let map=0;map<27;map++)for(let i=0;i<4;i++){
 const s=fresh(-1,0,6,0,i,map),r=s.squad[i];
 let reached=false;
 for(let n=0;n<1250;n++){
  P.tick(s);const cat=r.cats.find(a=>a.wind>=0);
  if(!cat)continue;
  const hp=r.door;
  step(s,11);A.equal(r.door,hp);
  const checkpoint=JSON.parse(JSON.stringify(s));P.tick(s);P.tick(checkpoint);
  A.deepEqual(checkpoint,s);A.ok(r.door<hp);
  A.equal(s.t-cat.wind,240);reached=true;break
 }
 A.ok(reached)
}
for(let cat=0;cat<19;cat++){
 const s=fresh(-1,3,cat),r=s.squad[0],hp=r.door;
 A.ok(P.raidAction(s,'paw'));step(s,11);A.equal(r.door,hp);
 const saved=JSON.parse(JSON.stringify(s));step(s,1);step(saved,1);
 A.equal(s.t,240);A.ok(r.door<hp);A.deepEqual(s,saved);
 step(s,40);A.ok(!P.raidAction(s,'paw'));step(s,20);A.equal(s.t,1200);
 A.ok(P.raidAction(s,'paw'));
 for(const dir of [-1,1])for(const z of [.94,1.04]){
  const at=z*cast.pawReach(z,1,34);A.ok(Math.abs((dir*at)-dir*34)<1e-9);
  A.ok(z*cast.pawReach(z,.99,34)<34)
 }
}
const lost=fresh(-1,4,0);step(lost,2500);A.equal(lost.ending,'loss');
const borrowed=fresh(-1,0);const b=borrowed.food;
A.ok(P.order(borrowed,{type:'buy',id:0,i:1,slot:0}));
A.equal(borrowed.food,b-27);A.equal(borrowed.squad[1].tiles[0].id,0);
A.ok(P.order(borrowed,{type:'move',i:1}));A.equal(borrowed.home,1);
const room=fresh(-1,0);
A.ok(P.order(room,{type:'buy',id:4,slot:0}));A.ok(!P.power(room.squad[0]).ok);
A.ok(P.order(room,{type:'buy',id:36,slot:1}));A.ok(P.power(room.squad[0]).ok);
console.log('OK. 342 costs, 68 caps/refunds, 108 first contacts, 19 reloads, quick input lock, idle loss, aid, transfer and power.');

const tutor=fresh(0),rr=tutor.squad[0];
A.equal(P.guide(rr,tutor.food).slot,6);
A.ok(P.order(tutor,{type:'buy',slot:6,id:23}));
A.equal(P.guide(rr,tutor.food).slot,3);
A.equal(P.guide(rr,24).message.includes('3 食材'),true);
step(tutor,200);A.equal(tutor.warning,'猫咪');
A.ok(P.order(tutor,{type:'buy',slot:3,id:0}));A.equal(P.guide(rr,tutor.food).slot,-1);
A.equal(P.guide({...rr,tiles:Array(8).fill(rr.tiles[6])},0).slot,-1);
console.log("OK. Opening hint follows available ground, current cost, full floor and arrival.");
