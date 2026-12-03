/* Connect real committed events to a bounded terminal presentation.
 * These helpers do not advance, settle, save or mutate the simulation.
 */
const KitchenTerminalImpactLink = (() => {
  function worldImpact(page,status,hasCurrentReceipt,tailActive) {
    const world = page==="workshop" || page==="district";
    // At the exact settlement tick the host already has a new receipt;
    // keep that world beat authoritative before the ending page is opened.
    return (world && (status==="live" || hasCurrentReceipt)) ||
      (page==="ending" && tailActive && hasCurrentReceipt);
  }
  function actualFlights(flights,shots,tick) {
    const hitActors=new Set(shots.filter(x=>x.detail?.t===tick &&
      (x.detail.committedProjectileDamage>0 || x.detail.freezeApplied===true)).map(x=>x.actor));
    return flights.filter(f=>hitActors.has(f.actor)&&!f.miss);
  }
  function presentedHealth(group,health,clock,contactMs) {
    if(group?.hit && group.target==="chef" && clock<contactMs &&
       group.lastHit?.after?.hp===health && group.firstHit?.before?.hp>0)
      return group.firstHit.before.hp;
    return health;
  }
  function capturedPoint(points,actor,fallback) {
    const p=points.get(actor);
    return p && Number.isFinite(p.x) && Number.isFinite(p.y) ? p : fallback(actor);
  }
  return Object.freeze({worldImpact,actualFlights,presentedHealth,capturedPoint});
})();
if(typeof module==="object"&&module.exports)module.exports=KitchenTerminalImpactLink;
