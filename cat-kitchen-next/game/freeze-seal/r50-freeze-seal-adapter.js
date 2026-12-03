'use strict';
// Exact independent text edits; no original game source bundled.
const {createHash}=require('node:crypto');
const HOST_HASH='a93153ecd1dfaeeec048f2a91d7c8b82a37f535b30387216c59dfeacb74f3ff5';
const hash=s=>createHash('sha256').update(s).digest('hex');
const edits=[
 ["case 'dynamo':return '满供电冰喷命中冻结时回收 '+2*n+' 食材';",
  "case 'dynamo':return KitchenFreezeSealV1.dynamoText(n);"],
 ["case 'safe':if(n>=5)return '防盗 '+2*n+'，第5级起锁住汤锅';return '每次最多保护 '+2*n+' 食材';",
  "case 'safe':return KitchenFreezeSealV1.safeText(n);"],
 ["return {schema:1,guardian:",
  "return {schema:1,freezeRuleVersion:KitchenFreezeSealV1.VERSION,guardian:"],
 ["const s=Object.assign(base,raw);s.encounterSet=",
  "const s=Object.assign(base,raw);if(!Object.prototype.hasOwnProperty.call(raw,'freezeRuleVersion'))delete s.freezeRuleVersion;s.encounterSet="],
 ["const p=trailProfile(s);if(p?.focused){\n  if(type==='spray')",
  "const p=trailProfile(s);if(p?.focused){\n  if(type==='dynamo')return KitchenFreezeSealV1.dynamoText(n,true,s.freezeRuleVersion===KitchenFreezeSealV1.VERSION);\n  if(type==='spray')"],
 ["const allocated=trailVolley(s);",
  "const allocated=trailVolley(s);\n // Snapshot supply when the actual physical volley is allocated; later door or ember changes cannot retroactively power it.\n const freezeFullAtDispatchV1=s.freezeRuleVersion===KitchenFreezeSealV1.VERSION&&allocated?s.rooms.map(r=>KitchenFreezeSealV1.fullSupply(energy(r))):null;"],
 ["if(c.hp>0&&ice===levels(r,'ice'))r.food+=2*levels(r,'dynamo');",
  "if(KitchenFreezeSealV1.qualifies({hp:c.hp,iceOnTarget:ice,totalIce:levels(r,'ice'),fullAtDispatch:freezeFullAtDispatchV1===null?null:freezeFullAtDispatchV1[c.room]}))r.food+=2*levels(r,'dynamo');"]
];
function edit(text,ops) {
  for(const [a,b] of ops){if(text.split(a).length!==2)throw Error('missing or ambiguous freeze/seal anchor: '+a.slice(0,50));text=text.replace(a,b);}
  return text;
}
function applyFreezeSeal(old,source){
 if(hash(old)!==HOST_HASH)throw Error('freeze/seal host hash mismatch');
 if(typeof source!=='string'||!source.includes('const KitchenFreezeSealV1 ='))throw Error('missing policy');
 return source+'\n'+edit(old,edits);
}
function revertFreezeSeal(composed,source){
 if(!composed.startsWith(source+'\n'))throw Error('prefix mismatch');
 const restored=edit(composed.slice(source.length+1),edits.slice().reverse().map(([a,b])=>[b,a]));
 if(hash(restored)!==HOST_HASH)throw Error('restore hash mismatch');return restored;
}
module.exports={HOST_HASH,applyFreezeSeal,revertFreezeSeal};
