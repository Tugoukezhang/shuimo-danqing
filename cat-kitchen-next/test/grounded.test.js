"use strict";
const { test } = require("node:test");
const assert = require("node:assert/strict");
const geometry = require("../src/grounded.js");

test("sprite support is invariant under scale and horizontal reflection", () => {
  const foot = Object.freeze({ x: 173.25, y: 251.5 });
  for (const facing of [-1, 1]) {
    for (const side of [27, 41.5, 75]) {
      const frame = geometry.placement(foot, { width: side, height: side }, { x: .5, y: .96 }, facing);
      const anchorInRect = {
        x: frame.rect.x + side * frame.anchor.x,
        y: frame.rect.y + side * frame.anchor.y
      };
      assert.deepEqual(geometry.projectLocal(frame, anchorInRect), foot);
      assert.equal(frame.rect.width, side);
    }
  }
});

test("vertical and idle edges preserve the individual direction", () => {
  const face = geometry.facingMemory();
  const first = {}, second = {};
  assert.equal(face(first, { x: 2 }, { x: 1 }), -1);
  assert.equal(face(first, { x: 2 }, { x: 2 }), -1);
  assert.equal(face(second, { x: 2 }, { x: 2 }), 1);
  assert.equal(face(first, { x: 1 }, { x: 2 }), 1);
  assert.equal(face(first, { x: 2 }, { x: 2.001 }), 1);
});

test("canvas transform is restored even after a paint error", () => {
  const actions = [];
  const context = {
    save: () => actions.push("save"),
    translate: (...values) => actions.push(values),
    scale: (...values) => actions.push(values),
    restore: () => actions.push("restore")
  };
  const frame = geometry.placement({ x: 15, y: 11 }, { width: 12, height: 12 }, { x: .5, y: 1 }, -1);
  assert.throws(() => geometry.paintGrounded(context, frame, () => { throw new Error("paint failed"); }), /paint failed/);
  assert.deepEqual(actions, ["save", [15, 11], [-1, 1], "restore"]);
  assert.throws(() => geometry.placement({ x: NaN, y: 11 }, { width: 1, height: 1 }, { x: .5, y: 1 }));
});

test("host still owns the route and the atlas choice", () => {
  const painted = [];
  const context = {
    save() {}, translate() {}, scale() {}, restore() {}
  };
  const keep = Object.freeze({ x: 111, y: 222 });
  const actor = Object.freeze({ route: 3 });
  const presenter = geometry.lobbyPresenter({
    context,
    projectFoot: () => keep,
    edge: () => ({ from: { x: 2 }, to: { x: 1 }, moving: true }),
    initialFacing: () => 1,
    usesPortrait: outfit => outfit !== 0,
    portraitAnchor: () => ({ x: .5, y: .95 }),
    paintPortrait: (rect, outfit) => painted.push({ rect, outfit }),
    paintMotion: (...args) => painted.push(args)
  });
  presenter(actor, 50, 4, 0, value => value);
  presenter(actor, 50, 0, 0, value => value);
  assert.deepEqual(painted[0], { rect: { x: -25, y: -47.5, width: 50, height: 50 }, outfit: 4 });
  assert.deepEqual(painted[1], [keep, 50, 0, 0, -1, true]);
  assert.equal(actor.route, 3);
});
