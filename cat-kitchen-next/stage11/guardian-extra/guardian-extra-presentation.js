/* Manual supplementary effects only, bounded active-time presentation.
 * Preserve existing main guardian art, raw rule receipts, and normal flow caps. */
const KitchenGuardianExtraView=(()=>{
 'use strict';
 const LIFE=420;
 function create(){
  let serial=0,pickles=new Map();
  function clear(){serial=0;pickles.clear();}
  function commit(receipts,now,receiveRepair){
   if(!Number.isFinite(now)||!Array.isArray(receipts)||!receipts.length)return;
   const cast=++serial,stage='guardian-extra:'+cast;
   const repairs=receipts.filter(d=>d.gain>0&&['door','chef'].includes(d.target)&&
    !(d.targetRoom===d.sourceRoom&&d.target===(d.castKind==='mend'?'door':'chef')));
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
  return {clear,commit,pickle,choices};
 }
 return Object.freeze({LIFE,create});
})();
