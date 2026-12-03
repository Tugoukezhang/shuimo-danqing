// Independent policy only: the host retains scheduling, room eligibility,
// prices, spending and the inventory write. No game-specific facility names.
const KitchenAidPriorityV1 = (() => {
  'use strict';
  function choose({ slots, basicType, wallet, quote }) {
    if (!Array.isArray(slots) || typeof basicType !== 'string' ||
        !basicType || typeof quote !== 'function') {
      throw new TypeError('facility slots, basic type and host quote required');
    }
    const slot = slots.indexOf(null);
    if (slot < 0 || slots.some(item => item?.type === basicType)) {
      return { action: 'delegate' };
    }

    // The first empty position is exactly the host's ordinary candidate.
    // No reordering, replacement, borrowing, upgrade or state mutation.
    const price = quote(slot, basicType);
    if (!Number.isSafeInteger(price) || price < 1 ||
        !Number.isFinite(wallet) || wallet < 0) {
      return { action: 'defer', reason: 'invalid-quote' };
    }
    if (wallet < price) {
      return { action: 'defer', reason: 'funds', slot, type: basicType,
        price, shortfall: price - wallet };
    }
    return { action: 'build', slot, type: basicType, price };
  }
  return Object.freeze({ choose });
})();

if (typeof module === 'object' && module.exports) {
  module.exports = KitchenAidPriorityV1;
}
