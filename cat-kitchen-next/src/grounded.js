/* Original display-space helpers. The simulation owns all positions. */
(function (root, factory) {
  const api = factory();
  if (typeof module === "object" && module.exports) module.exports = api;
  else root.KitchenGrounded = api;
})(globalThis, function () {
  "use strict";
  const finite = (n, label) => {
    if (!Number.isFinite(n)) throw new TypeError(label + " must be finite");
    return n;
  };
  const unit = (n, label) => {
    finite(n, label);
    if (n < 0 || n > 1) throw new RangeError(label + " outside unit interval");
    return n;
  };
  function placement(foot, size, anchor, facing = 1) {
    const x = finite(foot.x, "foot x"), y = finite(foot.y, "foot y");
    const w = finite(size.width, "width"), h = finite(size.height, "height");
    if (w <= 0 || h <= 0) throw new RangeError("Sprite size must be positive");
    if (facing !== 1 && facing !== -1) throw new RangeError("Facing must be +1 or -1");
    const ax = unit(anchor.x, "anchor x"), ay = unit(anchor.y, "anchor y");
    return Object.freeze({
      x, y, facing,
      rect: Object.freeze({ x: -w * ax, y: -h * ay, width: w, height: h }),
      anchor: Object.freeze({ x: ax, y: ay })
    });
  }
  function projectLocal(placement, point) {
    return {
      x: placement.x + placement.facing * finite(point.x, "local x"),
      y: placement.y + finite(point.y, "local y")
    };
  }
  function paintGrounded(context, frame, draw) {
    context.save();
    try {
      context.translate(frame.x, frame.y);
      if (frame.facing === -1) context.scale(-1, 1);
      draw(frame.rect);
    } finally {
      context.restore();
    }
    return frame;
  }
  // Only horizontal motion changes facing. Vertical edges and idle frames
  // retain the actor's own last direction, independent of other actors.
  function facingMemory(deadZone = 0.02) {
    if (!Number.isFinite(deadZone) || deadZone < 0) throw new RangeError("Invalid dead zone");
    const directions = new WeakMap();
    return (actor, from, to, fallback = 1) => {
      if (fallback !== -1 && fallback !== 1) throw new RangeError("Invalid fallback facing");
      const dx = finite(to.x, "edge end x") - finite(from.x, "edge start x");
      if (Math.abs(dx) > deadZone) directions.set(actor, dx > 0 ? 1 : -1);
      return directions.get(actor) ?? fallback;
    };
  }
  // A presenter is configured by the host. Atlas selection and actual
  // movement remain host responsibilities; this never advances a route.
  function lobbyPresenter(options) {
    const rememberFacing = facingMemory();
    return function present(actor, side, outfit, age, projection) {
      const foot = options.projectFoot(actor, projection);
      const edge = options.edge(actor);
      const facing = rememberFacing(actor, edge.from, edge.to, options.initialFacing(actor));
      if (!options.usesPortrait(outfit)) {
        options.paintMotion(foot, side, outfit, age, facing, edge.moving);
        return;
      }
      const anchor = options.portraitAnchor(outfit);
      const frame = placement(foot, { width: side, height: side }, anchor, facing);
      return paintGrounded(options.context, frame, rect => options.paintPortrait(rect, outfit));
    };
  }
  return Object.freeze({ placement, projectLocal, paintGrounded, facingMemory, lobbyPresenter });
});
