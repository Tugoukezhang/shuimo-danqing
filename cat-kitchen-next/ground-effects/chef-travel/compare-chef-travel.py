"""Exact paired numeric migration evidence, no game/browser/media operations."""
from pathlib import Path
import json,collections,math
D=Path(__file__).resolve().parent
read=lambda n:[json.loads(l) for l in (D/n).read_text().splitlines()]
def retained(d):
 c=collections.Counter();last=None;epoch=None
 for q in d['frames']:
  if epoch!=q['epoch']:epoch=q['epoch'];last=None
  trace=q['trace'];f=q['f'];m=q['motion'];assert m and q['draws']
  if trace and f>trace[0]['t']:
   for a,b in zip(trace,trace[1:]):
    if b['t']>a['t'] and abs(b['x']-a['x'])>1e-7:last=-1 if b['x']<a['x'] else 1
    if f<=b['t']:break
  if q['segment'] in ('hold','vertical'):
   if last is None:c['unknown']+=1
   else:
    c['retainedKnown']+=1
    if m['face']!=last:c['wrongRetained']+=1
    for a in q['draws']:
     if a['key']=='chefMotion41':
      c['retainedSheet']+=1
      if a['sign']!=last:c['wrongRetainedMirror']+=1
  if m['pose']==2:
   c['hurt']+=1
   if last==-1:
    c['hurtLeft']+=1
    if any(a['sign']!=-1 for a in q['draws']):c['hurtStaticMirrorMissing']+=1
  for a in q['draws']:
   if q['segment']=='hold' and m['pose']==1 and a['key']=='chefMotion41':
    c['holdSheet']+=1
    if a['source'][:2]!=[0,0]:c['holdNotPlanted']+=1
 return c
if __name__=='__main__':
 base=read('chef-travel-before-v2.jsonl');new=read('chef-travel-after.jsonl');a,b=base[1:],new[1:];assert len(a)==len(b)==6;tot=collections.Counter();bc,nc,br,nr=(collections.Counter() for _ in range(4));rows=[]
 for x,y in zip(a,b):
  assert x['pass'] and y['pass'] and x['viewport']==y['viewport'] and x['map']==y['map'] and x['actions']==y['actions'] and x['pursuit']==y['pursuit']
  assert len(x['snaps'])==len(y['snaps']) and all(p['rawSHA']==q['rawSHA'] and p['savedSHA']==q['savedSHA'] for p,q in zip(x['snaps'],y['snaps']))
  assert all(x[k]==y[k] for k in ('fromRoom','toRoom','fee','arrivalT','trustedTouch'))
  key=lambda q:(q['tag'],q['epoch'],q['t'],q['f']);m={key(q):q for q in x['frames']};pairs=[(m[key(q)],q) for q in y['frames'] if key(q) in m]
  for p,q in pairs:
   assert all(p[k]==q[k] for k in ('stateSHA','savedSHA','world','screen','targetsSHA','gatesSHA','trace','hp','catchDamage','scout','segment','expectedFace'))
   assert all(p['motion'][k]==q['motion'][k] for k in p['motion'] if k not in ('face','moving'))
   assert len(p['draws'])==len(q['draws']);assert all(aa['key']==bb['key'] and aa['order']==bb['order'] and all(abs(i-j)<1e-6 for i,j in zip(aa['rect'],bb['rect'])) for aa,bb in zip(p['draws'],q['draws']))
  assert not y['coverage'].get('wrongFace') and not y['coverage'].get('wrongMoving') and not y['coverage'].get('wrongWalkMirror')
  c=retained(y);assert not c.get('wrongRetained') and not c.get('wrongRetainedMirror') and not c.get('holdNotPlanted')
  bc.update(x['coverage']);nc.update(y['coverage']);br.update(retained(x));nr.update(c);tot.update({'baseFrames':len(x['frames']),'candidateFrames':len(y['frames']),'paired':len(pairs),'touchesEach':x['trustedTouch']});rows.append({'viewport':x['viewport'],'map':x['map'],'paired':len(pairs),'from':x['fromRoom'],'to':x['toRoom'],'fee':x['fee'],'arrivalT':x['arrivalT'],'allRouteSnapshotsEqual':True})
 assert tot['paired']==1379 and tot['baseFrames']==1380 and tot['candidateFrames']==1379
 print(json.dumps({'totals':tot,'baseline':bc,'candidate':nc,'retainedBase':br,'retainedCandidate':nr,'cases':rows},ensure_ascii=False))
