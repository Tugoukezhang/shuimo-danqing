"""Exact finished direct-hurt proof on explicit save/hide; gameplay save untouched."""
import hashlib
BASE={'screen':'782341805dc7b8ff42041a619a7e0f93990492db4ec03a4a87d39ae6fdd06a92','host':'4fce83a029913d0f824338d9fc5f769b606e49121b5670a50560d56d1aea41b2','native':'ed54f25576af07ec35a46275db41c72c14101bba7efe4b987411aaa5c14e7fa9'}
FINAL={'screen':'be8c24c6a337ab57dd7e2c4f351d327c5acf174a9decead6ce7d20e993682ef3','host':'80659096dadfcbc0b545b4bb7267481e74ba34fbc2328007425b5bd050e9c4f6','native':'bad4099f1378f4443d7e0a8e7c21e38209e701c66918b9467d2128b10705e041'}
PROOF="// Presentation-only witnesses of an already finished uniquely attributed hurt.\n// No gameplay state field is modified; unknown/unexpired events never qualify.\nconst KitchenHurtExpiryProof=(()=>{\n 'use strict';\n const keys=['kind','room','hp','hitAt','walk','inside','entryStep','revived','delay'];\n function eligible(s,c){return s?.status==='live'&&c&&c.hp>0&&!c.walk&&!c.delay&&c.hitAt===s.t;}\n function match(s,c,p){return eligible(s,c)&&p?.t===s.t&&keys.every(k=>p[k]===c[k]);}\n function create(){\n  let owner=null,tick=-1,marks=new Map();\n  function bind(s){if(s!==owner||s.t!==tick){owner=s;tick=s.t;marks.clear();}}\n  function restore(s,proof){bind(s);if(!Array.isArray(s.cats)||!Array.isArray(proof)||proof.length>64)return;for(const p of proof){const c=Number.isInteger(p?.index)?s.cats[p.index]:null;if(match(s,c,p))marks.set(c,p);}}\n  function capture(s,age,manual){\n   bind(s);\n   for(const c of s.cats){\n    if(!eligible(s,c)||manual(c)?.sameBeat)continue;\n    const a=age(c);if(!Number.isFinite(a)||a<440)continue;\n    const p={t:s.t};for(const k of keys)p[k]=c[k];marks.set(c,p);\n   }\n  }\n  function has(s,c){bind(s);return match(s,c,marks.get(c));}\n  function exportProof(s){bind(s);const out=[];for(const [c,p] of marks){const index=s.cats.indexOf(c);if(index>=0&&match(s,c,p))out.push({...p,index});}return out;}\n  return {restore,capture,has,exportProof};\n }\n return Object.freeze({create});\n})();\n"
STORAGE="// A separate, optional local presentation checkpoint tied to the exact existing\n// gameplay snapshot. No change to the gameplay save key/schema or its guard.\n// The exact string prevents stale proof from attaching to an imported snapshot.\nconst KitchenHurtExpiryStorage=(()=>{\n 'use strict';\n function create(guard,read,write,remove){\n  let cached=null;\n  function erase(){if(cached!==null){try{remove();cached=null;}catch{}}}\n  function loadExpired(saved){\n   try{\n    const raw=read();if(typeof raw!=='string'||!raw)return [];\n    cached=raw;const m=JSON.parse(raw);\n    if(saved!=null&&m.v===1&&m.snapshot===JSON.stringify(saved)&&Array.isArray(m.proof)&&m.proof.length<=64)return m.proof;\n    erase();\n   }catch{erase();}\n   return [];\n  }\n  function save(s,proof){\n   let encoded=null;\n   if(Array.isArray(proof)&&proof.length>0&&proof.length<=64){\n    try{const snapshot=JSON.stringify(s);if(snapshot.length<=65536)encoded=JSON.stringify({v:1,snapshot,proof});}catch{}\n   }\n   if(cached!==encoded)erase();\n   const ok=guard.save(s);\n   if(ok&&encoded!==null&&cached!==encoded){try{write(encoded);cached=encoded;}catch{}}\n   return ok;\n  }\n  return {save,loadExpired};\n }\n return Object.freeze({create});\n})();\n"
EDITS={
  "screen": [
    [
      "if(s.workshop)s.rooms.forEach((r,i)=>r.worldRoom=i);",
      "if(s.workshop)s.rooms.forEach((r,i)=>r.worldRoom=i);\n const expiredHurtProof=KitchenHurtExpiryProof.create();expiredHurtProof.restore(s,env.loadExpired?.(saved));\n function captureExpiredHurt(){if(s.status==='live'&&['workshop','district','live'].includes(page))expiredHurtProof.capture(s,c=>{const r=terminalShotResults.find(v=>v.actor===c&&v.detail.t===s.t);return r&&r.detail.hpAfterRevive===c.hp?shotContact.hurtAge(c,s.t,defenseClock.now()):null;},c=>manualControl11.active(s,c,defenseClock.now()));}\n function savePresentationState(){const proof=expiredHurtProof.exportProof(s);return env.save(s,proof);}"
    ],
    [
      "const pose=manualHurt?.active?3:combatPose(c,c.walk?0:2,attack,ordinaryMarker,!!manualHurt?.sameBeat,directHurtAge);",
      "const staleHurt=directHurtAge===null&&!manualHurt?.sameBeat&&!manualHurt?.active&&c.hitAt===s.t&&expiredHurtProof.has(s,c);\n  const pose=manualHurt?.active?3:combatPose(c,c.walk?0:2,attack,ordinaryMarker,!!manualHurt?.sameBeat||staleHurt,directHurtAge);"
    ],
    [
      "hitAge:manualHurt?.active?manualHurt.age:c.hitAt===s.t&&!manualHurt?.sameBeat?Math.max(0,directHurtAge??(clock-280)):undefined,",
      "hitAge:manualHurt?.active?manualHurt.age:c.hitAt===s.t&&!manualHurt?.sameBeat&&!staleHurt?Math.max(0,directHurtAge??(clock-280)):undefined,"
    ],
    [
      "'保存并返回标题',()=>{scenePaused=false;go('title');},false);",
      "'保存并返回标题',()=>{captureExpiredHurt();scenePaused=false;go('title');},false);"
    ],
    [
      "env.save(s);}}\n function panInfo44",
      "savePresentationState();}}\n function panInfo44"
    ],
    [
      "hide(){gesture=null;stopAudio();terminalTail.clear();clearDefenseEffects();",
      "hide(){gesture=null;captureExpiredHurt();stopAudio();terminalTail.clear();clearDefenseEffects();"
    ],
    [
      "if(page==='live')go('room');last=null;env.save(s);}};",
      "if(page==='live')go('room');last=null;savePresentationState();}};"
    ]
  ],
  "host": [
    [
      "const game=kitchenScreen(board,{",
      "const expiredHurtStorage=KitchenHurtExpiryStorage.create(saveGuardV1,()=>localStorage.getItem(key+'-expired-hurt-v1'),v=>localStorage.setItem(key+'-expired-hurt-v1',v),()=>localStorage.removeItem(key+'-expired-hurt-v1'));\nconst game=kitchenScreen(board,{"
    ],
    [
      "save:saveGuardV1.save,load:saveGuardV1.load,",
      "save:expiredHurtStorage.save,load:saveGuardV1.load,loadExpired:expiredHurtStorage.loadExpired,"
    ]
  ],
  "native": [
    [
      "const app=screen(c,{",
      "const expiredHurtStorage=KitchenHurtExpiryStorage.create(saveGuardV1,()=>wx.getStorageSync('room-v1-expired-hurt-v1'),v=>wx.setStorageSync('room-v1-expired-hurt-v1',v),()=>wx.removeStorageSync('room-v1-expired-hurt-v1'));\nconst app=screen(c,{"
    ],
    [
      "save:saveGuardV1.save,load:saveGuardV1.load,",
      "save:expiredHurtStorage.save,load:saveGuardV1.load,loadExpired:expiredHurtStorage.loadExpired,"
    ]
  ]
}
def sha(s):return hashlib.sha256(s.encode('utf-8')).hexdigest()
def adapt_component(kind,old):
    if sha(old)!=BASE[kind]:raise ValueError('Exact 11gdrpmfrwh component required')
    for prior,nxt in EDITS[kind]:
        if old.count(prior)!=1:raise ValueError('Expiry proof anchor not unique: '+kind)
        old=old.replace(prior,nxt,1)
    result=(PROOF if kind=='screen' else STORAGE)+'\n'+old
    if sha(result)!=FINAL[kind]:raise ValueError('Unexpected expiry proof component: '+kind)
    return result
