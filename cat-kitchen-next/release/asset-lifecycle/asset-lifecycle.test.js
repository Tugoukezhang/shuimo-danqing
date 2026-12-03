/* Focused browser-like audio policy unit; no media or actual SDK. */
const A=require('./asset-lifecycle'),assert=require('node:assert/strict');
function clock(){let t=0,id=0,timers=new Map();return {api:{now:()=>t,later:(f,d)=>{const n=++id;timers.set(n,{f,at:t+d});return n},cancel:n=>timers.delete(n)},
 advance(ms){const end=t+ms;while(true){const n=[...timers].sort((a,b)=>a[1].at-b[1].at)[0];if(!n||n[1].at>end)break;timers.delete(n[0]);t=n[1].at;n[1].f()}t=end}}}
function audioMock(plan){
 const c=clock(),cues={},made=[],plays=[],bank=A.webAudio(cues,src=>{
  const handlers=new Map(),idx=made.length,a={src,paused:true,currentTime:0,error:null,addEventListener(k,f){handlers.set(k,f)},removeEventListener(k){handlers.delete(k)},
   play(){plays.push(idx);this.paused=false;return plan(idx,plays.length,a)},pause(){this.paused=true},removeAttribute(){},load(){},emitError(){this.error={code:4};handlers.get('error')?.()}};
  made.push(a);return a;
 },c.api);
 bank.add('buy','existing-source');return {c,cues,made,plays,bank};
}
const drain=async()=>{await Promise.resolve();await Promise.resolve()};
(async()=>{
 // Actual autoplay/abort rejection is not a broken resource. No re-creation,
 // no timer or replay; a subsequent deliberate request may try again.
 let m=audioMock((i,n)=>n===1?Promise.reject({name:'NotAllowedError'}):Promise.resolve());
 m.bank.sound('buy');await drain();assert.equal(m.made.length,1);assert.equal(m.plays.length,1);
 m.bank.sound('buy');await drain();assert.equal(m.made.length,1);assert.deepEqual(m.plays,[0,0]);
 m.bank.stop();assert.equal(m.cues.buy.paused,true);assert.equal(m.cues.buy.currentTime,0);
 // A stale Promise rejection after a newer legitimate play cannot retire
 // the active context. Stop also invalidates an outstanding play token.
 let rejectOld; m=audioMock((i,n)=>n===1?new Promise((_,r)=>rejectOld=r):Promise.resolve());
 m.bank.sound('buy');m.bank.sound('buy');rejectOld({name:'NotSupportedError'});await drain();assert.equal(m.cues.buy,m.made[0]);assert.equal(m.made.length,1);
 // Three corrupt contexts maximum in a visibility epoch. Repeated show
 // while already visible does not reset, and hide/show does not autoplay.
 m=audioMock(()=>Promise.reject({name:'NotSupportedError'}));
 for(let i=0;i<3;i++){m.bank.sound('buy');await drain();m.c.advance(2000)}
 assert.equal(m.made.length,3);assert.equal(m.plays.length,3);
 m.bank.show();m.bank.show();m.bank.sound('buy');await drain();assert.equal(m.made.length,3);
 m.bank.hide();m.bank.sound('buy');m.bank.show();assert.equal(m.made.length,3);assert.equal(m.plays.length,3);
 m.bank.sound('buy');await drain();assert.equal(m.made.length,4);assert.equal(m.plays.length,4);
 // Offline→online can reset only the failed resource once; duplicate online
 // without offline and background transition should not cause auto play.
 const n=m.plays.length;m.bank.offline();m.bank.online();m.bank.online();assert.equal(m.plays.length,n);
 console.log('PASS transient permission, stale promise, stop, persistent budget, foreground/offline no automatic replay');
})().catch(e=>{console.error(e);process.exitCode=1});
