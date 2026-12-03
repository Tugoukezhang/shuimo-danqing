// Bounded active-time presentation of copied, post-commit repair receipts.
// Multiple actual mechanisms to the same target in one stage/beat aggregate
// into one target cue; source is shown only when uniquely attributable.
const KitchenRepairFeedback=(()=>{
 'use strict';
 const DURATION=340,finite=p=>p&&Number.isFinite(p.x)&&Number.isFinite(p.y),point=p=>({x:p.x,y:p.y});
 function create(){
  let events=[];
  function clear(){events=[];}
  function receive(detail,now,targetPoint,sourcePoints,delay=0){
   if(!detail||!(detail.gain>0)||!['door','chef'].includes(detail.target)||!finite(targetPoint)||!Number.isFinite(now)||!Number.isFinite(delay)||delay<0)return false;
   events=events.filter(e=>now-e.at<DURATION);
   let e=events.find(v=>v.t===detail.t&&v.stage===detail.stage&&v.targetRoom===detail.targetRoom&&v.target===detail.target);
   if(!e){e={t:detail.t,stage:detail.stage,targetRoom:detail.targetRoom,target:detail.target,targetPoint:point(targetPoint),at:now+delay,receipts:[],sources:[]};events.push(e);}
   else e.at=Math.max(e.at,now+delay); // all grouped true causes complete
   e.receipts.push(detail);
   for(const src of sourcePoints||[]){if(!finite(src.point)||!Number.isInteger(src.room)||!Number.isInteger(src.slot))continue;if(!e.sources.some(v=>v.room===src.room&&v.slot===src.slot))e.sources.push({room:src.room,slot:src.slot,point:point(src.point)});}
   if(events.length>32)events=events.slice(-32);return true;
  }
  function visible(now,onlyRoom=-1){const out=[];for(const e of events){const age=(now-e.at)/DURATION;if(age<0||age>=1||onlyRoom>=0&&e.targetRoom!==onlyRoom)continue;const source=e.sources.length===1?e.sources[0]:null;out.push({...e,source,sourceRoom:source?.room??null,age});}return out;}
  return {clear,receive,visible};
 }
 return Object.freeze({create,DURATION});
})();
if(typeof module==='object'&&module.exports)module.exports=KitchenRepairFeedback;
