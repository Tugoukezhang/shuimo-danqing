// Stage4 lobby/menu lifecycle: a confirmed foyer is an in-progress session.
// Presentation routing only; no campaign, economy, actor, or path rule changes.
const KitchenRoomLifecycle=(()=>{
 const pending=s=>s?.status==='seat'&&!!(s.foyer||s.chapterRun);
 const sameChapter=(s,id)=>pending(s)&&s.chapterRun?.id===id;
 const journalLocked=s=>s?.status==='live'||pending(s);
 // A small movement can be below the drag threshold while crossing from the
 // map into its overlay rail. It is not a new deliberate press of that rail.
 const samePan=(start,end)=>!!(start&&end&&start.kind===end.kind&&start.key===end.key);
 return Object.freeze({pending,sameChapter,journalLocked,samePan});
})();
