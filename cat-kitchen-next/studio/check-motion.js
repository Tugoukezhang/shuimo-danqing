/* Deterministic Canvas draw contracts only. No image capture or frame-rate inference. */
'use strict';
const fs=require('node:fs'),path=require('node:path'),assert=require('node:assert/strict');
const source=['window','surface','world','motion'].map(key=>fs.readFileSync(path.join(__dirname,key+'.js'),'utf8')).join('\n');
const {top,action,shortcut,room,yard,mount,bolt,touch,stride}=Function(source+'\nreturn {...HearthSurface,...HearthPlan,...HearthMotion}')();
let depth=0,draws=0,history=[];
const size={moveTo:2,lineTo:2,quadraticCurveTo:4,bezierCurveTo:6,ellipse:7,translate:2,scale:2,rotate:1,fillRect:4};
const g=new Proxy({globalAlpha:1,save(){depth++},restore(){assert.ok(depth>0);depth--;this.globalAlpha=1},
 measureText(t){return {width:t.length*13}},
 createLinearGradient(){return {addColorStop(){}}}},{
 get:(t,k)=>k in t?t[k]:(...a)=>{
  if(k in size)assert.equal(a.length,size[k],k);
  if(k==='ellipse')assert.ok(a[2]>0&&a[3]>0);
  assert.ok(a.every(v=>typeof v==='string'||Number.isFinite(v)),k);
  if(history)history.push([k,...a]);draws++
 }
});
let titleFrames=0,plans=0,impacts=0;
for(const h of [640,779.08]){
 for(let t=0;t<=5600;t+=50){
  history=null;top(g,h,t,'','high',false);
  assert.equal(depth,0);titleFrames++
 }
 action(g,30,h-212,300,60,'开始守灶',true,'新手');
 for(let i=0;i<4;i++)shortcut(g,8+i*86,h-130,86,'菜单',['cat','chef','bench','book'][i])
}
for(let map=0;map<27;map++){
 yard(g,map);
 for(let i=0;i<4;i++)for(let z of [.7,1,2.1]){
  room(g,i,12,24,138*z,143*z*(z>1?1.4:1),map,z>1);plans++;
  mount(g,36,48,36*z,18*z,i===0,i===1,true,i===2);assert.equal(depth,0)
 }
}
for(let z of [.6,1,1.7])for(let ice of [false,true])for(const dir of [[1,0],[1,1],[-1,-.8],[0,1]]){
 history=[];bolt(g,120,84,...dir,ice,z);
 assert.deepEqual(history[0],['translate',120,84]);assert.equal(depth,0)
}
function sample(id,u){
 history=[];assert.ok(touch(g,id,102,159,44,u));assert.equal(depth,0);
 if(u<0||u>=1)assert.equal(history.length,0);
 else assert.deepEqual(history[0],['translate',102,159]);
 return JSON.stringify(history)
}
let silhouettes=new Set();
for(const id of [0,1,2,6]){
 for(const age of [-1,0,16,90,160,280,400,559,560,800]){
  const frame=sample(id,age/560);
  assert.equal(frame,sample(id,age/560));impacts++
 }
 silhouettes.add(sample(id,.3))
}
assert.equal(silhouettes.size,4);
for(const ms of [0,20,36,190,215,220])assert.equal(stride(ms,220,0),0);
assert.equal(stride(110,220,0),1);
for(let t=0;t<=600;t++)assert.ok(stride(t,220,0)>=0&&stride(t,220,0)<=1);
console.log({titleFrames,plans,impacts,distinct:silhouettes.size,depth,draws})
