/* Presentation policy only. The rule state owns the actual route and position. */
(function (root, factory) {
  const api = factory();
  if (typeof module === "object" && module.exports) module.exports = api;
  else root.KitchenDoorDepth = api;
})(globalThis, function () {
  "use strict";
  function foreground(leaf, traveller) {
    if (!leaf || !traveller || !(leaf.door > 0) || !leaf.gate || !traveller.root) return false;
    const g=leaf.gate, p=traveller.root;
    if (![g.x,g.y,p.x,p.y,leaf.interiorX,leaf.gateNode,leaf.pantryNode].every(Number.isFinite)) return false;
    // Only the actual private threshold edge, in either travel direction.
    const {at,next}=traveller, a=leaf.gateNode, b=leaf.pantryNode;
    if (!((at===a && next===b)||(at===b && next===a))) return false;
    // The root, not the desired destination or the transparent sprite bounds.
    const sign=Math.sign(leaf.interiorX-g.x);
    const inside=(p.x-g.x)*sign;
    return inside > .6 && inside <= 15 && Math.abs(p.y-g.y) <= 10;
  }
  return Object.freeze({foreground});
});
