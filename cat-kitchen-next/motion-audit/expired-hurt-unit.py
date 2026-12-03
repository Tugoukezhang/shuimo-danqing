"""Synthetic guard/storage boundary checks; not a browser/phone test."""
import subprocess
SOURCE="// Presentation-only witnesses of an already finished uniquely attributed hurt.\n// No gameplay state field is modified; unknown/unexpired events never qualify.\nconst KitchenHurtExpiryProof=(()=>{\n 'use strict';\n const keys=['kind','room','hp','hitAt','walk','inside','entryStep','revived','delay'];\n function eligible(s,c){return s?.status==='live'&&c&&c.hp>0&&!c.walk&&!c.delay&&c.hitAt===s.t;}\n function match(s,c,p){return eligible(s,c)&&p?.t===s.t&&keys.every(k=>p[k]===c[k]);}\n function create(){\n  let owner=null,tick=-1,marks=new Map();\n  function bind(s){if(s!==owner||s.t!==tick){owner=s;tick=s.t;marks.clear();}}\n  function restore(s,proof){bind(s);if(!Array.isArray(s.cats)||!Array.isArray(proof)||proof.length>64)return;for(const p of proof){const c=Number.isInteger(p?.index)?s.cats[p.index]:null;if(match(s,c,p))marks.set(c,p);}}\n  function capture(s,age,manual){\n   bind(s);\n   for(const c of s.cats){\n    if(!eligible(s,c)||manual(c)?.sameBeat)continue;\n    const a=age(c);if(!Number.isFinite(a)||a<440)continue;\n    const p={t:s.t};for(const k of keys)p[k]=c[k];marks.set(c,p);\n   }\n  }\n  function has(s,c){bind(s);return match(s,c,marks.get(c));}\n  function exportProof(s){bind(s);const out=[];for(const [c,p] of marks){const index=s.cats.indexOf(c);if(index>=0&&match(s,c,p))out.push({...p,index});}return out;}\n  return {restore,capture,has,exportProof};\n }\n return Object.freeze({create});\n})();\n// A separate, optional local presentation checkpoint tied to the exact existing\n// gameplay snapshot. No change to the gameplay save key/schema or its guard.\n// The exact string prevents stale proof from attaching to an imported snapshot.\nconst KitchenHurtExpiryStorage=(()=>{\n 'use strict';\n function create(guard,read,write,remove){\n  let cached=null;\n  function erase(){if(cached!==null){try{remove();cached=null;}catch{}}}\n  function loadExpired(saved){\n   try{\n    const raw=read();if(typeof raw!=='string'||!raw)return [];\n    cached=raw;const m=JSON.parse(raw);\n    if(saved!=null&&m.v===1&&m.snapshot===JSON.stringify(saved)&&Array.isArray(m.proof)&&m.proof.length<=64)return m.proof;\n    erase();\n   }catch{erase();}\n   return [];\n  }\n  function save(s,proof){\n   let encoded=null;\n   if(Array.isArray(proof)&&proof.length>0&&proof.length<=64){\n    try{const snapshot=JSON.stringify(s);if(snapshot.length<=65536)encoded=JSON.stringify({v:1,snapshot,proof});}catch{}\n   }\n   if(cached!==encoded)erase();\n   const ok=guard.save(s);\n   if(ok&&encoded!==null&&cached!==encoded){try{write(encoded);cached=encoded;}catch{}}\n   return ok;\n  }\n  return {save,loadExpired};\n }\n return Object.freeze({create});\n})();\n"
TEST=r"""
const assert=require('node:assert/strict');
const p=KitchenHurtExpiryProof.create(),c={kind:'橘猫',room:0,hp:20,hitAt:33,walk:0,inside:false},s={status:'live',t:33,cats:[c]};
p.capture(s,()=>439,()=>null);assert(!p.has(s,c));
p.capture(s,()=>null,()=>null);assert(!p.has(s,c));
p.capture(s,()=>500,()=>({sameBeat:true}));assert(!p.has(s,c));
p.capture(s,()=>440,()=>null);assert(p.has(s,c));const marks=p.exportProof(s);assert.equal(marks.length,1);
const clone=JSON.parse(JSON.stringify(s)),recovered=KitchenHurtExpiryProof.create();recovered.restore(clone,JSON.parse(JSON.stringify(marks)));assert(recovered.has(clone,clone.cats[0]));
clone.cats[0].hp--;assert(!recovered.has(clone,clone.cats[0]));
s.t++;assert(!p.has(s,c));assert.equal(p.exportProof(s).length,0);
let raw=null,side=null,writes=0,removes=0,failed=false;
const guard={save(v){if(failed)return false;raw=JSON.stringify(v);return true;}};
function store(){return KitchenHurtExpiryStorage.create(guard,()=>side,v=>{side=v;writes++},()=>{side=null;removes++});}
let st=store();assert(st.save({t:1},[]));assert.equal(side,null);assert.equal(writes,0);
const saved={t:33,cats:[{hp:20}]};assert(st.save(saved,marks));assert.equal(JSON.parse(side).snapshot,raw);assert.equal(raw,JSON.stringify(saved));assert.equal(writes,1);
assert(st.save(saved,marks));assert.equal(writes,1);
st=store();assert.deepEqual(st.loadExpired(JSON.parse(raw)),JSON.parse(JSON.stringify(marks)));
assert(st.save({t:34},[]));assert.equal(side,null);assert.equal(raw,'{"t":34}');
st=store();st.save(saved,marks);st=store();assert.deepEqual(st.loadExpired({t:33,cats:[{hp:19}]}),[]);assert.equal(side,null);
st=store();st.save(saved,marks);st=store();assert.deepEqual(st.loadExpired(null),[]);assert.equal(side,null);
recovered.restore({status:'seat',t:0},marks);
side='bad json';st=store();assert.deepEqual(st.loadExpired(saved),[]);assert.equal(side,null);
failed=true;st=store();assert.equal(st.save(saved,marks),false);assert.equal(side,null);failed=false;
let noSide=KitchenHurtExpiryStorage.create(guard,()=>null,()=>{throw Error('local unavailable')},()=>{throw Error('local unavailable')});
assert(noSide.save(saved,marks));assert.equal(raw,JSON.stringify(saved));
console.log('expiry direct age/manual/tick/actor binding and exact snapshot, no-proof, invalid, failed main and failed sidecar tests passed');
"""
print(subprocess.check_output(['node','-'],input=SOURCE+'\n'+TEST,text=True))
