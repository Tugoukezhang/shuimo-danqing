"""Compare exact observed native timeline keys and adjacent common transitions.
No rule/game/image operations. Match actual state, roots, draw parameters, labels,
text and hits; do not treat unrelated frame phases as equal.
"""
from pathlib import Path
import json,math,collections
D=Path(__file__).resolve().parent
read=lambda n:[json.loads(l) for l in (D/n).read_text().splitlines()]
def key(f):return (f['stage'],f['page'],f['room'],f['t'],f['clock'])
def semantics(f):return sorted([{k:v for k,v in z.items() if k not in ('rect','paintRect','ref')} for z in f['labels']],key=lambda z:z['id'])
def relative(f0,f1):
 old={z['id']:z for z in f0['labels']};out=[]
 for q in f1['labels']:
  p=old.get(q['id'])
  if not p or p['role']!=q['role'] or p['paintRect'][2:]!=q['paintRect'][2:] or p.get('ref')!=q.get('ref') or p.get('count')!=q.get('count') or p.get('ranks')!=q.get('ranks') or not p.get('root') or not q.get('root'):continue
  dx=q['root']['x']-p['root']['x'];dy=q['root']['y']-p['root']['y'];ad=math.hypot(dx,dy)
  if ad>6:continue
  bx=q['rect'][0]-p['rect'][0];by=q['rect'][1]-p['rect'][1];res=math.hypot(bx-dx,by-dy)
  out.append({'role':q['role'],'id':q['id'],'stage':f1['stage'],'from':[f0['t'],f0['clock']],'to':[f1['t'],f1['clock']],'rootDelta':[dx,dy],'plateDelta':[bx,by],'res':res})
 return out

def compare(base,new):
 a,b=read(base),read(new);out=[]
 for x,y in zip(a[1:],b[1:]):
  assert x['pass'] and y['pass'] and x['viewport']==y['viewport'] and x['spec']==y['spec'] and x['fixtureSHA']==y['fixtureSHA'];m={key(q):q for q in x['frames']};pairs=[(m[key(q)],q) for q in y['frames'] if key(q) in m];oldsteps=[];newsteps=[];oldBody=collections.Counter();newBody=collections.Counter();increases=[]
  for f,g in pairs:
   assert all(f[k]==g[k] for k in ('stateSHA','artsSHA','targetsSHA','status','clip','drawer')),(y['viewport'],key(g));assert semantics(f)==semantics(g),'label/text/HP/roots changed';assert not f['outside'] and not g['outside'] and f['pairArea']<1e-6 and g['pairArea']<1e-6
   assert all(g['bodyByRole'].get(k,0)<1e-6 for k in ('cat','gate','chef'));oldBody.update(f['bodyByRole']);newBody.update(g['bodyByRole']);
   if g['bodyArea']>f['bodyArea']+1e-6:increases.append((key(g),g['bodyArea']-f['bodyArea']))
  for (x0,y0),(x1,y1) in zip(pairs,pairs[1:]):
   if x1['frame']!=x0['frame']+1 or y1['frame']!=y0['frame']+1 or x0['stage']!=x1['stage'] or x0['page']!=x1['page'] or x0['room']!=x1['room']:continue
   oldsteps+=relative(x0,x1);newsteps+=relative(y0,y1)
  assert len(oldsteps)==len(newsteps);r=lambda steps:sorted((q for q in steps if q['res']>=12),key=lambda q:q['res'],reverse=True)
  out.append({'viewport':x['viewport'],'case':x['spec']['id'],'observations':[len(x['frames']),len(y['frames'])],'paired':len(pairs),'stepCount':len(oldsteps),'oldJumps':r(oldsteps),'newJumps':r(newsteps),'oldBody':dict(oldBody),'newBody':dict(newBody),'bodyIncreaseFrames':increases,'stateRootsTargetsTextIdentical':True,'touches':[len(x['trustedTouch']),len(y['trustedTouch'])]})
 return out
for n,base,new in [('V1','timeline-before.jsonl','timeline-after.jsonl'),('V2','timeline-before.jsonl','timeline-after-v2.jsonl'),('V2-direct','workshop-before.jsonl','workshop-after-v2.jsonl')]:
 rows=compare(base,new);print(json.dumps({'experiment':n,'paired':sum(q['paired'] for q in rows),'steps':sum(q['stepCount'] for q in rows),'jumps':[sum(len(q['oldJumps']) for q in rows),sum(len(q['newJumps']) for q in rows)],'rows':rows},ensure_ascii=False))
