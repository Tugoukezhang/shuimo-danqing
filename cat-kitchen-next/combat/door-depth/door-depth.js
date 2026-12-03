/* Presentation policy only. The rule state owns the actual route and position. */
(function (root, factory) {
  const api = factory();
  if (typeof module === "object" && module.exports) module.exports = api;
  else root.KitchenDoorDepth = api;
})(globalThis, function () {
  "use strict";
  const EPS=1e-6;
  const point=p=>p && Number.isFinite(p.x) && Number.isFinite(p.y);
  function insideThreshold(leaf,p) {
    if (!leaf || !(leaf.door > 0) || !point(leaf.gate) || !point(p) || !Number.isFinite(leaf.interiorX)) return false;
    const g=leaf.gate, sign=Math.sign(leaf.interiorX-g.x), inside=(p.x-g.x)*sign;
    return inside > .6 && inside <= 15 && Math.abs(p.y-g.y) <= 10;
  }
  function foreground(leaf, traveller) {
    if (!traveller || !insideThreshold(leaf,traveller.root) || !Number.isFinite(leaf.gateNode) || !Number.isFinite(leaf.pantryNode)) return false;
    // Only the actual private threshold edge in either travel direction.
    const {at,next}=traveller, a=leaf.gateNode, b=leaf.pantryNode;
    return (at===a && next===b)||(at===b && next===a);
  }
  function onEdge(p,a,b) {
    if (!point(p)||!point(a)||!point(b))return false;
    const dx=b.x-a.x,dy=b.y-a.y,len=dx*dx+dy*dy;
    if (!(len>EPS))return false;
    const u=((p.x-a.x)*dx+(p.y-a.y)*dy)/len;
    return u>=-EPS&&u<=1+EPS&&Math.hypot(p.x-a.x-u*dx,p.y-a.y-u*dy)<=EPS;
  }
  function traceForeground(leaf, traveller) {
    if (!traveller || !insideThreshold(leaf,traveller.root)||!point(leaf.pantry))return false;
    const {trace,root,fraction}=traveller;
    if (!Array.isArray(trace)||trace.length<2||!Number.isFinite(fraction))return false;
    for (let i=0;i<trace.length;i++){
      const p=trace[i];
      if(!point(p)||!Number.isFinite(p.t)||p.t<0||p.t>1||i&&p.t<trace[i-1].t)return false;
    }
    const f=Math.max(0,Math.min(1,fraction));
    if(f<trace[0].t)return false;
    let a=null,b=null;
    // Match the rule's sampled timed segment, not the logical tick's
    // committed end-node edge. Exact corner frames use the preceding piece.
    for(let i=1;i<trace.length;i++)if(trace[i].t>=f&&trace[i].t>trace[i-1].t){a=trace[i-1];b=trace[i];break;}
    if(!a||!b||Math.hypot(b.x-a.x,b.y-a.y)<=EPS)return false;
    const u=(f-a.t)/(b.t-a.t),sample={x:a.x+(b.x-a.x)*u,y:a.y+(b.y-a.y)*u};
    if(Math.hypot(sample.x-root.x,sample.y-root.y)>EPS)return false;
    // Both sampled endpoints must be on this very same real private edge.
    return onEdge(a,leaf.gate,leaf.pantry)&&onEdge(b,leaf.gate,leaf.pantry);
  }
  function nearOutsideScout(leaf,scout) {
    if (!leaf||!point(leaf.gate)||!point(scout)||!Number.isFinite(leaf.interiorX))return false;
    const g=leaf.gate,side=Math.sign(leaf.interiorX-g.x);
    // Only the public scout physically near this threshold needs the
    // inside traveller/leaf/outside scout ordering. Far actors retain depth.
    return side!==0&&(scout.x-g.x)*side<=.6&&Math.hypot(scout.x-g.x,scout.y-g.y)<=24;
  }
  return Object.freeze({foreground,traceForeground,nearOutsideScout});

});
