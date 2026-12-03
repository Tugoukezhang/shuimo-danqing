/* Manual supplementary effects only, bounded active-time presentation.
 * Preserve existing main guardian art, raw rule receipts, and normal flow caps. */
const KitchenGuardianExtraView=(()=>{
 'use strict';
 const LIFE=420;
 function create(){
  let serial=0,pickles=new Map(),repairUntil=-Infinity,tracking=false,blocked=[],leaves=new Map();
  function clear(){serial=0;pickles.clear();repairUntil=-Infinity;tracking=false;blocked=[];leaves.clear();}
  function beginFrame(now){tracking=now<repairUntil;if(tracking){blocked=[];leaves.clear();}}
  function recordLeaf(room,x,y,w,h){if(tracking&&w>0&&h>0)leaves.set(room,[x,y,w,h]);}
  function recordObstacles(obstacles,placed){
   if(!tracking)return;
   blocked=[...obstacles,...placed.map(v=>({id:v.label.id,rect:v.rect}))];
  }
  const overlap=(a,b)=>a[0]<b[0]+b[2]&&a[0]+a[2]>b[0]&&a[1]<b[1]+b[3]&&a[1]+a[3]>b[1];
  function targetCue(room,target,rawSize,age,inside){
   if(!tracking)return null;
   const id=(target==='door'?'gate:':'chef:')+room;
   // Actual painted closed leaf, or actual chef-body obstacle, not a moved
   // world point. The intentionally affected target is the only exception.
   const body=target==='door'?leaves.get(room):blocked.find(v=>v.id===id)?.rect;
   if(!body)return null;
   const [x,y,w,h]=body,side=inside>0?1:-1;
   const px=x+w*(target==='door'?(side>0?.78:.22):.5);
   const py=y+h*(target==='door'?.55:.66);
   const size=Math.min(rawSize*.50,w*(target==='door'?.36:.42),h*.42);
   if(!(size>0)||age<0||age>=1)return null;
   const k=size*(.68+.43*Math.sqrt(age)),rect=[px-k/2,py-k/2-age*size*.055,k,k];
   if(blocked.some(v=>v.id!==id&&overlap(rect,v.rect)))return null;
   return {x:px,y:py,size,rect,body:body.slice(),targetId:id};
  }
  function sourceClear(room,slot,x,y,localRoom){
   if(!tracking)return false;
   const own=room===localRoom?'device:'+slot:'body:device:'+room+':'+slot;
   return !blocked.some(v=>v.id!==own&&overlap([x-5,y-3,10,6],v.rect));
  }
  function commit(receipts,now,receiveRepair){
   if(!Number.isFinite(now)||!Array.isArray(receipts)||!receipts.length)return;
   const cast=++serial,stage='guardian-extra:'+cast;
   const repairs=receipts.filter(d=>d.gain>0&&['door','chef'].includes(d.target)&&
    !(d.targetRoom===d.sourceRoom&&d.target===(d.castKind==='mend'?'door':'chef')));
   if(repairs.length)repairUntil=Math.max(repairUntil,now+340);
   for(const d of repairs){
    // Same actual target and cast aggregate in existing repairFeedback.
    // Ambiguous multi-source/multi-cause target gets no singular source cue.
    const group=repairs.filter(v=>v.targetRoom===d.targetRoom&&v.target===d.target);
    const sites=group.length===1&&d.sourceSlots.length===1?d.sourceSlots:[];
    receiveRepair(Object.freeze({...d,stage}),sites,now);
   }
   for(const d of receipts)if(d.target==='food'&&d.mechanism==='pickle'&&d.gain>0&&d.sourceRoom===d.targetRoom)
    pickles.set(d.targetRoom,{receipt:d,at:now});
  }
  function pickle(room,now){
   const e=pickles.get(room);if(!e)return null;
   const age=(now-e.at)/LIFE;
   if(age<0||age>=1){if(age>=1)pickles.delete(room);return null;}
   return {kind:'pickle',receipt:e.receipt,slot:e.receipt.sourceSlots.length===1?e.receipt.sourceSlots[0].slot:null,rank:3,age};
  }
  function choices(usual,room,focus,overview,now){
   const manual=pickle(room,now);if(!manual)return usual;
   // Preserve true power/relay priority; keep the original 1/2 cue budget.
   const limit=overview?1:room===focus?2:1;
   return [...usual.filter(v=>v.rank>=4),manual,...usual.filter(v=>v.rank<4)].slice(0,limit);
  }
  return {clear,commit,pickle,choices,beginFrame,recordLeaf,recordObstacles,targetCue,sourceClear};
 }
 return Object.freeze({LIFE,create});
})();
