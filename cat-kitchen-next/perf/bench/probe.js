/* Read-only RAF/paint-command observer for actual Chromium. No virtual clock,
 * pixel readback, media persistence, rule mutations, or per-frame CDP calls.
 * The optional diagnostic freeze lives in the separately recorded source
 * probe; it is never used for the normal-live A/A verdict. */
(()=>{
 'use strict';
 const nativeRAF=window.requestAnimationFrame.bind(window),C=CanvasRenderingContext2D.prototype;
 const originalText=C.fillText,originalImage=C.drawImage;
 let current=null,raf=null,capture=null,labels=[],textInstalled=false,pending=null,reader=null;
 let recording=false,windowStart=0,windowEnd=0,frames=[],tickTrace=[],lastTick=null,frameNumber=0;
 let lastScene=null,title=null,lastCapture=null,ready=null,firstMainImage=null,lastResponse=null;
 let titleWait=null,continuePlan=null,continuePromise=null;
 const now=()=>performance.now();
 const main=g=>g.canvas===document.querySelector('canvas');
 const cssRect=(g,x,y,w,h)=>{const m=g.getTransform(),b=g.canvas.getBoundingClientRect(),kx=b.width/g.canvas.width,ky=b.height/g.canvas.height;
  return {x:b.x+(m.a*x+m.c*y+m.e)*kx,y:b.y+(m.b*x+m.d*y+m.f)*ky,w:Math.abs(m.a*w)*kx,h:Math.abs(m.d*h)*ky};};
 function textHook(t,x,y,...a){
  if(capture&&main(this)){
   const n=Math.min(this.measureText(String(t)).width,a[0]??Infinity),l=this.textAlign==='center'?x-n/2:['right','end'].includes(this.textAlign)?x-n:x;
   const f=parseFloat((this.font.match(/[0-9.]+px/)||['0'])[0]);
   labels.push({t:String(t),...cssRect(this,l,y,n,f)});
  }
  return originalText.call(this,t,x,y,...a);
 }
 function startCapture(spec){
  capture=spec;if(!textInstalled){C.fillText=textHook;textInstalled=true;}
 }
 function finishCapture(){
  capture=null;if(textInstalled){C.fillText=originalText;textInstalled=false;}
 }
 function matches(c,p,paused){return c&&c.page===p&&(c.paused===undefined||c.paused===paused);}
 startCapture({page:'title',label:'继续守厨房',kind:'coldTitle'});
 C.drawImage=function(...args){
  if(firstMainImage===null&&main(this)){
   const start=now();C.drawImage=originalImage;
   const value=originalImage.apply(this,args);firstMainImage={start,end:now()};return value;
  }
  return originalImage.apply(this,args);
 };
 const readyTimer=setInterval(()=>{
  try{if(typeof assets!=='undefined'&&Object.keys(assets).length&&Object.values(assets).every(v=>v.naturalWidth>0)){
   ready={observedAt:now(),count:Object.keys(assets).length};clearInterval(readyTimer);
  }}catch{}
 },25);
 document.addEventListener('pointerup',e=>{
  if(pending&&pending.inputAt===null&&e.isTrusted&&e.pointerType==='touch'){
   pending.inputAt=now();pending.trusted=true;pending.pointerType=e.pointerType;
  }
 },true);
 window.requestAnimationFrame=function(cb){
  return nativeRAF(ts=>{
   const start=now();raf={ts,start,game:false};
   try{return cb(ts)}finally{
    const end=now();
    if(raf.game&&current){
     current.callbackStart=start;current.callbackEnd=end;current.callbackMs=end-start;
     if(!title&&current.page==='title'&&current.captured?.labels.some(v=>v.t==='继续守厨房')){
      title={rafTs:ts,callbackStart:start,callbackEnd:end,capture:current.captured};
      if(titleWait){const tw=titleWait;titleWait=null;prepareContinue(tw.freeze,tw.warm,tw.duration);tw.resolve(title);}
     }
     if(pending&&pending.inputAt!==null&&current.response&&current.captured){
      lastResponse={name:pending.name,inputAt:pending.inputAt,firstRafTs:ts,callbackStart:start,callbackEnd:end,latencyMs:end-pending.inputAt,
       rafFromInputMs:ts-pending.inputAt,paintCommandProxy:true,trusted:pending.trusted,pointerType:pending.pointerType,page:current.page,
       paused:current.paused,capture:current.captured};pending=null;
      if(lastResponse.name==='continue'&&continuePlan){
       const plan=continuePlan;continuePlan=null;clearTimeout(plan.timeout);
       // One page-local time deadline begins at the ACTUAL first correct
       // workshop callback end. No Python read/evaluate roundtrips before
       // the warm timer or sample opening.
       const first={response:lastResponse,state:readState(),scene:lastScene,geometry:geometry(),assetsAtResponse:ready};
       sampleFrom(end,plan.warm,plan.duration).then(sample=>plan.resolve({first,sample}),plan.reject);
      }
     }
     if(recording&&start>=windowStart){
      frames.push(current);
      if(lastTick!==current.t){tickTrace.push({t:current.t,status:current.status,local:current.local,total:current.total,hp:current.hp,door:current.door,shield:current.shield,food:current.food,shots:current.shots,contacts:current.contacts});lastTick=current.t;}
     }
    }
    raf=null;current=null;
   }
  });
 };
 function begin(ts){
  if(!raf)return;
  raf.game=true;labels=[];
  current={ts,phase:ts,pose:null,bodyCalls:0,allPoses:null,fx:0,fxCells:null,projectiles:0,camera:null};
  if(recording&&frameNumber++%12===0){current.allPoses=[];current.fxCells=Array(9).fill(0);}
 }
 function pose(kind,p,x,y,walkingSheet,attackSheet,walkingFrame,attackFrame){
  if(!recording||!current)return;
  current.bodyCalls++;
  const data=()=>[kind,p,walkingSheet?'motion-walk':attackSheet?'motion-attack':'atlas',walkingSheet?walkingFrame:attackSheet?attackFrame:p,x,y];
  // First actual body, favor the first orange atlas invocation. It is a
  // representative draw call, not a persistent actor ID or display frame.
  if(!current.pose||kind==='橘猫'&&current.pose[0]!=='橘猫')current.pose=data();
  if(current.allPoses)current.allPoses.push(data());
 }
 function fx(cell){if(recording&&current){current.fx++;if(current.fxCells&&Number.isInteger(cell)&&cell>=0&&cell<9)current.fxCells[cell]++;}}
 function projectile(){if(recording&&current)current.projectiles++;}
 function camera(z,zy,room){if(current)current.camera=[z,zy??z,room];}
 function finish(g,buttons,page,paused,room,s,clock,phase,sceneTop,sceneBottom){
  if(!current)return;
  let local=0,total=0;for(const a of s.cats){if(!a.delay&&a.hp>0){total++;if(a.room===room)local++;}}
  const r=s.rooms[room];
  Object.assign(current,{page,paused,room,t:s.t,status:s.status,clock,phase,local,total,hp:r?.hp,door:r?.door,shield:r?.shield,food:r?.food,
   shots:s.shots?.length??0,contacts:s.contacts?.length??0,sceneTop,sceneBottom});
  lastScene={page,paused,t:s.t,status:s.status,room,local,total,camera:current.camera,clock};
  if(matches(capture,page,paused)&&(!capture.label||labels.some(v=>v.t===capture.label))){
   const b=buttons.map(q=>({...cssRect(g,q.x,q.y,q.w,q.h),custom:typeof q.hit==='function'}));
   const cap={labels:labels.slice(),targets:b,scene:lastScene};lastCapture=cap;current.captured=cap;
   if(pending&&pending.inputAt!==null&&pending.name===capture.kind)current.response=true;
   finishCapture();
  }
 }
 function expectInput(name,page,paused,label){
  pending={name,inputAt:null,trusted:false};lastResponse=null;lastCapture=null;
  startCapture({kind:name,page,paused,label});
 }
 function captureNext(page,paused,label){lastCapture=null;startCapture({kind:'manual',page,paused,label});}
 function readState(){return reader?reader():null;}
 function geometry(){
  const c=document.querySelector('canvas'),b=c.getBoundingClientRect();
  return {css:[b.width,b.height],backing:[c.width,c.height],dpr:devicePixelRatio,scale:[c.width/b.width,c.height/b.height],quality:quality4.get(),ua:navigator.userAgent};
 }
 function prepareContinue(freeze,warm,duration){
  window.__qaPerf.freeze=freeze;
  continuePromise=new Promise((resolve,reject)=>{
   continuePlan={warm,duration,resolve,reject,timeout:setTimeout(()=>reject(Error('continue response timeout')),45000)};
  });
  expectInput('continue','workshop',false,'暂停');
 }
 function waitTitleAndPrepare(freeze,warm,duration){
  return new Promise((resolve,reject)=>{
   if(title){prepareContinue(freeze,warm,duration);resolve(title);}
   else {titleWait={freeze,warm,duration,resolve};setTimeout(()=>{if(titleWait){titleWait=null;reject(Error('title capture timeout'))}},45000);}
  });
 }
 function sampleFrom(responseEnd,warmMs,durationMs){
  if(recording)throw Error('sample already active');
  return new Promise(resolve=>{
   setTimeout(()=>{
    const stateStart=readState(),sceneStart=lastScene,assetReadyBefore=!!ready;
    frames=[];tickTrace=[];lastTick=null;frameNumber=0;windowStart=now();windowEnd=0;recording=true;
    setTimeout(()=>{
     windowEnd=now();recording=false;const stateEnd=readState(),sceneEnd=lastScene;
     resolve({start:windowStart,end:windowEnd,actualMs:windowEnd-windowStart,warmActualMs:windowStart-responseEnd,
      assetReadyBefore,sceneStart,sceneEnd,stateStart,stateEnd,frames,tickTrace});
    },durationMs);
   },Math.max(0,responseEnd+warmMs-now()));
  });
 }
 window.__qaPerf={freeze:false,setReader:f=>{reader=f},begin,pose,fx,projectile,camera,finish,
  title:()=>title,cold:()=>({title:title?{rafTs:title.rafTs,callbackStart:title.callbackStart,callbackEnd:title.callbackEnd}:null,firstMainImage,assetsDimensionsReady:ready}),
  captureNext,capture:()=>lastCapture,expectInput,response:()=>lastResponse,readState,scene:()=>lastScene,sampleFrom,waitTitleAndPrepare,awaitContinueSample:()=>continuePromise};
})();
