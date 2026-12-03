/* Presentation-only initial lobby provenance and transient audio lifecycle.
 * Existing save format, rule economy, cue names, audio assets are unchanged. */
const KitchenSettingsAudio=(()=>{
 'use strict';
 function keepConfirmedFoyer(raw,s){
  // The trail restore helper initializes a lobby for every seat-state,
  // including a title-only preference save. Only a real saved foyer (or
  // confirmed chapter) proves preparation had reached the lobby.
  if(raw?.status==='seat'&&s?.status==='seat'&&!raw.foyer&&!raw.chapterRun)delete s.foyer;
 }
 function ensureConfirmedFoyer(s,R,runner){
  if(s.status!=='seat')return null;
  if(R.trailActive(s))return R.trailLobbyInit(s);
  return s.foyer||(s.foyer={time:0,player:runner(0),mates:[runner(0),runner(0),runner(0)],owners:[0,0,0,0]});
 }
 function scope(page){
  if(['workshop','district','live'].includes(page))return 'def';
  if(page==='night')return 'night';
  return null;
 }
 function snapshot(page,record,scenePaused,nightPaused){
  const kind=scope(page);
  return {kind,muted:!!record?.muted,paused:kind==='def'?!!scenePaused:kind==='night'?!!nightPaused:false};
 }
 function shouldStop(before,after){
  return !before.muted&&after.muted||!before.paused&&after.paused||!!before.kind&&before.kind!==after.kind;
 }
 function stop(env,cueTimes){
  cueTimes.clear(); // no canceled cue throttles a later new legal commit
  try{env.stopAudio?.()}catch{}
 }
 return Object.freeze({keepConfirmedFoyer,ensureConfirmedFoyer,snapshot,shouldStop,stop});
})();
if(typeof module==='object'&&module.exports)module.exports=KitchenSettingsAudio;
