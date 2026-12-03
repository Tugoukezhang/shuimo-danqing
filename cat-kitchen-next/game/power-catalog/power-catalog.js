/* View-only power and catalog context helpers. Rules owns all prices,
 * construction, production, effects, eligibility and energy arithmetic.
 */
function createPowerCatalog(R){
  const relevant=new Set(['ice','power','bridge','crank','charcoal']);
  function energyForecast(room,slot,type,nextLevel=1){
    if(!room||!R.devices[type]||!Number.isInteger(slot)||slot<0||slot>=room.slots.length)return null;
    const prior=room.slots[slot];
    if(prior?(prior.type!==type||nextLevel!==prior.level+1||nextLevel>R.maxLevel(type)):nextLevel!==1)return null;
    const fresh={...room,slots:room.slots.map((v,j)=>j===slot?{...prior,type,level:nextLevel}:v)};
    const before=R.energy(room),after=R.energy(fresh);
    const change=before.made!==after.made||before.need!==after.need||before.ice!==after.ice;
    return {before,after,relevant:relevant.has(type)||change,
      flow:'供/需 '+before.made+'/'+before.need+'→'+after.made+'/'+after.need,
      ice:'有效冰喷 '+before.ice+'→'+after.ice+'级'};
  }
  function afterNote(note,room,type){
    if(!room||!relevant.has(type))return note;
    const e=R.energy(room);
    return note+' · 供'+e.made+'/需'+e.need+' · 有效冰喷'+e.ice+'级';
  }
  function visibleForecast(room,slot,type,nextLevel=1){
    const q=energyForecast(room,slot,type,nextLevel);
    return q?.relevant?q:null;
  }
  const bookContext=({selectedGroup,devicePage,catPage,bookCats})=>({selectedGroup,devicePage,catPage,bookCats});
  return Object.freeze({energyForecast,visibleForecast,afterNote,bookContext});
}
if(typeof module==='object'&&module.exports)module.exports=createPowerCatalog;
