/* Rendering-only scout orientation from the current graph edge or the
 * exact timed polyline supplied by the rule engine. No game mutations. */
const KitchenScoutTrace = (() => {
  "use strict";
  const EPS = 1e-7;
  const sign = x => x < -EPS ? -1 : x > EPS ? 1 : 0;
  const finitePoint = p => p && Number.isFinite(p.x) && Number.isFinite(p.y);
  const initial = (actor, nodes) => {
    const a = nodes?.[actor?.at], b = nodes?.[actor?.goal];
    return finitePoint(a) && finitePoint(b) ? sign(b.x - a.x) || 1 : 1;
  };
  function edgeHeading(actor, nodes, retained = null) {
    const a = nodes?.[actor?.at], b = nodes?.[actor?.next];
    const moving = actor?.at !== actor?.next && finitePoint(a) &&
      finitePoint(b) && Math.hypot(b.x - a.x, b.y - a.y) > EPS;
    const horizontal = moving ? sign(b.x - a.x) : 0;
    return {face: horizontal || retained || initial(actor, nodes),
      moving: !!moving, basis: horizontal ? "edge-horizontal" : moving ? "edge-vertical" : "held"};
  }
  function intervals(trace) {
    if (!Array.isArray(trace) || trace.length < 2) return null;
    const out = [];
    let prior = null;
    for (const p of trace) {
      if (!finitePoint(p) || !Number.isFinite(p.t) || p.t < 0 || p.t > 1 ||
          prior && p.t < prior.t) return null;
      if (prior && p.t > prior.t + EPS) {
        const dx = p.x-prior.x, dy = p.y-prior.y;
        out.push({a:prior,b:p,dx,dy,horizontal:sign(dx),moving:Math.hypot(dx,dy)>EPS});
      }
      prior = p;
    }
    return out.length ? out : null;
  }
  function traceHeading(trace, f, seed = 1, observed = null) {
    const parts = intervals(trace);
    if (!parts || !Number.isFinite(f)) return null;
    const u = Math.max(0,Math.min(1,f));
    let face = seed === -1 ? -1 : 1;
    let active = null;
    // The active interval is half-open at turns, so exactly at a corner
    // use the actual departing direction. No lookahead across corners.
    for (const q of parts) {
      if (u < q.a.t) break;
      if (u < q.b.t || u === 1 && q.b.t === 1) {active=q;break;}
      if (q.horizontal) face=q.horizontal;
    }
    if (!active) {
      const end = u < parts[0].a.t ? parts[0].a : parts[parts.length-1].b;
      if (finitePoint(observed) && Math.hypot(end.x-observed.x,end.y-observed.y)>EPS) return null;
      return {face,moving:false,basis:"trace-held",sample:{x:end.x,y:end.y}};
    }
    const ratio=Math.max(0,Math.min(1,(u-active.a.t)/(active.b.t-active.a.t)));
    const sample={x:active.a.x+active.dx*ratio,y:active.a.y+active.dy*ratio};
    // The host keeps the rule's actual sampled foot. An invalid/stale trace
    // does not get to override a different position, nor invent a direction.
    if(finitePoint(observed)&&Math.hypot(sample.x-observed.x,sample.y-observed.y)>EPS) return null;
    return {face:active.horizontal || face,moving:active.moving,
      basis:active.horizontal?"trace-horizontal":active.moving?"trace-vertical":"trace-held",sample};
  }
  function create(){
    const memory = new WeakMap();
    function slot(session, actor, nodes) {
      let m=memory.get(session);
      if (!m) {m={face:initial(actor,nodes),trace:null,seed:null};memory.set(session,m);}
      return m;
    }
    function lobby(session, actor, nodes){
      const m=slot(session,actor,nodes),h=edgeHeading(actor,nodes,m.face);
      m.face=h.face;m.trace=null;m.seed=null;return h;
    }
    function travel(session, actor, f, nodes, observed){
      const m=slot(session,actor,nodes),trace=actor?.trace;
      if(trace!==m.trace){
        // A new rule beat commits the previous actual path. Carry its last
        // real horizontal heading even if no frame rendered near the end.
        const finished=traceHeading(m.trace,1,m.seed ?? m.face);
        if(finished)m.face=finished.face;
        m.trace=trace;m.seed=m.face;
      }
      const h=traceHeading(trace,f,m.seed ?? m.face,observed);
      if(h){m.face=h.face;return h;}
      // When no valid sampled trace exists, hold the visual facing unless
      // the actual edge supplies an explicit horizontal direction.
      const e=edgeHeading(actor,nodes,m.face);m.face=e.face;
      return {...e,moving:false,basis:"missing-trace-held"};
    }
    return Object.freeze({lobby,travel});
  }
  return Object.freeze({edgeHeading,traceHeading,create});
})();
if (typeof module === "object" && module.exports) module.exports = KitchenScoutTrace;
