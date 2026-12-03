/* Native host source executed in a deterministic VM mock, not real WeChat. */
'use strict';
const fs=require('node:fs'),vm=require('node:vm'),A=require('node:assert/strict');
const input=JSON.parse(fs.readFileSync(0,'utf8')),copy=x=>JSON.parse(JSON.stringify(x));
function boot(code,store,width,height,dpr=2){
 const canvas={},callbacks={},route=[];let env;
 const w={windowWidth:width,windowHeight:height,pixelRatio:dpr,safeArea:{left:4,right:width-4,top:24,bottom:height-20}};
 const wx={
  createCanvas:()=>canvas,getSystemInfoSync:()=>w,getMenuButtonBoundingClientRect:()=>({bottom:42}),
  createImage:()=>({}),loadSubpackage:q=>q.success(),
  onShow:f=>callbacks.show=f,onHide:f=>callbacks.hide=f,
  onTouchStart:f=>callbacks.start=f,onTouchMove:f=>callbacks.move=f,onTouchEnd:f=>callbacks.end=f,onTouchCancel:f=>callbacks.cancel=f,
  getStorageSync:k=>store.get(k),setStorageSync:(k,v)=>store.set(k,v),
  createInnerAudioContext:()=>({stop(){},play(){}})
 };
 const requireStub=p=>p==='./rules'?{}:p==='./screen'?(_canvas,e)=>{A.equal(_canvas,canvas);env=e;return {
  pointerStart:(...a)=>route.push(a),pointerMove(){},pointerEnd(){},pointerCancel(){},hide(){},tap:(...a)=>route.push(a)
 }}:(()=>{throw Error(p)})();
 const ctx={wx,require:requireStub,module:{exports:{}},console,setTimeout,clearTimeout,requestAnimationFrame:()=>{}};
 vm.runInNewContext(code,ctx,{filename:'native-memory.js'});
 A(env&&callbacks.start&&callbacks.end);
 const dim=()=>[canvas.width,canvas.height],port=()=>copy(env.viewport);
 function touch(){callbacks.start({touches:[{clientX:width/2,clientY:145}]});callbacks.end({touches:[],changedTouches:[{clientX:width/2,clientY:145}]});return copy(route[route.length-1]);}
 return {env,dim,port,touch};
}
const cases=[];
for(const [width,height,dpr] of [[320,568,2],[390,844,3]]){
 const store=new Map([['room-v1',{unchanged:true}]]),base=boot(input.old,new Map(store),width,height,dpr),a=boot(input.new,store,width,height,dpr);
 A.deepEqual(a.dim(),base.dim());A.deepEqual(a.port(),base.port());A.equal(a.env.quality.get(),'high');
 const high=a.dim(),hv=a.port(),route=a.touch();A.deepEqual(route,base.touch());
 A.equal(a.env.quality.set('low'),'low');A.deepEqual(a.dim(),[width*1.25,height*1.25]);A.deepEqual(a.touch(),route);
 for(const k of Object.keys(hv))A(Math.abs(a.port()[k]/1.25-hv[k]/dpr)<1e-9);
 const low=a.dim(),lv=a.port(),b=boot(input.new,store,width,height,dpr);A.equal(b.env.quality.get(),'low');A.deepEqual(b.dim(),low);A.deepEqual(b.port(),lv);A.deepEqual(b.touch(),route);
 A.equal(b.env.quality.set('high'),'high');A.deepEqual(b.dim(),high);A.deepEqual(b.port(),hv);A.deepEqual(b.touch(),route);
 const c=boot(input.new,store,width,height,dpr);A.equal(c.env.quality.get(),'high');A.deepEqual(c.dim(),high);A.deepEqual(c.port(),hv);
 A.deepEqual(store.get('room-v1'),{unchanged:true});A.equal(store.get('kitchen-quality-v1'),'high');
 cases.push({width,height,dpr,high,low,highViewport:hv,lowViewport:lv,logicalTouch:route,exactDefault:true,restartBoth:true,saveUntouched:true});
}
console.log(JSON.stringify({scope:'Actual composed native host in VM wx mock, no native device',cases},null,2));
