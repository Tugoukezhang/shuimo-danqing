"""Strict Stage10 screen adapter: pass optional manual receipt only to build."""
from hashlib import sha256
BASE='75e192607a29e953570ecad333a9190b51198891e5beb634abe1eada147fc897'
def adapt_screen(old,module_source,expectedSHA=BASE):
 if sha256(old.encode()).hexdigest()!=expectedSHA:raise ValueError('manual aid screen base mismatch')
 s=old
 def change(a,b):
  nonlocal s
  if s.count(a)!=1:raise ValueError('manual aid screen anchor '+a[:100]+' '+str(s.count(a)))
  s=s.replace(a,b,1)
 # Same first purchase teaching semantics; just forward optional observer.
 change('function build(s,room,j,type){','function build(s,room,j,type,visual){')
 change('return finish(s,room,j,before,R.build(s,room,j,type));','return finish(s,room,j,before,R.build(s,room,j,type,visual));')
 a="repairFeedback.receive(detail,defenseClock.now(),detail.target==='door'?w.gate:w.chef,sources,delay);\n };"
 change(a,a+'\n const manualAidVisual=KitchenManualAidPresentation.create(detail=>genShot.repairResultMeta(detail));')
 # Actual scene action paths, including old scene drawer variant and first
 # build delegate; legacy HUD intentionally has no new world overlay.
 a='R.build(s,room,d.slot,item.type)'
 if s.count(a)!=3:raise ValueError('manual aid expected three installed scene build callers')
 s=s.replace(a,'R.build(s,room,d.slot,item.type,manualAidVisual)')
 change('firstBuildGuide.build(s,room,d.slot,type)','firstBuildGuide.build(s,room,d.slot,type,manualAidVisual)')
 return module_source+'\n'+s
