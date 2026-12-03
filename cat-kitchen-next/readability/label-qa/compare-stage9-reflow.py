"""Numeric reflow regression against actual same-inset source baseline.
No expectation of equal projected positions or hit target geometry: compare
actual state, visible semantic coverage and per-view root-relative motion.
Keep real body/peer/facility intersections explicit; not pixels or FPS."""
from pathlib import Path
import argparse,json,math,collections,hashlib
P=argparse.ArgumentParser();P.add_argument('--baseline',type=Path,nargs='+',required=True);P.add_argument('--final',type=Path,nargs='+',required=True);A=P.parse_args()
eps=1e-5
def read(paths):
 out={};locks=[]
 for p in paths:
  rows=[json.loads(l) for l in p.read_text().splitlines()];locks.append({'file':str(p),'sha':hashlib.sha256(p.read_bytes()).hexdigest(),'source':rows[0]})
  for r in rows[1:]:
   k=(r.get('safe','normal'),r['viewport'][0],r['spec']['id']);assert k not in out;out[k]=r
 return out,locks
def inter(a,b):return max(0,min(a[0]+a[2],b[0]+b[2])-max(a[0],b[0]))*max(0,min(a[1]+a[3],b[1]+b[3])-max(a[1],b[1]))
def stable(a,b):
 if not a or not b or not a['label'].get('root') or not b['label'].get('root'):return False
 x,y=a['label'],b['label']
 return a['rect'][2:]==b['rect'][2:] and all(x.get(k)==y.get(k) for k in ('role','id','ref','members','rank','captain','count','ranks','level','type'))
def key(v):return (v['stage'],v['page'],v['room'],v['t'],v['clock'])
def sem(obj):return {k:v for k,v in obj.items() if k not in ('drawRect','rect')}
def compare_sem(a,b):
 la,lb=a['layout'],b['layout']
 # Preferred input rect/root and exact group identities/payload preserved.
 if la['inputs']!=lb['inputs'] or la['obstacles']!=lb['obstacles'] or la['bounds']!=lb['bounds']:return False
 p=[(sem(v['label']),v['rect'][2:]) for v in la['placed']]
 q=[(sem(v['label']),v['rect'][2:]) for v in lb['placed']]
 if p!=q:return False
 x=[(sem(v),v['drawRect'][2:]) for v in a['labels']]
 y=[(sem(v),v['drawRect'][2:]) for v in b['labels']]
 # Actual panel dimensions from transformed canvas may have 1e-14 noise.
 if len(x)!=len(y):return False
 for (s1,r1),(s2,r2) in zip(x,y):
  if s1!=s2 or any(abs(v-w)>eps for v,w in zip(r1,r2)):return False
 return True
def percent(a,q):
 if not a:return 0
 a=sorted(a);return a[min(len(a)-1,max(0,math.ceil(q*len(a))-1))]
def stats(a):return {'n':len(a),'p95':percent(a,.95),'max':max(a,default=0)}
def cost(v,rect,layout):
 hard=[];soft=[];peer=[]
 for o in layout['obstacles']:
  if o.get('id')==v['label']['id']:continue
  a=inter(rect,o['rect'])
  if a>eps:(hard if o['weight']>=13 else soft).append((o['id'],a,o['weight']))
 for o in layout['placed']:
  if o['label']['id']==v['label']['id']:continue
  a=inter(rect,o['rect'])
  if a>eps:peer.append((o['label']['id'],a))
 return {'hard':hard,'soft':soft,'peer':peer,'hardArea':sum(v[1] for v in hard),'softArea':sum(v[1] for v in soft),'peerArea':sum(v[1] for v in peer)}
def motions(fs):
 buckets={};jumps=[];allsteps=[];transitions=collections.Counter()
 for a,b in zip(fs,fs[1:]):
  if (a['stage'],a['page'],a['room'])!=(b['stage'],b['page'],b['room']) or b['frame']!=a['frame']+1:continue
  x={v['label']['id']:v for v in a['layout']['placed']};y={v['label']['id']:v for v in b['layout']['placed']}
  for k,q in y.items():
   p=x.get(k)
   if not stable(p,q):continue
   r1,r2=p['label']['root'],q['label']['root'];dx=r2['x']-r1['x'];dy=r2['y']-r1['y'];bx=q['rect'][0]-p['rect'][0];by=q['rect'][1]-p['rect'][1];root=math.hypot(dx,dy);screen=math.hypot(bx,by);relative=math.hypot(bx-dx,by-dy)
   z={'stage':b['stage'],'id':k,'role':q['label']['role'],'ref':q['label'].get('ref'),'members':q['label'].get('members'),'from':[a['t'],a['clock']],'to':[b['t'],b['clock']],'rootDelta':[dx,dy],'labelDelta':[bx,by],'root':root,'screen':screen,'relative':relative,'before':p['rect'],'after':q['rect']}
   # Conflict onset/end on actual placed rectangles. Additionally witness
   # previous offset at current root ONLY for jumps, not a proposed policy.
   cp=cost(p,p['rect'],a['layout']);cq=cost(q,q['rect'],b['layout'])
   for typ in ('hard','soft','peer'):
    if not cp[typ] and cq[typ]:transitions[typ+'Start']+=1
    if cp[typ] and not cq[typ]:transitions[typ+'End']+=1
   if relative>=12 and root<=6:
    bd=b['layout']['bounds'];rx=max(bd[0],min(bd[0]+bd[2]-p['rect'][2],p['rect'][0]+dx));ry=max(bd[1],min(bd[1]+bd[3]-p['rect'][3],p['rect'][1]+dy));carry=[rx,ry,*p['rect'][2:]]
    z.update(oldConflict=cp,newConflict=cq,priorOffsetCurrent=carry,priorOffsetConflict=cost(q,carry,b['layout']));jumps.append(z)
   allsteps.append(z);buckets.setdefault(b['stage'],[]).append(z)
 def summarize(xs):
  low=[x for x in xs if x['root']<=6]
  return {'root':stats([x['root'] for x in xs]),'screen':stats([x['screen'] for x in xs]),'relativeAll':stats([x['relative'] for x in xs]),'relativeSmallRoot':stats([x['relative'] for x in low]),'smallRootJumps12':sum(x['relative']>=12 for x in low)}
 return {'all':summarize(allsteps),'views':{k:summarize(v) for k,v in buckets.items()},'transitions':dict(transitions),'worst':sorted(jumps,key=lambda z:z['relative'],reverse=True)[:12]}
def tokens(f):
 out=[]
 for v in f['protection']:
  if 'rows' in v:out.extend((v['room'],x['kind'],x['text']) for row in v['rows'] for x in row)
  else:
   for x in v['inline']:
    t=x['text'];t=('护'+t if t.startswith('盾') else '缓冲'+t[1:] if t.startswith('缓') else '阀就绪' if t=='阀备' else t)
    out.append((v['room'],x['kind'],t))
 return set(out)
def protection_overlap(f):
 rects=[q['rect'] for v in f['protection'] for q in ([v] if 'rect' in v else v.get('inline',[]))]
 return sum(inter(v['drawRect'],r) for v in f['labels'] for r in rects)
def area_summary(fs):
 keys=sorted({k for f in fs for k in f['area']})
 return {k:{'total':sum(f['area'].get(k,0) for f in fs),'max':max((f['area'].get(k,0) for f in fs),default=0),'frames':sum(f['area'].get(k,0)>eps for f in fs)} for k in keys}
def represented(f):
 out=set()
 for v in f['layout']['placed']:
  q=v['label']
  if q.get('ref') is not None:out.add(q['ref'])
  out.update(q.get('members') or [])
 return out
def missing_visible(f):
 have=represented(f);clip=f['clip'];r=[]
 for a in f.get('actorRoots',[]):
  p=a['root']
  if 10<=p['x']<=350 and clip[1]+10<=p['y']<=clip[1]+clip[3]-6 and a['ref'] not in have:r.append(a)
 return r
def canonical(v):return {k:z for k,z in v['label'].items() if k not in ('root','rect')}
B,bl=read(A.baseline);C,cl=read(A.final);res=[]
for k,c in C.items():
 fs=c['frames'];b=B.get(k);cm=motions(fs);row={'key':k,'finalPass':c['pass'],'finalFrames':len(fs),'finalActions':[a['label'] for a in c['actions']],'finalCanvas':c['canvas'],'finalMotion':cm,'finalAreas':area_summary(fs)}
 if not b:row['unpairedReason']='No same-inset baseline';res.append(row);continue
 bs=b['frames'];bm=motions(bs);bd={key(v):v for v in bs};cd={key(v):v for v in fs};ks=set(bd)&set(cd);pairs=[(bd[z],cd[z]) for z in sorted(ks)]
 row.update(baselinePass=b['pass'],baselineFrames=len(bs),baselineActions=[a['label'] for a in b['actions']],baselineCanvas=b['canvas'],baselineMotion=bm,baselineAreas=area_summary(bs),paired=len(pairs),pairedFraction=len(pairs)/max(len(fs),len(bs),1))
 counter=collections.Counter();inc=collections.Counter();maxInc={};lostToken=[];unrepresented=[];steps=[];countChange=[];semantic=[]
 for a,z in pairs:
  for f in ('stateSHA','cats','artsSHA','targetsSHA','clip','status'):
   if a[f]!=z[f]:counter[f]+=1
  p={v['label']['id']:v for v in a['layout']['placed']};q={v['label']['id']:v for v in z['layout']['placed']}
  for id in p.keys()&q.keys():
   u,v=p[id],q[id]
   if stable(u,v):
    rr,ss=u['label']['root'],v['label']['root'];dx=ss['x']-rr['x'];dy=ss['y']-rr['y'];sx=v['rect'][0]-u['rect'][0];sy=v['rect'][1]-u['rect'][1];rel=math.hypot(sx-dx,sy-dy)
    steps.append({'stage':a['stage'],'id':id,'at':[a['t'],a['clock']],'rootDelta':math.hypot(dx,dy),'screenDelta':math.hypot(sx,sy),'relative':rel})
    if canonical(u)!=canonical(v):semantic.append({'at':key(a),'id':id,'old':canonical(u),'new':canonical(v)})
  have_a,have_z=represented(a),represented(z)
  if have_a!=have_z:countChange.append({'at':key(a),'lost':sorted(have_a-have_z),'gained':sorted(have_z-have_a)})
  lost=tokens(a)-tokens(z)
  if lost:lostToken.append({'at':key(a),'lost':sorted(lost)})
  mv=missing_visible(z)
  if mv:unrepresented.append({'at':key(z),'cats':mv})
  for typ in set(a['area'])|set(z['area']):
   d=z['area'].get(typ,0)-a['area'].get(typ,0)
   if d>eps:
    inc[typ]+=1
    if typ not in maxInc or d>maxInc[typ]['delta']:maxInc[typ]={'at':key(a),'delta':d,'before':a['area'].get(typ,0),'after':z['area'].get(typ,0)}
  if protection_overlap(z)>protection_overlap(a)+eps:inc['protection']+=1
 row.update(differences=dict(counter),areaIncreaseFrames=dict(inc),worstAreaIncrease=maxInc,protectionTokensLost=lostToken[:12],unrepresentedVisibleFinal=unrepresented[:12],representationChangeFrames=len(countChange),representationExamples=countChange[:10],sameStableLabelSemanticMismatch=semantic[:10],samePhaseProjectedDisplacement={'root':stats([x['rootDelta'] for x in steps]),'screen':stats([x['screenDelta'] for x in steps]),'relative':stats([x['relative'] for x in steps]),'worst':sorted(steps,key=lambda x:x['relative'],reverse=True)[:10]},pairedBaselineArea=area_summary([a for a,z in pairs]),pairedFinalArea=area_summary([z for a,z in pairs]))
 res.append(row)
print(json.dumps({'baselineLocks':bl,'finalLocks':cl,'cases':res},ensure_ascii=False,separators=(',',':')))
