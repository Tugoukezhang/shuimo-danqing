"""Read only numeric test logs; no media or source generation."""
from pathlib import Path
import json
p=Path(__file__).resolve().parent
def read(name):return [json.loads(l)for l in (p/name).read_text().splitlines()]
a,b=read('baseline.jsonl'),read('candidate.jsonl');assert len(a)==len(b)==6
nWorld=nMatrix=0;maxResidual=0
for old,new in zip(a,b):
 assert (old['width'],old['case'])==(new['width'],new['case'])
 assert old['pass'] and new['pass'] and not old['pageErrors'] and not new['pageErrors']
 assert old['manifest']['rulesSHA256']==new['manifest']['rulesSHA256']
 assert old['manifest']['hostSHA256']==new['manifest']['hostSHA256']
 assert old['manifest']['nativeSHA256']==new['manifest']['nativeSHA256']
 assert len(old['samples'])==len(new['samples'])
 for x,y in zip(old['samples'],new['samples']):
  u,v=x['geometry'],y['geometry']
  assert x['state']['stateSHA']==y['state']['stateSHA']
  assert all(u['footCSS'][k]==v['footCSS'][k] for k in ('x','y','z','zy'))
  assert u['draw']['key']==v['draw']['key'] and u['draw']['crop']==v['draw']['crop']
  delta=[v['draw']['css'][i]-u['draw']['css'][i]for i in range(4)]
  assert max(abs(delta[i])for i in (0,2,3))<1e-6
  assert abs(delta[1]+u['bottomDeltaLogical']*u['draw']['scaleCSS'][1])<1e-6
  assert abs(v['bottomDeltaLogical'])<1e-6
  maxResidual=max(maxResidual,abs(v['bottomDeltaLogical']));nWorld+=1
 assert len(old['matrix'])==len(new['matrix'])
 for x,y in zip(old['matrix'],new['matrix']):
  assert x['tag']==y['tag']
  assert x['draw']['crop']==y['draw']['crop'] and x['draw']['key']==y['draw']['key']
  assert not x['draw']['mirror'] and y['draw']['mirror']==(y['tag']['face']==-1)
  assert max(abs(x['draw']['css'][i]-y['draw']['css'][i])for i in (0,2,3))<1e-6
  assert abs(y['bottomDeltaLogical'])<1e-6
  nMatrix+=1
assert nWorld==10 and nMatrix==208
print(json.dumps({'worldSameRuleStateAndFoot':nWorld,'controlledPairwiseCropSizeAndReflection':nMatrix,'maximumActualWorldBottomResidualLogical':maxResidual}))
