"""Compare paired real numeric Canvas logs, without any image or pixel output."""
from pathlib import Path
from collections import Counter
import json,math
D=Path(__file__).resolve().parent
load=lambda name:[json.loads(l) for l in (D/name).read_text().splitlines()]
a=load('label-before.jsonl');b=load('label-after-v2.jsonl');assert len(a)==len(b)==7
assert a[0]['lock']==b[0]['lock'] and a[0]['fixtures']==b[0]['fixtures']
oldBody,newBody=Counter(),Counter();oldPair=newPair=0;n=texts=0;table=[];residual=[]
for x,y in zip(a[1:],b[1:]):
 assert x['pass'] and y['pass'] and x['fixtureSHA']==y['fixtureSHA'] and x['viewport']==y['viewport'] and x['spec']==y['spec']
 assert x['canvas']==y['canvas'] and x['actions']==y['actions']
 assert len(x['samples'])==len(y['samples'])==7
 for v,w in zip(x['samples'],y['samples']):
  assert v['tag']==w['tag'];n+=1
  for k in ('state','targets','clip','drawer','page','room','t'):assert v['ui'][k]==w['ui'][k],(k,w['tag'])
  assert v['geom']==w['geom'];m=w['metrics'];assert not m['outside'] and m['pairArea']<1e-6
  oldPair+=v['metrics']['pairArea'];newPair+=m['pairArea']
  for p in v['metrics']['bodyPairs']:oldBody[p['obstacle']]+=p['area']
  for p in m['bodyPairs']:
   newBody[p['obstacle']]+=p['area'];residual.append((y['viewport'][0],y['spec']['id'],w['tag'],p))
  plates={p['id']:p for p in m['plates']};lab=[l for l in w['labels'] if l['scope']]
  for l in lab:
   p=plates[l['scope']['id']]['rect'];assert l['x']-l['w']/2>=p[0]-.1 and l['x']+l['w']/2<=p[0]+p[2]+.1; texts+=1
  if w['tag']=='focused workshop':
   rid=w['ui']['room'];cats=[c for c in w['ui']['state']['cats'] if c['room']==rid and not c['delay'] and c['hp']>0]
   ps=[p['panels'][0] for p in plates.values() if p['panels'][0].get('room')==rid]
   assert sum(1 if p['role']=='rank' else p.get('count',0) for p in ps)==len(cats)
   assert next(p for p in ps if p['role']=='doorHp')['hp']==w['ui']['state']['rooms'][rid]['door']
   table.append([y['viewport'][0],y['spec']['id'],v['metrics']['pairArea'],m['pairArea'],v['metrics']['bodyArea'],m['bodyArea']])
assert n==42 and newPair==0 and set(newBody)=={'facility'}
print(json.dumps({'samples':n,'fittedPanelTexts':texts,'unchanged':'fixture/state/touch geometry/clip/route','oldPairs':oldPair,'newPairs':newPair,'oldBody':oldBody,'newBody':newBody,'totalOldBody':sum(oldBody.values()),'totalNewBody':sum(newBody.values()),'focusedWorkshop':table,'residual':residual},ensure_ascii=False,indent=2))
