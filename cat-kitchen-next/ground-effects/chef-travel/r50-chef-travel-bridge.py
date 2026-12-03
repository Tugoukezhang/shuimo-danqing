"""Exact Stage6 migration-player renderer-only direction adapter."""
import hashlib
BASE='1518d9c41f9eac01e6410f8005646763339bb8b3855efa4bd4eb5b903c5b9fea'
def adapt_screen(s,module_source):
 if hashlib.sha256(s.encode()).hexdigest()!=BASE:raise ValueError('Review exact Stage6 screen lock')
 def edit(a,b):
  nonlocal s
  assert s.count(a)==1,a[:100];s=s.replace(a,b,1)
 edit(' function trailTravelActors45(project,z,deferredLeaves=[],deferredGate=null){',' const chefTravelHeading7=KitchenChefTravelFacingV1.create();\n function trailTravelActors45(project,z,deferredLeaves=[],deferredGate=null){')
 edit("moving=tr.at!==tr.next||(tr.trace?.length>1&&Math.hypot(tr.trace[0].x-tr.trace[tr.trace.length-1].x,tr.trace[0].y-tr.trace[tr.trace.length-1].y)>.1);chefMotion(hurt?2:1,v.x,v.y,size,s.record.outfit||0,'walk',s.t*1000+clock,1,moving);",
      "heading=chefTravelHeading7.sample(tr,f);chefMotion(hurt?2:1,v.x,v.y,size,s.record.outfit||0,'walk',s.t*1000+clock,heading.face,heading.moving);")
 return module_source+'\n'+s
