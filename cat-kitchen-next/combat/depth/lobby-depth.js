// Independent presentation utility. The queue contains real projected feet,
// not image origins, hitboxes, or predicted world coordinates.
const KitchenLobbyDepth = (() => {
  function ordered(entries) {
    const input = Array.from(entries);
    // A damaged/unknown host coordinate is not a reason to hide a runner.
    // Keep the prior insertion order in that unusual case.
    if (!input.every(item => Number.isFinite(item.footY))) return input;
    return input.map((item, ordinal) => ({ item, ordinal }))
      .sort((a, b) => {
        if (a.item.footY < b.item.footY) return -1;
        if (a.item.footY > b.item.footY) return 1;
        return a.ordinal - b.ordinal;
      })
      .map(value => value.item);
  }
  function paint(entries) {
    for (const item of ordered(entries)) item.paint();
  }
  return Object.freeze({ ordered, paint });
})();
if (typeof module !== 'undefined') module.exports = KitchenLobbyDepth;
