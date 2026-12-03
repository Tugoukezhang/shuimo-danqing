'use strict';const fs=require('node:fs'),vm=require('node:vm'),assert=require('node:assert/strict');
const src=fs.readFileSync(0,'utf8'),a=src.indexOf('const KitchenProtectionState='),b=src.indexOf('})();',a)+5;
const srcJson=JSON.parse(fs.readFileSync(__dirname+'/protection-fit.json','utf8'));
assert.equal(src.split(srcJson.addition).length,2);
const c=vm.createContext({});vm.runInContext(src.slice(a,b)+';globalThis.M=KitchenProtectionState',c);
const M=c.M,shield={kind:'shield',text:'护盾5秒'},buffer={kind:'buffer',text:'缓冲10'},valve={kind:'valve',text:'阀就绪'},jammed={kind:'jammed',text:'缓冲0停蓄'};
function tryIt(tokens,fallback,occupied,bounds=[0,0,170,160]){
 const [x,y,w,h]=bounds,clip=[0,0,360,360],a={x,y},b={x:x+w,y:y+h},seen=[];
 let calls=0;const KitchenProtectionState={place(...args){calls++;return M.place(...args)},paint(g,v,panel){seen.push(v)}},g={font:'',measureText(t){return {width:t.length*12}}},panel=()=>{};
 const p=new Function('tokens','fallback','occupied','clip','a','b','g','panel','KitchenProtectionState',srcJson.addition);
 p(tokens,fallback,occupied,clip,a,b,g,panel,KitchenProtectionState);return {calls,seen,occupied};
}
let o=tryIt([shield,buffer,valve],[shield],[[0,0,36,16]]);
assert.equal(o.calls,1);assert.equal(o.seen.length,1);assert.deepEqual(Array.from(o.seen[0].rows).flatMap(r=>Array.from(r).map(v=>v.kind)),['buffer','valve']);assert.equal(o.occupied.length,2);
o=tryIt([shield,buffer,valve],[shield,buffer],[]);assert.equal(o.calls,1);assert.deepEqual(Array.from(o.seen[0].rows[0]).map(x=>x.kind),['valve']);
o=tryIt([shield,buffer,valve],[shield,buffer,valve],[]);assert.equal(o.calls,0);
o=tryIt([shield,buffer,valve],[buffer],[]);assert.equal(o.calls,0);
o=tryIt([shield,jammed],[shield],[]);assert.equal(o.calls,0);
o=tryIt([shield,buffer,valve],[shield],[[0,0,170,160]]);assert.equal(o.calls,1);assert.equal(o.seen.length,0);
console.log('12 exact gated remainder/geometry unit assertions pass; no pixels');
