'use strict';

// Reversible text-only, in-memory composition. This file is not an R50
// source copy: it contains only short verified integration anchors and the
// new caller. It refuses a different or already-patched host.
const { createHash } = require('node:crypto');
const HOST_HASH = '6d8fdd2cbc9d9b25bb2496e10ae575e3ed9600f7a313de6b975abe6cf8b0926b';
const scopeStart = 'function teammateTurn(s,r,i){';
const scopeEnd = 'function settle(s,status){';
const anchor = '  if(j>=4&&s.challenge){';
const insertion =
  '  const aidIntent=KitchenAidPriorityV1.choose({slots:r.slots,basicType:"spray",wallet:r.food,quote:(slot,type)=>constructionCost(r,slot,type,1)});\n' +
  '  if(aidIntent.action==="defer")return;\n' +
  '  if(aidIntent.action==="build")type=aidIntent.type;\n' +
  '  else if(j>=4&&s.challenge){';
const hash = text => createHash('sha256').update(text).digest('hex');
const prefix = moduleText => '/* independent aid priority: begin */\n' +
  moduleText + '\n/* independent aid priority: end */\n';

function applyR50(source, moduleText) {
  if (typeof source !== 'string' || hash(source) !== HOST_HASH) {
    throw new Error('R50 host hash mismatch; refuse composition');
  }
  if (typeof moduleText !== 'string' ||
      !moduleText.includes('const KitchenAidPriorityV1 =')) {
    throw new Error('independent policy module missing');
  }
  const start = source.indexOf(scopeStart), end = source.indexOf(scopeEnd, start);
  if (start < 0 || end < 0) throw new Error('teammate scope absent');
  const scope = source.slice(start, end);
  if (scope.split(anchor).length !== 2) throw new Error('ambiguous aid anchor');
  // The insertion must stay after emergency/rebuild and the original beat
  // gate, inside the branch where the host has already located an empty slot.
  const index = scope.indexOf(anchor);
  if (scope.indexOf('if(!r.door') < 0 ||
      scope.indexOf('if(s.t%10)return;') < 0 ||
      scope.indexOf('let j=r.slots.indexOf(null);') < 0 ||
      !['if(!r.door', 'if(s.t%10)return;', 'let j=r.slots.indexOf(null);'].every(
        marker => scope.indexOf(marker) < index)) {
    throw new Error('unexpected scheduling or emergency ordering');
  }
  return prefix(moduleText) + source.slice(0, start) +
    scope.replace(anchor, insertion) + source.slice(end);
}

function revertR50(composed, moduleText) {
  const head = prefix(moduleText);
  if (!composed.startsWith(head)) throw new Error('independent prefix mismatch');
  const body = composed.slice(head.length);
  if (body.split(insertion).length !== 2) throw new Error('aid patch absent/ambiguous');
  const restored = body.replace(insertion, anchor);
  if (hash(restored) !== HOST_HASH) throw new Error('restored host hash mismatch');
  return restored;
}

module.exports = { applyR50, revertR50, HOST_HASH };
