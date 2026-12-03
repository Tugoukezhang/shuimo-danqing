'use strict';
// Read the composed native source from stdin, execute with fake platform
// methods; no WeChat SDK, real storage or media access.
const fs=require('node:fs'),vm=require('node:vm'),path=require('node:path'),A=require('node:assert/strict'),source=fs.readFileSync(0,'utf8'),R=require(path.resolve(process.argv[2]||'R50-restored-clean/wechat/rules.js')),cp=x=>x&&typeof x==='object'?JSON.parse(JSON.stringify(x)):x;
function start(initial,{readError=false,writeError=false}={}){
 let value=cp(initial),env,loaded,reads=0,writes=0,fail=writeError;
 const wx={createCanvas:()=>({}),getSystemInfoSync:()=>({windowWidth:320,windowHeight:568,pixelRatio:2}),
 createImage:()=>({}),onHide:()=>{},onTouchStart:()=>{},
 getStorageSync:key=>{A.equal(key,'room-v1');reads++;if(readError)throw Error('controlled wx read error');return cp(value)},
 setStorageSync:(key,x)=>{A.equal(key,'room-v1');if(fail)throw Error('controlled wx write error');writes++;value=cp(x)}};
 const screen=(canvas,e,r)=>{A.equal(r,R);env=e;loaded=env.load();return {pointerCancel(){},hide(){},tap(){}}};
 const requireMock=n=>n==='./rules'?R:n==='./screen'?screen:(()=>{throw Error(n)})();
 vm.runInNewContext(source,{wx,require:requireMock,module:{exports:{}},requestAnimationFrame(){},setTimeout(){return 1},clearTimeout(){}});
 return {env,loaded,reads,raw:()=>cp(value),writes:()=>writes,allow:()=>fail=false};
}
const fresh=R.create(),bad={...fresh,record:null},a=start(bad);A.equal(a.loaded,null);A(!a.env.save(fresh));A.deepEqual(a.raw(),bad);A.equal(a.env.saveStatus().code,'protected');
const b=start(fresh,{writeError:true});A.deepEqual(b.loaded,fresh);let changed=cp(fresh);changed.record.muted=true;A(!b.env.save(changed));A.equal(b.env.saveStatus().code,'write-failed');A.deepEqual(b.raw(),fresh);b.allow();A(b.env.save(changed));A.equal(b.env.saveStatus().code,'ok');A.deepEqual(b.raw(),changed);
const c=start(fresh,{readError:true});A.equal(c.loaded,null);A(!c.env.save(changed));A.deepEqual(c.raw(),fresh);A.equal(c.env.saveStatus().code,'read-failed');
const d=start('');A.equal(d.loaded,null);A(d.env.save(fresh));A.deepEqual(d.raw(),fresh);
console.log(JSON.stringify({scope:'Actual adapted native game.js in VM with wx storage mock (not WeChat real device)',corruptRawProtected:a.writes()===0,writeFailureRetry:b.writes()===1,readFailureProtected:c.writes()===0,freshNativeEmptyStringSaved:d.writes()===1,platformStorageKey:'room-v1'}));
