"""Exact optional single committed projectile hurt alignment; no rules or art."""
import hashlib
BASE='56448ab527fa663bb540b8d5bd7963e0ce90c7dfaf519506c9590fc5bde6d01e'
FINAL='782341805dc7b8ff42041a619a7e0f93990492db4ec03a4a87d39ae6fdd06a92'
EDITS=[
  [
    "const bodies=new Map(),guns=new Map();\n  function beginFrame()",
    "const bodies=new Map(),guns=new Map();let directHurt=new WeakMap();\n  function beginFrame()"
  ],
  [
    "if(!detail||!actor||!event)return;\n   for(const f of flights){",
    "if(!detail||!actor||!event)return;\n   let single=null,count=0;\n   for(const f of flights){"
  ],
  [
    "f.receipt=detail;f.miss=!!detail.miss;f.frozen=!!detail.freezeApplied;\n   }\n  }\n  // A projectile",
    "f.receipt=detail;f.miss=!!detail.miss;f.frozen=!!detail.freezeApplied;\n    if(f.actualSource===true){single=f;count++;}\n   }\n   // Only a uniquely allocated, non-passive, living, committed direct hit\n   // can identify which visual contact owns the hurt pose. All unknown/mixed\n   // receipt cases retain existing fallback timing.\n   if(count===1&&detail.actualFireSlots?.length===1&&detail.committedProjectileDamage>0&&detail.passiveDamage===0&&!detail.miss&&!detail.revived&&!detail.actorDeadAfterRevive&&Number.isFinite(single.at+single.duration))directHurt.set(actor,{t:detail.t,at:single.at+single.duration});\n  }\n  function hurtAge(actor,t,now){const hit=directHurt.get(actor);return hit&&hit.t===t&&Number.isFinite(now)?now-hit.at:null;}\n  function clearHurt(){directHurt=new WeakMap();}\n  // A projectile"
  ],
  [
    "return {beginFrame,body,gun,target,source,bind,effect};",
    "return {beginFrame,body,gun,target,source,bind,effect,hurtAge,clearHurt};"
  ],
  [
    "guardianFlash=null;manualControl11.clear();repairFeedback.clear();",
    "guardianFlash=null;shotContact.clearHurt();manualControl11.clear();repairFeedback.clear();"
  ],
  [
    "function combatPose(c,legacy,attack=false,ignoreOrdinaryMarker=false,ignoreManualHit=false){",
    "function combatPose(c,legacy,attack=false,ignoreOrdinaryMarker=false,ignoreManualHit=false,directHurtAge=null){"
  ],
  [
    "if(!ignoreManualHit&&c.hitAt===s.t&&clock>=280&&clock<720&&!c.walk)return 3;",
    "if(!ignoreManualHit&&c.hitAt===s.t&&!c.walk&&(directHurtAge===null?clock>=280&&clock<720:directHurtAge>=0&&directHurtAge<440))return 3;"
  ],
  [
    "const manualHurt=manualControl11.active(s,c,defenseClock.now());\n  const pose=manualHurt?.active?3:combatPose(c,c.walk?0:2,attack,ordinaryMarker,!!manualHurt?.sameBeat);",
    "const manualHurt=manualControl11.active(s,c,defenseClock.now());\n  const directHurtAge=c.hitAt===s.t&&!c.walk&&!manualHurt?.sameBeat?shotContact.hurtAge(c,s.t,defenseClock.now()):null;\n  const pose=manualHurt?.active?3:combatPose(c,c.walk?0:2,attack,ordinaryMarker,!!manualHurt?.sameBeat,directHurtAge);"
  ],
  [
    "hitAge:manualHurt?.active?manualHurt.age:c.hitAt===s.t&&!manualHurt?.sameBeat?Math.max(0,clock-280):undefined,",
    "hitAge:manualHurt?.active?manualHurt.age:c.hitAt===s.t&&!manualHurt?.sameBeat?Math.max(0,directHurtAge??(clock-280)):undefined,"
  ]
]
def sha(s):return hashlib.sha256(s.encode('utf-8')).hexdigest()
def adapt_screen(old):
    if sha(old)!=BASE:raise ValueError('Exact 11gdrpmfrw screen required')
    for prior,nxt in EDITS:
        if old.count(prior)!=1:raise ValueError('Hurt timing anchor not unique')
        old=old.replace(prior,nxt,1)
    if sha(old)!=FINAL:raise ValueError('Unexpected direct hurt checkpoint')
    return old
