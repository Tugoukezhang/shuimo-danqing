"""Offline analysis of actual Stage7 label input trace; never changes layout.
Measure anchor-relative jumps and explain which actual constraints/costs changed.
A fixed-offset witness over a sampled committed beat is diagnostic only, not a
claim of a deployable conflict-free policy or prediction of uncommitted rules.
"""
from pathlib import Path
import argparse,json,math,hashlib
P=argparse.ArgumentParser();P.add_argument('log',type=Path);A=P.parse_args()
rs=[json.loads(x) for x in A.log.read_text().splitlines()];I=lambda a,b:max(0,min(a[0]+a[2],b[0]+b[2])-max(a[0],b[0]))*max(0,min(a[1]+a[3],b[1]+b[3])-max(a[1],b[1]))
def resolve(f,k):
 l=f.get('layout') or {};v=next((v for v in l.get('inputs',[]) if v['id']==k),None);r=next((p['rect'] for p in l.get('placed',[]) if p['id']==k),None);return v,r,l
def clamp(r,b):return [max(b[0],min(b[0]+b[2]-r[2],r[0])),max(b[1],min(b[1]+b[3]-r[3],r[1])),r[2],r[3]]
def metrics(v,r,l):
 hard=[];soft=0;softHits=[];peers=[];peerSoft=0;prior=[];priorCost=0;before=True
 margin=[r[0]-1,r[1]-1,r[2]+2,r[3]+2]
 for p in l['placed']:
  if p['id']==v['id']:before=False;continue
  a=I(r,p['rect']);cost=I(margin,p['rect'])*32
  if a>1e-7:peers.append([p['id'],a]);peerSoft+=a
  if before and cost>1e-7:prior.append([p['id'],cost]);priorCost+=cost
 for o in l['obstacles']:
  if o.get('id')==v['id']:continue
  a=I(r,o['rect'])
  if a<=1e-7:continue
  if o['weight']>=13:hard.append([o['id'],a,o['weight']])
  else:soft+=a*o['weight'];softHits.append([o['id'],a,o['weight']])
 pref=v['rect'];d=math.hypot(r[0]-pref[0],r[1]-pref[1]);h=sum(x[1] for x in hard);weightedH=sum(x[1]*x[2] for x in hard)
 return {'hard':hard,'hardArea':h,'peers':peers,'peerArea':peerSoft,'soft':soft,'softHits':softHits,'priorCost':priorCost,'prior':prior,'distance':d,'cost':d*d*.014+weightedH+soft+priorCost}
def same(v,w):return v and w and v['role']==w['role'] and v.get('ref')==w.get('ref') and v.get('count')==w.get('count') and v.get('ranks')==w.get('ranks') and v['rect'][2:]==w['rect'][2:]
results=[]
for case in rs[1:]:
 jumps=[];fs=case['frames'];
 for a,b in zip(fs,fs[1:]):
  if (a['stage'],a['page'],a['room'])!=(b['stage'],b['page'],b['room']) or b['id']!=a['id']+1 or not a.get('layout') or not b.get('layout'):continue
  for v in a['layout']['inputs']:
   k=v['id'];v0,r0,l0=resolve(a,k);v1,r1,l1=resolve(b,k)
   if not same(v0,v1) or not r0 or not r1 or not v0.get('root') or not v1.get('root'):continue
   dx=v1['root']['x']-v0['root']['x'];dy=v1['root']['y']-v0['root']['y'];d=math.hypot(dx,dy);res=math.hypot(r1[0]-r0[0]-dx,r1[1]-r0[1]-dy)
   if d>6 or res<12:continue
   carry=clamp([r0[0]+dx,r0[1]+dy,r0[2],r0[3]],l1['bounds']);
   event={'id':k,'from':[a['t'],a['clock']],'to':[b['t'],b['clock']],'sameBeat':a['t']==b['t'],'relativeJump':res,'anchorDelta':[dx,dy],'old':r0,'actual':r1,'carried':carry,'oldCost':metrics(v0,r0,l0),'carriedCost':metrics(v1,carry,l1),'actualCost':metrics(v1,r1,l1),'labelOrderEqual':[q['id'] for q in l0['placed']]==[q['id'] for q in l1['placed']]}
   # Offline fixed offsets observed during this same actual committed beat;
   # test each against each frame's real peer layout, not a predicted future.
   beat=[]
   for f in fs:
    if (f['stage'],f['page'],f['room'],f['t'])!=(b['stage'],b['page'],b['room'],b['t']):continue
    v,r,l=resolve(f,k)
    if same(v1,v) and r:beat.append((v,r,l))
   options={(round(r[0]-v['rect'][0],5),round(r[1]-v['rect'][1],5)) for v,r,l in beat}
   witnesses=[]
   for dx0,dy0 in options:
    maxHard=maxPeers=totalSoft=dist=0
    for v,r,l in beat:
     p=clamp([v['rect'][0]+dx0,v['rect'][1]+dy0,r[2],r[3]],l['bounds']);q=metrics(v,p,l);maxHard=max(maxHard,q['hardArea']);maxPeers=max(maxPeers,q['peerArea']);totalSoft+=q['soft'];dist=max(dist,q['distance'])
    if maxHard<1e-5 and maxPeers<1e-5:witnesses.append({'offset':[dx0,dy0],'maxDistance':dist,'totalSoft':totalSoft})
   event['beatFrames']=len(beat);event['observedFixedOffsets']=len(options);event['fixedWitnesses']=sorted(witnesses,key=lambda q:q['totalSoft'])[:4];event['baselineBeatSoft']=sum(metrics(v,r,l)['soft'] for v,r,l in beat);jumps.append(event)
 results.append({'viewport':case['viewport'],'fixture':case['fixture'],'frames':len(fs),'jumps':sorted(jumps,key=lambda j:j['relativeJump'],reverse=True)})
print(json.dumps({'source':rs[0]['lock'],'logSHA':hashlib.sha256(A.log.read_bytes()).hexdigest(),'cases':results},ensure_ascii=False,separators=(',',':')))
