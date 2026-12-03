/* Exact native host VM boundary. Deterministic timer/callback fault injection.
 * No wx SDK, assets, network, game state writes or native compile. */
'use strict';
const fs=require('node:fs'),vm=require('node:vm'),assert=require('node:assert/strict');
const src=fs.readFileSync(0,'utf8'),candidate=process.argv[2]==='candidate';
function make(scenario){
 let clock=0,id=0,imageInstance=0,timers=new Map(),env=null,touch=null,show=null,hide=null,appTouches=0,appHides=0;
 const req=[],images=[],audio=[],faults=[],errors=[],attempts=new Map(),activePackages=new Set();
 const later=(fn,delay=0)=>{const n=++id;timers.set(n,{at:clock+delay,fn});return n};
 function advance(ms){
  const end=clock+ms;let loops=0;
  while(true){const sorted=[...timers].sort((a,b)=>a[1].at-b[1].at||a[0]-b[0]);const first=sorted[0];if(!first||first[1].at>end)break;
   assert(++loops<2000,'timer storm');timers.delete(first[0]);clock=first[1].at;try{first[1].fn()}catch(e){errors.push({at:clock,error:e.message})}
  }clock=end;
 }
 function ntry(key){const n=(attempts.get(key)||0)+1;attempts.set(key,n);return n}
 const wx={
  createCanvas:()=>({}),getSystemInfoSync:()=>({windowWidth:390,windowHeight:844,pixelRatio:2,safeArea:{left:0,right:390,top:44,bottom:810}}),
  getMenuButtonBoundingClientRect:()=>({bottom:60}),getStorageSync:()=>undefined,setStorageSync(){},
  onShow(fn){show=fn},onHide(fn){hide=fn},onTouchStart(fn){touch=fn},
  createImage(){
   if(scenario==='createThrow'&&ntry('createImage')===1){faults.push('createImage throw');throw Error('mock createImage throw')}
   let source='',im={width:0,height:0,_probeId:++imageInstance};
   Object.defineProperty(im,'src',{get:()=>source,set(v){source=v;const n=ntry('image:'+v);images.push({at:clock,path:v,n,instance:im._probeId});
    if(scenario==='srcThrow'&&v==='rooms29.jpg'&&n===1){faults.push('src throw');throw Error('mock image src throw')}
    if(scenario==='late'&&v==='rooms29.jpg'&&n===1){later(()=>{im.width=128;im.height=128;im.onload?.()},30000);return}
    if(scenario==='stall'&&v==='rooms29.jpg'&&n===1){faults.push('image hung');return}
    if(scenario==='retry'&&v==='kitchen-skin/gateArt.png'&&n===1){later(()=>im.onerror?.({errMsg:'mock decode error'}),10);return}
    if(scenario==='duplicates'&&v==='kitchen-skin/gateArt.png'&&n===1){
     later(()=>im.onerror?.({errMsg:'mock error then stale load'}),5);
     later(()=>{im.width=128;im.height=128;im.onload?.()},20);return
    }
    later(()=>{im.width=128;im.height=128;im.onload?.()},scenario==='duplicates'?40:10);
   }});return im;
  },
  loadSubpackage(o){
   const n=ntry('pkg:'+o.name);req.push({at:clock,name:o.name,n,callbacks:Object.keys(o).filter(k=>typeof o[k]==='function')});
   if(scenario==='pkgThrow'&&o.name==='figureArt'&&n===1){faults.push('package throw');throw Error('mock package throw')}
   let progress=null;const task={onProgressUpdate(fn){progress=fn}};
   if(scenario==='late'&&o.name==='mapArt'&&n===1){later(()=>{activePackages.add(o.name);o.success?.({errMsg:'loadSubpackage:ok'});o.complete?.({errMsg:'loadSubpackage:ok'})},30000);return task}
   if(scenario==='stall'&&o.name==='mapArt'&&n===1){faults.push('package hung');return task}
   if((scenario==='persistent'&&o.name==='kitchenSkin')||((scenario==='retry'||scenario==='hide')&&o.name==='kitchenSkin'&&n===1)){later(()=>{o.fail?.({errMsg:'loadSubpackage:fail'});o.complete?.({errMsg:'loadSubpackage:fail'})},5);return task}
   if(scenario==='completeOnly'&&o.name==='kitchenSkin'&&n===1){later(()=>o.complete?.({errMsg:'loadSubpackage:fail incomplete'}),10);return task}
   if(scenario==='progress'&&o.name==='motionArt'&&n===1){
    for(const [t,v] of [[6000,20],[12000,40],[18000,60],[24000,80]])later(()=>progress?.({progress:v,totalBytesWritten:v*100,totalBytesExpectedToWrite:10000}),t);
    later(()=>{activePackages.add(o.name);o.success?.({errMsg:'loadSubpackage:ok'});o.complete?.({errMsg:'loadSubpackage:ok'})},25000);return task;
   }
   later(()=>{activePackages.add(o.name);o.success?.({errMsg:'loadSubpackage:ok'});o.complete?.({errMsg:'loadSubpackage:ok'});
    if(scenario==='duplicates'&&o.name==='kitchenSkin'&&n===1)o.fail?.({errMsg:'stale callback'});
   },15);return task;
  },
  createInnerAudioContext(){
   const n=ntry('audioCreate');audio.push({at:clock,op:'create',n});
   if(scenario==='audioCreateThrow'&&n===1)throw Error('mock audio create throw');
   const ctx={n,src:'',error:null,onError(fn){this.error=fn},offError(){this.error=null},stop(){audio.push({at:clock,op:'stop',n});if(scenario==='audioStopThrow'&&n===1)throw Error('mock stop throw')},play(){audio.push({at:clock,op:'play',n});if(scenario==='audioPlayThrow'&&n===1)throw Error('mock play throw');if(scenario==='audioAsync'&&n===1)later(()=>ctx.error?.({errCode:10001}),5)},destroy(){audio.push({at:clock,op:'destroy',n})}};
   return ctx;
  }
 };
 if(scenario==='missingAPI')delete wx.loadSubpackage;
 // Verify no native decode starts before subpackage success. Core has no package.
 const rootToName={'motion-art':'motionArt','map-art':'mapArt','kitchen-skin':'kitchenSkin','figure-art':'figureArt','visitor-art':'visitorArt','facility-art':'facilityArt','wardrobe-art':'wardrobeArt','encounter-art':'encounterArt'};
 const originalCI=wx.createImage;wx.createImage=function(){const im=originalCI();const desc=Object.getOwnPropertyDescriptor(im,'src');if(!desc)return im;
  const proxy=new Proxy(im,{set(target,k,v){if(k==='src'&&typeof v==='string'&&v.includes('/')){
   const pkg=rootToName[v.split('/')[0]];if(pkg&&!activePackages.has(pkg))errors.push({at:clock,error:'decode before package success '+v})
  }return Reflect.set(target,k,v)}});return proxy};
 const requireMock=p=>p==='./rules'?{}:p==='./screen'?(c,e)=>{env=e;return {tap(){appTouches++},pointerCancel(){},hide(){appHides++;e.stopAudio?.()}}}:null;
 let startupError=null;try{vm.runInNewContext(src,{wx,require:requireMock,requestAnimationFrame(){},setTimeout:later,clearTimeout:n=>timers.delete(n),Date:{now:()=>clock},console})}catch(e){startupError=e.message}
 function invoke(fn,label){try{fn?.()}catch(e){errors.push({at:clock,where:label,error:e.message})}}
 const result=()=>({scenario,startupError,screenReady:!!env,appTouches,appHides,clock,req,images,audio,faults,errors,loaded:env?Object.keys(env.images).sort():[],loadedIds:env?Object.fromEntries(Object.entries(env.images).map(([k,v])=>[k,v._probeId])):{},pendingTimers:timers.size});
 return {advance,show:()=>invoke(show,'show'),hide:()=>invoke(hide,'hide'),touch:()=>invoke(()=>touch({touches:[{clientX:100,clientY:150}]}),'touch'),sound:n=>invoke(()=>env.sound(n),'sound'),stop:()=>invoke(()=>env.stopAudio(),'stop'),result};
}
const results=[];
for(const scenario of ['normal','retry','stall','createThrow','srcThrow','pkgThrow','duplicates','completeOnly','hide','progress','audioCreateThrow','audioStopThrow','audioPlayThrow','audioAsync','persistent','late','missingAPI']){
 const q=make(scenario);
 if(scenario==='normal'){q.show();q.show();q.advance(60);q.touch();q.show();q.show();q.advance(100)}
 else if(scenario==='retry'){q.advance(100);q.show();q.show();q.advance(2000);q.touch();q.advance(100)}
 else if(scenario==='stall'){q.advance(30);q.touch();q.show();q.advance(1000);q.hide();q.advance(30000);q.show();q.show();q.advance(40000)}
 else if(scenario==='hide'){q.advance(30);q.hide();q.advance(2500);const hidden=JSON.parse(JSON.stringify(q.result()));q.show();q.show();q.advance(2000);const r=q.result();r.hiddenCheckpoint=hidden;results.push(r);continue}
 else if(scenario==='persistent'){q.advance(100);q.show();q.show();q.advance(5000);q.show();q.show();q.advance(2000);const active=JSON.parse(JSON.stringify(q.result()));q.hide();q.advance(2000);q.show();q.show();q.advance(5000);const r=q.result();r.activeCheckpoint=active;results.push(r);continue}
 else if(scenario==='late'){q.advance(50);q.touch();q.advance(40000)}
 else if(scenario==='missingAPI'){q.advance(50);q.touch();q.show();q.advance(40000)}
 else if(scenario==='progress'){q.advance(60);q.touch();q.advance(30000)}
 else if(['createThrow','srcThrow'].includes(scenario)){q.advance(2000);q.show();q.advance(18000)}
 else if(['pkgThrow','duplicates','completeOnly'].includes(scenario)){q.advance(50);q.touch();q.show();q.advance(18000)}
 else {q.advance(60);q.sound('buy');q.advance(5);q.stop();q.advance(1200);q.sound('buy');q.advance(30)}
 results.push(q.result());
}
if(candidate){
 const by=Object.fromEntries(results.map(x=>[x.scenario,x]));
 assert.equal(by.normal.loaded.length,36);
 const expectedPackages=['motionArt','mapArt','kitchenSkin','figureArt','visitorArt','facilityArt','wardrobeArt','encounterArt'].sort();
 assert.deepEqual([...new Set(by.normal.req.map(x=>x.name))].sort(),expectedPackages);
 const expectedPaths=['rooms29.jpg','scenes.jpg','icons.jpg','skin.jpg','guardian.png','cats.png',
  ...['catMotion41','chefMotion41'].map(k=>'motion-art/'+k+'.png'),
  ...['greenhouse.jpg','clocktower.jpg','endings.jpg','r43Rooms.jpg','r43Environment.jpg'].map(k=>'map-art/'+k),
  ...['gateArt','vfx34','hudIcons','greenTab','creamTab','hudStrip','paperPanel','redBadge','disabledTab','devices23'].map(k=>'kitchen-skin/'+k+'.png'),
  'figure-art/actors.png',...['flight','pantry','founders'].map(k=>'visitor-art/'+k+'.png'),
  ...['facilityArt','machines','finalMachines','devices25'].map(k=>'facility-art/'+k+'.png'),
  ...['garments','finalGarments'].map(k=>'wardrobe-art/'+k+'.png'),
  ...['visitors','kitchen-visitors','stove-visitors'].map(k=>'encounter-art/'+k+'.png')].sort();
 assert.deepEqual(by.normal.images.map(x=>x.path).sort(),expectedPaths);
 assert(by.normal.req.every(x=>['success','fail','complete'].every(k=>x.callbacks.includes(k))));
 assert(by.normal.req.every(x=>x.n===1));assert(by.normal.images.every(x=>x.n===1));assert.equal(by.normal.appTouches,1);
 assert.equal(by.retry.loaded.length,36);assert.equal(by.stall.loaded.length,36);assert(by.stall.req.filter(x=>x.name==='mapArt').length===2);
 assert.equal(by.stall.images.filter(x=>x.path==='rooms29.jpg').length,2);
 assert(by.createThrow.screenReady&&!by.createThrow.startupError);assert(by.srcThrow.screenReady&&!by.srcThrow.startupError);
 assert(by.createThrow.loaded.includes('rooms29'));assert(by.srcThrow.loaded.includes('rooms29'));
 assert.equal(by.pkgThrow.appTouches,1);assert.equal(by.pkgThrow.loaded.length,36);
 assert.equal(by.duplicates.loaded.length,36);assert.equal(by.completeOnly.loaded.length,36);
 assert.equal(by.hide.hiddenCheckpoint.req.filter(x=>x.name==='kitchenSkin').length,1);
 assert(by.hide.loaded.includes('gateArt'));assert.equal(by.progress.loaded.length,36);
 assert.equal(by.progress.req.filter(x=>x.name==='motionArt').length,1);
 assert.equal(by.persistent.activeCheckpoint.req.filter(x=>x.name==='kitchenSkin').length,3);
 assert.equal(by.persistent.req.filter(x=>x.name==='kitchenSkin').length,6);
 assert.equal(by.late.loaded.length,36);assert.equal(by.late.req.filter(x=>x.name==='mapArt').length,2);
 const lateRoom=by.late.images.filter(x=>x.path==='rooms29.jpg');assert.equal(lateRoom.length,2);assert.equal(by.late.loadedIds.rooms29,lateRoom[1].instance);
 const duplicateGate=by.duplicates.images.filter(x=>x.path==='kitchen-skin/gateArt.png');assert.equal(duplicateGate.length,2);assert.equal(by.duplicates.loadedIds.gateArt,duplicateGate[1].instance);
 assert.equal(by.missingAPI.loaded.length,6);assert.equal(by.missingAPI.req.length,0);assert.equal(by.missingAPI.pendingTimers,0);
 for(const k of ['audioCreateThrow','audioStopThrow','audioPlayThrow','audioAsync']){
  assert.equal(by[k].errors.length,0);const plays=by[k].audio.filter(x=>x.op==='play');
  assert(plays.some(x=>x.n===2),'next actual cue must recover '+k);
 }
 assert(results.every(x=>x.errors.length===0),results.filter(x=>x.errors.length));
}
console.log(JSON.stringify({nativeMock:true,candidate,results},null,2));
