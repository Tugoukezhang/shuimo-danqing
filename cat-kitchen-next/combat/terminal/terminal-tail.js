/* New independent presentation-only terminal beat. No rule ticks, state writes,
 * audio, resources, or persisted preferences. Real settlement already happened.
 * Keep only current committed contact/projectile references until the modal.
 * Bounded by the pre-existing 750ms result dispatch guard. */
const KitchenTerminalTail=(()=>{
 function create(){
  let beat=null;
  function begin(now,view,room,cats,marks,actors,flights,pointOf,contactRecords){
   beat=null;
   if(view!=='workshop'&&view!=='district')return;
   const local=i=>view==='district'||i===room;
   // Final composition may supply the current real post-commit ledger.
   // An explicitly supplied empty ledger is authoritative, never fallback.
   const exact=Array.isArray(contactRecords);
   const contacts=exact?contactRecords.filter(r=>r?.actor&&local(r.room)&&
    (r.damage>0&&r.actualTarget===r.nominalTarget||r.shieldEffect===true))
    :marks.filter(m=>local(m.room)&&['chef','door','shield'].includes(m.target)&&
      [...actors].some(a=>a.room===m.room&&a.kind===m.kind));
   // A terminal beat must be the current beat, not an old flight/effect.
   const shots=flights.filter(f=>local(f.room)&&!f.miss&&f.at>=now&&f.at-now<=700);
   if(!contacts.length&&!shots.length)return;
   const receipts=new Map();
   for(const a of exact?contacts.map(r=>r.actor):actors){
    const contact=contacts.find(m=>exact?m.actor===a:m.room===a.room&&m.kind===a.kind);
    if(a&&!cats.includes(a)&&a.hp>0&&!a.delay&&contact){
     const pt=pointOf(a);
     if(Number.isFinite(pt?.x)&&Number.isFinite(pt?.y))receipts.set(a,{actor:a,point:{x:pt.x,y:pt.y},kind:'contact',target:exact?contact.nominalTarget:contact.target});
    }
   }
   for(const f of shots){
    const a=f.actor,arrival=f.at-now+f.duration;
    if(!a||a.hp>0||cats.includes(a)||!Number.isFinite(f.target?.x)||!Number.isFinite(f.target?.y))continue;
    const old=receipts.get(a);
    if(!old||old.kind!=='shot'||arrival>old.arrival)receipts.set(a,{actor:a,point:{x:f.target.x,y:f.target.y},kind:'shot',arrival});
   }
   // For the exact ledger, the integrated contact pose starts at 240ms;
   // show up to 488ms of its 560ms pulse before the original 750ms input gate.
   const duration=Math.min(exact?728:680,Math.max(contacts.length?(exact?728:520):0,...shots.map(f=>f.at-now+f.duration+210)));
   if(duration>0)beat={start:now,duration,receipts:[...receipts.values()]};
  }
  function sample(now){
   if(!beat)return null;
   const elapsed=Math.min(beat.duration,Math.max(0,now-beat.start));
   const active=elapsed<beat.duration;
   if(!active)beat.receipts=[];
   return {active,elapsed,duration:beat.duration,receipts:beat.receipts};
  }
  return {begin,sample,clear(){beat=null;}};
 }
 return {create};
})();
if(typeof module!=='undefined')module.exports=KitchenTerminalTail;
