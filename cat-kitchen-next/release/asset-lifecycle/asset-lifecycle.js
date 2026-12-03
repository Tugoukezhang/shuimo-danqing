/* Independent resource/audio boundary. Existing source strings and game rules
 * stay unchanged. Retry only missing resources, bounded per real foreground
 * or offline→online transition. Never replay a failed sound automatically. */
const KitchenAssetLifecycle6=(()=>{
 'use strict';
 const LIMIT=3,PACKAGE_IDLE_MS=15000,IMAGE_IDLE_MS=10000;
 const CUES=Object.freeze(['seat','buy','hit','alarm','freeze','break','reward','shield','net']);
 const safe=fn=>{try{return fn()}catch{return undefined}};
 const timerAPI=()=>({later:(f,t)=>setTimeout(f,t),cancel:t=>clearTimeout(t),now:()=>Date.now()});
 function nativeImages(wx,images,api=timerAPI()){
  const groups=new Map();let visible=true;
  const missing=r=>r.list.filter(a=>!images[a.key]);
  function clearTimer(r,k){if(r[k]!=null){api.cancel(r[k]);r[k]=null}}
  function current(r,t){return r.token===t;}
  function arm(r,t,delay){
   clearTimer(r,'watchdog');
   if(visible&&current(r,t))r.watchdog=api.later(()=>{r.watchdog=null;finish(r,t)},delay);
  }
  function finish(r,t){
   if(!current(r,t))return;
   clearTimer(r,'watchdog');r.token=null;
   for(const f of t.cleanup)safe(f);
   if(!missing(r).length){r.attempts=0;return;}
   if(visible&&r.attempts<LIMIT&&!r.retry)
    r.retry=api.later(()=>{r.retry=null;start(r)},500*r.attempts);
  }
  function decode(r,t){
   if(!current(r,t))return;
   if(!visible){finish(r,t);return;}
   t.phase='image';const list=missing(r);let remaining=list.length;
   if(!remaining){finish(r,t);return;}
   arm(r,t,IMAGE_IDLE_MS);
   for(const a of list){
    let settled=false,im=null;
    const done=ok=>{
     if(settled||!current(r,t))return;settled=true;
     if(im){safe(()=>{im.onload=null;im.onerror=null})}
     if(ok&&im&&Number.isFinite(im.width)&&im.width>0)images[a.key]=im;
     if(--remaining===0)finish(r,t);
    };
    try{
     im=wx.createImage();
     t.cleanup.push(()=>{im.onload=null;im.onerror=null});
     im.onload=()=>done(true);im.onerror=()=>done(false);im.src=a.path;
    }catch{done(false);}
   }
  }
  function start(r){
   if(!visible||r.token||r.retry!=null||r.attempts>=LIMIT||!missing(r).length)return;
   // Never pretend an unavailable subpackage API loaded the package.
   if(!r.readyPackage&&typeof wx.loadSubpackage!=='function')return;
   r.attempts++;const t={phase:'package',cleanup:[],progress:0,bytes:0};r.token=t;
   if(r.readyPackage){decode(r,t);return;}
   let settled=false;
   const done=ok=>{
    if(settled||!current(r,t))return;settled=true;clearTimer(r,'watchdog');
    if(!ok){finish(r,t);return;}
    r.readyPackage=true;decode(r,t);
   };
   arm(r,t,PACKAGE_IDLE_MS);
   try{
    const task=wx.loadSubpackage({name:r.name,success(){done(true)},fail(){done(false)},complete(){if(!settled)done(false)}});
    // Official task progress; only advancing progress/bytes refreshes the
    // inactivity window, never a repeated identical callback.
    safe(()=>task?.onProgressUpdate?.(p=>{
     if(settled||!current(r,t)||t.phase!=='package')return;
     const progress=Number.isFinite(p?.progress)?p.progress:0,bytes=Number.isFinite(p?.totalBytesWritten)?p.totalBytesWritten:0;
     if(progress>t.progress||bytes>t.bytes){t.progress=Math.max(t.progress,progress);t.bytes=Math.max(t.bytes,bytes);arm(r,t,PACKAGE_IDLE_MS);}
    }));
   }catch{done(false);}
  }
  function request(group){
   const [name,dir,files]=group;let r=groups.get(name);
   if(!r){r={name,readyPackage:!dir,attempts:0,token:null,retry:null,watchdog:null,
    list:files.map(file=>{const stem=file.split('.')[0];return {key:stem.replace(/-([a-z])/g,(_,c)=>c.toUpperCase()),path:dir+file+(dir&&!file.includes('.')?'.png':'')}})};
    groups.set(name,r);
   }
   start(r);
  }
  function hide(){
   if(!visible)return;visible=false;
   for(const r of groups.values()){clearTimer(r,'retry');clearTimer(r,'watchdog');}
  }
  function show(){
   if(visible)return;visible=true;
   for(const r of groups.values()){
    if(!missing(r).length)continue;
    // A pending real task remains the same task; do not duplicate it.
    r.attempts=r.token?1:0;
    if(r.token)arm(r,r.token,r.token.phase==='package'?PACKAGE_IDLE_MS:IMAGE_IDLE_MS);else start(r);
   }
  }
  return Object.freeze({request,hide,show});
 }
 function webImages(assets,make,api=timerAPI()){
  const records=new Map();let visible=true,wasOffline=false;
  function clear(r,k){if(r[k]!=null){api.cancel(r[k]);r[k]=null}}
  function finish(r,t,ok){
   if(r.token!==t)return;clear(r,'watchdog');r.token=null;
   if(t.im)safe(()=>{t.im.onload=null;t.im.onerror=null});
   if(ok){r.loaded=true;r.attempts=0;return;}
   if(visible&&r.attempts<LIMIT&&r.retry==null)r.retry=api.later(()=>{r.retry=null;start(r)},500*r.attempts);
  }
  function arm(r,t){clear(r,'watchdog');if(visible&&r.token===t)r.watchdog=api.later(()=>{r.watchdog=null;finish(r,t,false)},IMAGE_IDLE_MS);}
  function start(r){
   if(!visible||r.loaded||r.token||r.retry!=null||r.attempts>=LIMIT)return;
   r.attempts++;const t={im:null};r.token=t;arm(r,t);
   try{
    const im=make();t.im=im;assets[r.key]=im;
    im.onload=()=>finish(r,t,Number.isFinite(im.naturalWidth)&&im.naturalWidth>0);
    im.onerror=()=>finish(r,t,false);im.src=r.source;
   }catch{finish(r,t,false);}
  }
  function add(key,source){if(records.has(key))return;const r={key,source,loaded:false,attempts:0,token:null,retry:null,watchdog:null};records.set(key,r);start(r);}
  function hide(){if(!visible)return;visible=false;for(const r of records.values()){clear(r,'retry');clear(r,'watchdog')}}
  function resetMissing(){
   for(const r of records.values()){
    if(r.loaded)continue;
    clear(r,'retry');r.attempts=r.token?1:0;
    if(r.token)arm(r,r.token);else start(r);
   }
  }
  function show(){if(visible)return;visible=true;resetMissing();}
  function offline(){wasOffline=true;}
  function online(){if(!wasOffline)return;wasOffline=false;if(visible)resetMissing();}
  return Object.freeze({add,hide,show,offline,online});
 }
 function audioBank(publicCues,platform,api=timerAPI()){
  const records=new Map();let visible=true,wasOffline=false;
  function add(n,source,eager=false){
   if(records.has(n))return;
   const r={n,source,ctx:null,detach:null,failures:0,retryAt:0,seq:0};records.set(n,r);
   if(eager)ensure(r);
  }
  function invalidate(r,ctx){
   if(r.ctx!==ctx)return;
   const detach=r.detach;r.ctx=null;r.detach=null;r.seq++;
   r.failures++;r.retryAt=api.now()+500*r.failures;
   publicCues[r.n]=null;
   if(detach)safe(detach);
   if(ctx)safe(()=>platform.retire(ctx));
  }
  function ensure(r){
   if(r.ctx)return r.ctx;
   if(!visible||r.failures>=LIMIT||api.now()<r.retryAt)return null;
   try{
    const a=platform.make(r.source);if(!a)throw Error('No audio context');
    r.ctx=a;publicCues[r.n]=a;
    const detach=platform.listen(a,()=>invalidate(r,a));
    if(r.ctx===a)r.detach=detach;
    else if(detach)safe(detach);
    return r.ctx;
   }catch{invalidate(r,r.ctx);return null;}
  }
  function sound(n){
   if(!visible)return;
   const r=records.get(n);if(!r)return;let a=r.ctx;
   if(a&&safe(()=>platform.broken(a))){invalidate(r,a);return;}
   a=ensure(r);if(!a)return;
   const seq=++r.seq;
   try{
    platform.prepare(a);const result=platform.play(a);
    // Abort/permission are transient and not corrupt media. Never replay.
    if(result&&typeof result.catch==='function')result.catch(e=>{
     if(r.ctx!==a||r.seq!==seq||e?.name==='AbortError'||e?.name==='NotAllowedError')return;
     invalidate(r,a);
    });
   }catch{invalidate(r,a);}
  }
  function stop(){
   for(const r of records.values()){
    r.seq++;const a=r.ctx;if(!a)continue;
    try{platform.stop(a)}catch{invalidate(r,a);}
   }
  }
  function resetFailures(){for(const r of records.values())if(!r.ctx){r.failures=0;r.retryAt=0}}
  // The screen's existing hide handler stops cues and saves the actual
  // state. This gate only prevents new cue starts before that callback.
  function hide(){if(visible){visible=false;for(const r of records.values())r.seq++;}}
  function show(){if(!visible){visible=true;resetFailures();}}
  function offline(){wasOffline=true}
  function online(){if(wasOffline){wasOffline=false;resetFailures()}}
  return Object.freeze({add,sound,stop,hide,show,offline,online});
 }
 function nativeAudio(wx,api){
  const bank=audioBank({},{
   make(src){const a=wx.createInnerAudioContext();try{a.src=src;return a}catch(e){safe(()=>a.destroy?.());throw e}},
   listen(a,f){a.onError?.(f);return ()=>a.offError?.(f)},
   broken:()=>false,prepare:a=>a.stop(),play:a=>a.play(),stop:a=>a.stop(),
   retire(a){safe(()=>a.stop());safe(()=>a.destroy?.())}
  },api);
  for(const n of CUES)bank.add(n,'sound/'+n+'.wav');
  return bank;
 }
 function webAudio(cues,make,api){
  const bank=audioBank(cues,{
   make,listen(a,f){a.addEventListener('error',f);return ()=>a.removeEventListener('error',f)},
   broken:a=>!!a.error,prepare:a=>{a.currentTime=0},play:a=>a.play(),
   stop(a){a.pause();a.currentTime=0;},
   retire(a){safe(()=>a.pause());safe(()=>a.removeAttribute('src'));safe(()=>a.load())}
  },api);
  return Object.freeze({...bank,add:(n,src)=>bank.add(n,src,true)});
 }
 return Object.freeze({nativeImages,webImages,nativeAudio,webAudio,LIMIT,PACKAGE_IDLE_MS,IMAGE_IDLE_MS});
})();
if(typeof module==='object'&&module.exports)module.exports=KitchenAssetLifecycle6;
