/* Exact production presenter module extracted from assembled screen stdin.
 * Synthetic states are explicit unit coverage, not actual jam evidence. */
'use strict';const fs=require('node:fs'),vm=require('node:vm'),assert=require('node:assert/strict');
const src=fs.readFileSync(0,'utf8'),i=src.indexOf('const KitchenProtectionState='),j=src.indexOf('})();',i)+5;assert(i>=0&&j>i);
const c=vm.createContext({});vm.runInContext(src.slice(i,j)+';globalThis.M=KitchenProtectionState',c);
const m=c.M,L=(r,k)=>r[k]||0,s={t:66,status:'live'},r={hp:65,shield:0,barrier:0,valveReady:false,aegis:1,valve:1,wardJammedUntil:70};
function eq(st,room,active,want){assert.equal(JSON.stringify(m.read(st,room,active,L)),JSON.stringify(want));}
const jam0={kind:'jammed',text:'缓冲0停蓄'},jam2={kind:'jammed',text:'缓冲2停蓄'},buf={kind:'buffer',text:'缓冲2'},shield={kind:'shield',text:'护盾5秒'},valve={kind:'valve',text:'阀就绪'};
eq(s,r,true,[jam0]);eq(s,{...r,barrier:2},true,[jam2]);eq({...s,t:69},r,true,[jam0]);eq({...s,t:70},r,true,[]);
eq({...s,t:70},{...r,barrier:2},true,[buf]);eq(s,{...r,aegis:0},true,[]);eq(s,{...r,wardJammedUntil:undefined},true,[]);
eq(s,{...r,hp:0},true,[]);eq(s,r,false,[]);eq({...s,status:'lost'},r,true,[]);eq({...s,status:'won'},r,true,[]);
eq(s,{...r,shield:5},true,[shield,jam0]);eq(s,{...r,valveReady:true},true,[jam0,valve]);eq(s,{...r,valveReady:true,valve:0},true,[jam0]);
eq(s,{...r,barrier:2,aegis:0},true,[buf]);eq(s,{...r,barrier:0,wardJammedUntil:0},true,[]);
const t=m.read(s,r,true,L),v=m.place(t,[0,0,160,150],[0,0,360,360],[[0,0,20,150]],q=>q.length*12);
assert(v&&v.rows[0][0].kind==='jammed'&&v.rows[0][0].text==='缓冲0停蓄');
console.log('17 exact presenter state/geometry unit assertions passed; no pixels');
