"""Exact integration replay of independently verified control adapter.\nAdjacent aid/guardian insertions use separate exact anchors; no changes to behavior."""
from hashlib import sha256
BASE='4c5cecb4c720ce444777288b683189bb19829204183f2d6a1057db7ab8c1e445'
def adapt_screen(src,module_source,expectedSHA=BASE):
 if expectedSHA!=BASE or sha256(src.encode()).hexdigest()!=BASE:raise ValueError('Unexpected Stage10 manual control base')
 def one(a,b):
  nonlocal src
  if src.count(a)!=1:raise ValueError('Manual control anchor mismatch '+a[:120])
  src=src.replace(a,b,1)
 one(' let contactMarks=[],contactActors48=new Set();',' const manualControl11=KitchenManualControl11.create();\n let contactMarks=[],contactActors48=new Set();')
 one('guardianFlash=null;repairFeedback.clear();','guardianFlash=null;manualControl11.clear();repairFeedback.clear();')
 one(' function castGuardian(i,kind){',''' function castManualNet11(i){
  const before=manualControl11.beforeNet(s,i);
  if(!R.action(s,i,'net'))return false;
  const receipt=manualControl11.net(s,before,defenseClock.now());
  if(receipt)for(const detail of receipt.receipts)genShot.repairResultMeta(detail);
  return true;
 }
 function castGuardian(i,kind){''')
 one("  const frostBefore=kind==='chill'?frostState.beforeGuardian(s,i):[];",
     "  const frostBefore=kind==='chill'?frostState.beforeGuardian(s,i):[];\n  const chillHpBefore=manualControl11.beforeChill(frostBefore);")
 one("if(kind==='chill'){for(const c of frostState.guardian(s,i,frostBefore,defenseClock.now()))pulse(1,w.position(c,0),'def',i);}",
     "if(kind==='chill'){for(const c of frostState.guardian(s,i,frostBefore,defenseClock.now())){pulse(1,w.position(c,0),'def',i);manualControl11.chill(s,c,chillHpBefore.get(c),defenseClock.now());}}")
 one("const ok=R.action(s,room,'net');if(ok){feedback='挖洞已打断';sound('net');}","const ok=castManualNet11(room);if(ok){feedback='挖洞已打断';sound('net');}")
 one('function combatPose(c,legacy,attack=false,ignoreOrdinaryMarker=false){','function combatPose(c,legacy,attack=false,ignoreOrdinaryMarker=false,ignoreManualHit=false){')
 one('if(c.hitAt===s.t&&clock>=280&&clock<720&&!c.walk)return 3;','if(!ignoreManualHit&&c.hitAt===s.t&&clock>=280&&clock<720&&!c.walk)return 3;')
 one('const pose=combatPose(c,c.walk?0:2,attack,ordinaryMarker);',
     'const manualHurt=manualControl11.active(s,c,defenseClock.now());\n  const pose=manualHurt?.active?3:combatPose(c,c.walk?0:2,attack,ordinaryMarker,!!manualHurt?.sameBeat);')
 one('hitAge:c.hitAt===s.t?Math.max(0,clock-280):undefined,dodge,fog:!!c.fog,contactLead,shotActor:c});',
     'hitAge:manualHurt?.active?manualHurt.age:c.hitAt===s.t&&!manualHurt?.sameBeat?Math.max(0,clock-280):undefined,dodge,fog:!!c.fog,contactLead,shotActor:c});')
 one('for(const cue of KitchenFrostState8.layout(frostEntries,sceneTop,sceneBottom))KitchenFrostState8.paint(g,cue);',
     '''const frostCues=KitchenFrostState8.layout(frostEntries,sceneTop,sceneBottom);
  for(const cue of frostCues)KitchenFrostState8.paint(g,cue);
  for(const c of cats){
   const active=manualControl11.active(s,c,defenseClock.now());if(!active?.net)continue;
   const p=project(stagedFoot48(c)),cue=KitchenManualControl11.geometry(p.x,p.y,actorSize48(c,project),active.age,sceneTop,sceneBottom);
   if(!cue||frostCues.some(v=>KitchenManualControl11.overlaps(cue.rect,v.rect)))continue;
   KitchenManualControl11.paint(g,cue);
  }''')
 return module_source+'\n'+src
