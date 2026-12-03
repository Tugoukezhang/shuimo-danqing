"""Final restored-world Stage9 regression. No product/media writes.
Reuse previously validated combined probe, but capture exact original rail.
Compare actual resulting map geometry and state to independent status-only test.
"""
from pathlib import Path
import ast,hashlib,sys,json,argparse
D=Path(__file__).resolve().parent
prior=D/'combined-readability-probe.py'
assert hashlib.sha256(prior.read_bytes()).hexdigest()=='c66f9217182f688273415be40eae9dc3bc48cb8a381a3c03c5da9baea70be2dd'
src=prior.read_text()
old="""mark="panel(r.left,r.top,r.right-r.left,r.bottom-r.top,'rgba(33,49,39,.9)',9);";edit(mark,mark+"if(qaR.geom)qaR.geom.rail={...r};")"""
new="""mark="panel(203,y-2,151,42,'rgba(33,49,39,.84)',9);";edit(mark,mark+"if(qaR.geom)qaR.geom.rail={left:203,right:354,top:y-2,bottom:y+40};")"""
assert src.count(old)==1
src=src.replace(old,new,1)
ast.parse(src)
p=argparse.ArgumentParser(add_help=False);p.add_argument('--log',required=True,type=Path)
a,_=p.parse_known_args()
exec(compile(src,str(prior),'exec'),{'__name__':'__main__','__file__':str(prior)})
rows=lambda path:list(map(json.loads,path.read_text(encoding='utf-8').splitlines()))
base={(x['map'],tuple(x['viewport']),x['safe']):x for x in rows(D/'map-status-candidate.jsonl')[1:]}
out=rows(a.log)
for b in out[1:]:
 key=(b['map'],tuple(b['viewport']),b['safe']);v=base[key]
 assert b['pass'] and not b['errors'] and b['fixtureSHA']==v['fixtureSHA']
 assert len(b['samples'])==len(v['samples'])==7 and len(b['touches'])==len(v['touches'])==9
 geomState=0
 for x,y in zip(v['samples'],b['samples']):
  assert x['tag']==y['tag']
  g=dict(y['geom']);rail=g.pop('rail',None)
  assert g==x['geom'],('live projection not restored',key,x['tag'],g,x['geom'])
  assert y['coverage']==x['coverage'],('world/rail coverage not restored',key,x['tag'],x['coverage'],y['coverage'])
  assert y['mapArgs']==x['mapArgs'] and y['roles']==x['roles'],('status/actor geometry changed',key,x['tag'])
  for k in ('page','viewH','room','player','t','status','drawer','paused','travel','occupancy','movesUsed','rooms','cats','view'):
   assert y['ui'][k]==x['ui'][k],('observed rule/UI state changed',key,x['tag'],k)
  if rail:
   assert rail=={'left':203,'right':354,'top':g['bottom']-45,'bottom':g['bottom']-3}
   if y['ui']['view']['mode']=='fit':
    assert y['railWorldAreaFraction']==0 and not y.get('selectedLandmarksCoveredByRail')
  geomState+=1
 # Original route assertions and real trusted touch checks ran in the probe.
 # All world geometry/selected state is exactly independent candidate. Other
 # screen-only modules may intentionally change control label/ink sizes.
 print(json.dumps({'restoredGeometry':True,'map':key[0],'viewport':key[1],'safe':key[2],'samples':geomState,'realTouches':len(b['touches']),'fitClear':True},ensure_ascii=False))
