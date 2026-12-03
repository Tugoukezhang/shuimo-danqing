/* Independent pure text tests: preserve exact counts, priorities and bounds. */
const fs=require('fs'),vm=require('vm'),assert=require('assert/strict'),path=require('path');
const L=vm.runInNewContext(fs.readFileSync(path.join(__dirname,'combat-labels.js'),'utf8')+'\nKitchenCombatLabels');
const asJSON=v=>JSON.parse(JSON.stringify(v));
const state=[{hp:11,maxHp:70,trailRank:4},{hp:19,maxHp:70,trailRank:6},{hp:70,maxHp:70,trailRank:4}],copy=JSON.stringify(state);
const stats=L.stats(state);assert.deepEqual(asJSON(stats),{count:3,ranks:[4,6,4],hp:100,maxHp:210});assert.equal(L.rankText(stats.count,stats.ranks),'×3 Lv4–6');assert.equal(L.rankText(3,[4,4,4]),'×3 Lv4');assert.equal(L.rankText(2,[]),'×2');assert.equal(JSON.stringify(state),copy);
const labels=[{id:'door:1',role:'doorHp',priority:-1,rect:[4,72,46,16]},{id:'captain',role:'rank',priority:0,rect:[0,72,52,17]},{id:'missing:1',role:'missing',priority:2,rect:[4,72,42,16]},{id:'device:0',role:'device',priority:4,rect:[100,72,17,13]}],obstacles=[{id:'hero',rect:[0,70,50,73],weight:20},{id:'device:0',rect:[92,56,57,57],weight:7},{id:'other-device',rect:[100,50,17,12],weight:7}],bounds=[4,62,352,550];
const frozen=JSON.stringify([labels,obstacles,bounds]),placed=L.layout(labels,obstacles,bounds);assert.equal(placed.length,labels.length);assert.equal(placed[0].label.id,'door:1');assert.equal(JSON.stringify(placed),JSON.stringify(L.layout(labels,obstacles,bounds)));assert.equal(JSON.stringify([labels,obstacles,bounds]),frozen);
for(const item of placed){assert.equal(L.intersect(item.rect,bounds),item.rect[2]*item.rect[3]);assert.equal(item.rect[2],item.label.rect[2]);assert.equal(item.rect[3],item.label.rect[3]);}
for(let i=0;i<placed.length;i++)for(let j=i+1;j<placed.length;j++)assert.equal(L.intersect(placed[i].rect,placed[j].rect),0);
assert.ok(L.intersect(placed[0].rect,obstacles[0].rect)===0); // critical door/cat/chef remains visible
const own=placed.find(v=>v.label.role==='device');assert.deepEqual(asJSON(own.rect),asJSON(labels[3].rect));
console.log('PASS: exact total HP/count, rank range, deterministic priority, bounds, no input mutation, no pair overlap, own-device exemption');
