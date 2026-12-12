/* Numeric drawing/geometry contracts. Run from the repository checkout.
 Pass the R50 wechat/rules.js path as argv[2] for the optional text sweep. */
'use strict';
const path=require('node:path'),fs=require('node:fs'),A=require('node:assert/strict');
const read=k=>fs.readFileSync(path.join(__dirname,k+'.js'),'utf8');
const L=require('../readability/purchase-layout/purchase-layout.js');
const {H,B,C,R}=Function(['../studio/window','../studio/surface','../studio/world','counter','rooms','house','beats'].map(read).join('\n')+'\nreturn {H:SupperHouse,B:SupperBeats,C:SupperCounter,R:SupperRooms}')();
const m=(v,px=14)=>Array.from(v).reduce((n,x)=>n+(x.charCodeAt(0)>127?px:.5*px),0);
const spec={mode:'list',title:'空地6 · 预览',group:'攻击',page:0,pages:4,count:10,wallet:44,cards:['喷水器','排汽风轮','胡椒磨'].map((name,i)=>({name,recommended:!i,priceText:[27,24,30][i]+' 食材'}))};
const area=L.plan(spec,186,50,m),compact=C.list(spec,186,50,m,536);
A.equal(area.h,375);A.equal(compact.h,283);
let cases=0,fit=0;
for(const hit of [50,51,57,66,72])for(let w=142;w<=186;w++)for(const ally of [false,true]){
 const v={...spec,ally,title:(ally?'援建 · ':'')+spec.title};
 const fresh=C.list(v,w,hit,m,536),legacy=L.plan(v,w,hit,m,536);cases++;
 if(!fresh)continue;
 fit++;A.ok(fresh.h<legacy.h);
 const actionable=fresh.rows.filter(r=>!['count','text'].includes(r.kind));
 A.equal(actionable.length,7);
 for(const a of actionable){
  A.ok(a.x>=0&&a.y>=0&&a.x+a.w<=w&&a.y+a.h<=fresh.h&&a.h>=hit&&a.w>=hit);
  for(const b of actionable)if(a!==b)A.ok(a.x+a.w<=b.x||b.x+b.w<=a.x||a.y+a.h<=b.y||b.y+b.h<=a.y)
 }
}
A.equal(C.list({...spec,cards:[{name:'温汤',priceText:'价1234567890123 差1234567890123'}]},186,50,m,536),null);
A.equal(C.list({...spec,mode:'quote'},186,50,m,536),null);
A.equal(C.list(spec,186,50,m,145),null);
console.log('list',area.h,compact.h,{cases,fit});
if(process.argv[2]){
 const rules=require(path.resolve(process.argv[2])),s=rules.create();
 let texts=0,before=0,after=0;
 for(const width of [124,144,168])for(const id of Object.keys(rules.devices))
  for(let j=1;j<=rules.maxLevel(id);j++){
   const v=rules.effectText(id,j,s.rooms[0]),old=L.wrap(v,width,m),next=C.balance(old.slice(),width,m);
   A.equal(old.join('').replace(/\s/g,''),next.join('').replace(/\s/g,''));
   A.equal(old.length,next.length);
   A.ok(next.every((t,i)=>m(t)<=width||old[i]===t));
   before+=old.length>1&&old.at(-1).length===1;after+=next.length>1&&next.at(-1).length===1;texts++;
  }
 A.equal(texts,1026);A.ok(after<before);console.log('font model',{texts,before,after});
}
let stack=[],points=[],count=0;
const g=new Proxy({globalAlpha:1,save(){stack.push(this.globalAlpha)},restore(){A.ok(stack.length);this.globalAlpha=stack.pop()},
 createLinearGradient(){return {addColorStop(){}}},measureText(t){return {width:m(t)}}},{
 get:(obj,method)=>method in obj?obj[method]:(...a)=>{
  if(method==='ellipse')A.ok(a[2]>0&&a[3]>0);
  A.ok(a.every(v=>typeof v==='string'||isFinite(v)),method);
  if(points)points.push([method,...a])
 }
});
const styles=new Set();
for(const id of [0,1,3,4,6,7]){
 for(const ms of [-1,0,16,55,120,240,347,440,559,560]){
  points=[];A.ok(B.fx(g,id,112,147,48,ms/560));
  if(ms<0||ms===560)A.equal(points.length,0);
  else A.deepEqual(points[0],['translate',112,147]);
  if(ms===240)styles.add(JSON.stringify(points));
  A.equal(stack.length,0)
 }
}
A.equal(styles.size,6);
for(const id of [2,5,8])A.ok(!B.fx(g,id,0,0,22,.5));
for(const q of [0,1])A.equal(B.attack(q)+B.flinch(q),0);
A.equal(B.attack(240/480),1);A.equal(B.flinch(90/360),1);
points=null;
for(let t=0;t<=5600;t+=25){
 const reach=Math.pow(Math.max(0,Math.sin((t/1000-1.1)*Math.PI*2/5.6)),2);
 H.paw(g,230-17*reach,5+25*reach,1,reach);H.paw(g,126,5,-1,0);
 B.heat(g,220,300,84,t);A.equal(stack.length,0)
}
for(let map=0;map<27;map++)for(let i=0;i<4;i++)for(const z of [.65,1,2.5]){
 R.yard(g,map);R.paint(g,i,9,20,144*z,139*z,map,z>1);
 R.lane(g,[[{x:180,y:230},{x:180,y:419}]],map);
 R.mount(g,37,48,38*z,18*z,i===0,i===1,true,false);
 A.equal(stack.length,0);count++
}
console.log('contracts',{scenes:count,styles:styles.size,depth:stack.length})
