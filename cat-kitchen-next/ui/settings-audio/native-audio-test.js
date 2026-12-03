// Native host boundary only, not a claim of a WeChat SDK or physical device.
// Exact adapted game.js is supplied as source via stdin from the Python adapter.
const fs=require('node:fs'),vm=require('node:vm'),assert=require('node:assert/strict');
const calls=[];let env=null,hide=null;
const contexts=[];
const wx={
 createCanvas:()=>({}),getSystemInfoSync:()=>({windowWidth:390,windowHeight:844,pixelRatio:2,safeArea:{left:0,right:390,top:44,bottom:810}}),
 getMenuButtonBoundingClientRect:()=>({bottom:60}),
 createImage:()=>({set src(v){this.onload?.()}}),
 onShow(){},onHide(fn){hide=fn},onTouchStart(){},
 createInnerAudioContext(){const id=contexts.length,a={src:'',stop(){calls.push(['stop',id])},play(){calls.push(['play',id])}};contexts.push(a);calls.push(['create',id]);return a;},
 getStorageSync(){return null},setStorageSync(){}
};
const requireMock=p=>p==='./rules'?{}:p==='./screen'?(c,e)=>{env=e;return {pointerCancel(){},hide(){env.stopAudio()},tap(){}}}:null;
vm.runInNewContext(fs.readFileSync(0,'utf8'),{wx,require:requireMock,requestAnimationFrame(){},setTimeout(){return 1},clearTimeout(){}});
assert.ok(env&&typeof env.sound==='function'&&typeof env.stopAudio==='function');
env.sound('buy');env.sound('hit');assert.equal(contexts.length,2);assert.equal(contexts[0].src,'sound/buy.wav');
assert.deepEqual(calls,[['create',0],['stop',0],['play',0],['create',1],['stop',1],['play',1]]);
env.stopAudio();assert.deepEqual(calls.slice(-2),[['stop',0],['stop',1]]);
assert.equal(contexts.length,2);
const n=calls.length;hide();assert.deepEqual(calls.slice(n),[['stop',0],['stop',1]]);
env.sound('buy');assert.deepEqual(calls.slice(-2),[['stop',0],['play',0]]);
assert.equal(contexts.length,2);
console.log(JSON.stringify({nativeHostMock:true,contexts:contexts.length,events:calls,status:'PASS'}));
