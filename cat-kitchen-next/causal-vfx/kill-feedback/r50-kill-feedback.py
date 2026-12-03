"""Stage7 strict screen-only ordinary confirmed kill ground cue."""
from hashlib import sha256
BASE='4c11269643c2c7ba2cf5cefc762f72925160bed9f7f5a9c681f8c265cc5e2173'
def adapt_screen(src,module_source):
 if sha256(src.encode()).hexdigest()!=BASE:raise ValueError('Unexpected Stage7 kill cue base')
 def change(a,b):
  nonlocal src
  if src.count(a)!=1:raise ValueError('Kill cue anchor mismatch: '+a[:110])
  src=src.replace(a,b,1)
 change(' function drawFlights(project,scale,onlyRoom=-1){',''' function drawKillFeedback(project,onlyRoom=-1){
  if(s.status!=='live')return;
  const now=defenseClock.now();
  for(const f of flights){
   if((onlyRoom>=0&&f.room!==onlyRoom)||!KitchenKillFeedback.active(f,now))continue;
   const q=project(f.target),size=actorSize48(f.actor,project);
   KitchenKillFeedback.paint(g,f,now,q.x,q.y,size);
  }
 }
 function drawFlights(project,scale,onlyRoom=-1){''')
 change('    wall(i,project,z,r.door>0,r,front?deferredLeaves:null);','    wall(i,project,z,r.door>0,r,front?deferredLeaves:null);\n    drawKillFeedback(project,i);')
 change('   // Neighboring room contents remain genuine world state, not flat illustration.','   drawKillFeedback(project);\n   // Neighboring room contents remain genuine world state, not flat illustration.')
 change('R.second(s,genShot);impactLedger.seal();','R.second(s,genShot);impactLedger.seal();KitchenKillFeedback.confirm(flights,s,terminalShotResults);')
 return module_source+'\n'+src
