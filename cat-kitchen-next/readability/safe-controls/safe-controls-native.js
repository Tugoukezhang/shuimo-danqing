/* Exact native host with actual screen dispatch in deterministic VM.
 * Fake Canvas/assets, no genuine native rendering/SDK/compilation. */
'use strict';
const fs=require('node:fs'),vm=require('node:vm'),assert=require('node:assert/strict'),crypto=require('node:crypto');
const source=JSON.parse(fs.readFileSync(0,'utf8')),results=[];
function run(width,height,dpr,insets,cap){
 const [l,t,r,b]=insets,safe={left:l,top:t,right:width-r,bottom:height-b};let ts=0,scheduled=null,handlers={},storage={'room-v1':JSON.parse(JSON.stringify(source.fixture))},env=null,labels=[];
 const props={font:'15px sans-serif',textAlign:'start',globalAlpha:1,measureText(v){return {width:[...String(v)].reduce((n,c)=>n+(c.charCodeAt(0)>255?1:.58),0)*(parseFloat(props.font.match(/[0-9.]+px/)?.[0])||15)};},
  fillText(v,x,y){labels.push({t:String(v),x,y,w:props.measureText(v).width,align:props.textAlign,h:parseFloat(props.font.match(/[0-9.]+px/)?.[0])||15});},
  getTransform(){return {a:1,b:0,c:0,d:1,e:0,f:0}},createLinearGradient(){return {addColorStop(){}}},createRadialGradient(){return {addColorStop(){}}},save(){},restore(){}};
 const g=new Proxy(props,{get(o,k){if(k in o)return o[k];return ()=>{}},set(o,k,v){o[k]=v;return true}});
 const canvas={width:0,height:0,getContext(){return g}};props.canvas=canvas;
 const rctx=vm.createContext({console});vm.runInContext(source.trail+'\n'+source.rules+'\n;globalThis.RulesQA=Rules;',rctx);
 const sctx=vm.createContext({console});vm.runInContext(source.screen+'\n;globalThis.ScreenQA=kitchenScreen;',sctx);
 const wx={createCanvas:()=>canvas,getSystemInfoSync:()=>({windowWidth:width,windowHeight:height,pixelRatio:dpr,safeArea:safe}),getMenuButtonBoundingClientRect:()=>({bottom:cap}),getStorageSync:k=>storage[k]===undefined?undefined:JSON.parse(JSON.stringify(storage[k])),setStorageSync:(k,v)=>{storage[k]=JSON.parse(JSON.stringify(v))},createImage:()=>({width:0,height:0}),loadSubpackage:()=>({onProgressUpdate(){}}),onShow:f=>handlers.show=f,onHide:f=>handlers.hide=f,onTouchStart:f=>handlers.start=f,onTouchMove:f=>handlers.move=f,onTouchEnd:f=>handlers.end=f,onTouchCancel:f=>handlers.cancel=f};
 vm.runInNewContext(source.native,{wx,require:k=>k==='./screen'?((c,e,R)=>{env=e;return sctx.ScreenQA(c,e,R)}):rctx.RulesQA,requestAnimationFrame:f=>{scheduled=f},setTimeout:()=>1,clearTimeout:()=>{}});
 const top=Math.max(t,cap?cap+3:0),scale=Math.min((width-r-l)/360,(height-b-top)/640),left=l+((width-r-l)-360*scale)/2;
 assert(Math.abs(env.viewport.x-left*dpr)<1e-7);assert(Math.abs(env.viewport.y-top*dpr)<1e-7);
 function frame(dt=16){ts+=dt;labels=[];const f=scheduled;assert(f);f(ts);return sctx.nativeQA;}
 function button(label){
  const q=sctx.nativeQA,ls=labels.filter(v=>v.t===label);assert(ls.length,label+' missing '+labels.map(v=>v.t).join('|'));
  for(const v of ls.reverse()){const x=v.align==='center'?v.x:v.x+v.w/2,y=v.y-v.h*.35;const hits=q.buttons.filter(b=>x>=b.x&&x<b.x+b.w&&y>=b.y&&y<b.y+b.h).sort((a,b)=>a.w*a.h-b.w*b.h);if(hits.length)return hits[0];}
  throw Error('no target '+label);
 }
 const point=(x,y)=>({clientX:left+x*scale,clientY:top+y*scale});
 function press(q,dx=0,dy=0){const x=q.x+q.w/2,y=q.y+q.h/2,a=point(x,y),b=point(x+dx,y+dy);handlers.start({touches:[a]});if(dx||dy)handlers.move({touches:[b]});handlers.end({touches:[],changedTouches:[b]});return frame();}
 function tap(k){return press(button(k));}
 function css(q){return {x:left+q.x*scale,y:top+q.y*scale,w:q.w*scale,h:q.h*scale};}
 const dim=(names)=>names.map(k=>({label:k,...css(button(k))}));
 frame();tap('继续守厨房');assert.equal(sctx.nativeQA.page,'workshop');
 const workshop=dim(['56','1/0','90/90','65/65','总图','暂停']);tap('暂停');assert(sctx.nativeQA.scenePaused);const pause=dim(['继续守厨房','声音 · 开','经典观察','保存并返回标题']);
 press(button('继续守厨房'),15);assert(sctx.nativeQA.scenePaused);tap('继续守厨房');tap('总图');assert.equal(sctx.nativeQA.page,'district');
 const district=dim(['56','1/0','90/90','65/65','回己灶','暂停','−','全览','＋']);
 const before=JSON.stringify(sctx.nativeQA.view);press(button('＋'),15);assert.equal(JSON.stringify(sctx.nativeQA.view),before);
 tap('全览');assert.equal(sctx.nativeQA.view.mode,'fit');tap('＋');assert.equal(sctx.nativeQA.view.mode,'focus');tap('回己灶');assert.equal(sctx.nativeQA.page,'workshop');assert.equal(sctx.nativeQA.room,3);
 const raw=JSON.stringify(storage['room-v1']);tap('暂停');tap('保存并返回标题');assert.equal(sctx.nativeQA.page,'title');assert.equal(JSON.stringify(storage['room-v1']),raw);
 for(const q of [...workshop,...district,...pause]){assert(q.w>=44-0.01&&q.h>=44-0.01,JSON.stringify(q));assert(q.x>=l-1e-5&&q.y>=top-1e-5&&q.x+q.w<=width-r+1e-5&&q.y+q.h<=height-b+1e-5);}
 return {width,height,dpr,safeArea:safe,cap,scale,workshop,district,pause,backing:[canvas.width,canvas.height],stateSHA:crypto.createHash('sha256').update(typeof raw==='string'?raw:JSON.stringify(raw)).digest('hex'),pass:true};
}
for(const args of [[320,568,2,[4,44,4,34],61],[390,844,3,[4,44,4,34],63],[320,568,3,[12,74,12,48],90],[390,844,2,[18,96,18,62],108],[320,568,2,[0,0,0,0],0],[390,844,3,[0,0,0,0],0]]){
 try{results.push(run(...args));}catch(e){results.push({args,pass:false,error:String(e),stack:e.stack.slice(0,1400)});}
}
console.log(JSON.stringify(results));
