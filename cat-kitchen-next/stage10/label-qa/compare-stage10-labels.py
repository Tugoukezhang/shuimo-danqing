"""Independent Stage10 strict evidence gate. Reads text-only actual Canvas
samples; no product mutation or renderer. Relative-motion continuity uses
unchanged actor ref/group membership + semantic identity and dimensions.
Per-frame hard/peer/facility obstruction increases fail; averages cannot
override any maximum jump regression."""
from pathlib import Path
import argparse,json,math,collections,itertools,hashlib
P=argparse.ArgumentParser();P.add_argument('--baseline',type=Path,nargs='+',required=True);P.add_argument('--candidate',type=Path,nargs='+');A=P.parse_args()
eps=1e-5;sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
def read(paths):
 cases={};meta=[]
 for p in paths:
  rows=[json.loads(l) for l in p.read_text().splitlines()]
  meta.append({'path':str(p),'sha':sha(p),'source':rows[0]})
  for q in rows[1:]:
   k=(q['viewport'][0],q['spec']['id']);assert k not in cases,k;cases[k]=q
 return cases,meta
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
def status_contract(f):
 for a in f.get('mapStatusPaint',[]):
  p=a['statusScope'];font=float(a['font'].split('px')[0].split()[-1])
  # Actual fitText can lower an overwide plain caption to >=10; protected
  # status must retain the same 10 measured width/contract.
  if p['protectedStatus'] and abs(font-10)>eps:return False
  if not p['protectedStatus'] and not (10-eps<=font<=12+eps):return False
 return True
def visible_missing(f):
 represented=set()
 for v in f['layout']['placed']:
  l=v['label']
  if l.get('ref') is not None:represented.add(l['ref'])
  represented.update(l.get('members') or [])
 c=f['clip']
 return [a['ref'] for a in f.get('actorRoots',[]) if 10<=a['root']['x']<=350 and c[1]+10<=a['root']['y']<=c[1]+c[3]-6 and a['ref'] not in represented]
def protection_overlap(f):
 rects=[q['rect'] for v in f['protection'] for q in ([v] if 'rect' in v else v.get('inline',[]))]
 return sum(inter(v['drawRect'],r) for v in f['labels'] for r in rects)
def area_summary(fs):
 keys=sorted({k for f in fs for k in f['area']})
 return {k:{'total':sum(f['area'].get(k,0) for f in fs),'max':max((f['area'].get(k,0) for f in fs),default=0),'frames':sum(f['area'].get(k,0)>eps for f in fs)} for k in keys}
B,bmeta=read(A.baseline);C,cmeta=read(A.candidate or []);results=[]
for k,b in B.items():
 fs=b['frames'];bm=motions(fs);o={'case':k,'spec':b['spec'],'baselinePass':b['pass'],'baselineFrames':len(fs),'baselineActions':b['actions'],'baselineMotion':bm,'baselineAreas':area_summary(fs)}
 if k in C:
  c=C[k];cs=c['frames'];cm=motions(cs);o.update(candidatePass=c['pass'],candidateFrames=len(cs),candidateActions=c['actions'],candidateMotion=cm,candidateAreas=area_summary(cs))
  bd={key(v):v for v in fs};cd={key(v):v for v in cs};nkeys=set(bd)&set(cd);pairs=[(bd[x],cd[x]) for x in sorted(nkeys)];n=len(pairs)
  failures=[];mismatch=collections.Counter();area_up=collections.Counter();worst_increase={};token_lost=[];inserted=[]
  if b['fixtureSHA']!=c['fixtureSHA']:failures.append('fixture mismatch')
  if b['actions']!=c['actions']:failures.append('native actions differ')
  if not b['pass'] or not c['pass']:failures.append('native error')
  if len(bd)!=len(fs) or len(cd)!=len(cs):failures.append('duplicate phase keys')
  paired_fraction=n/max(len(fs),len(cs),1)
  if paired_fraction<.9:failures.append('less than 90% exact-phase paired')
  for a,z in pairs:
   for f in ('stateSHA','targetsSHA','artsSHA','status','clip','drawer','cats'):
    if a[f]!=z[f]:mismatch[f]+=1
   if not compare_sem(a,z):mismatch['labels']+=1
   if not status_contract(z):mismatch['protectionMapStatusFont']+=1
   if visible_missing(z):mismatch['visibleUnrepresented']+=1
   for f in set(a['area'])|set(z['area']):
    # Own device plate overlap measured separately (also must not worsen).
    diff=z['area'].get(f,0)-a['area'].get(f,0)
    if diff>eps:
     area_up[f]+=1
     if f not in worst_increase or diff>worst_increase[f]['delta']:worst_increase[f]={'at':key(a),'delta':diff,'before':a['area'].get(f,0),'after':z['area'].get(f,0)}
   d=protection_overlap(z)-protection_overlap(a)
   if d>eps:area_up['protection']+=1
   lost=tokens(a)-tokens(z)
   if lost:token_lost.append({'at':key(a),'lost':sorted(lost)})
  if mismatch:failures.append('same-phase rule/draw/target/label semantics mismatch')
  if area_up:failures.append('per-frame obstruction increases')
  if token_lost:failures.append('Stage8 protection token lost')
  motion_regression=[]
  for view,base_m in {'ALL':bm['all'],**bm['views']}.items():
   new_m=({'ALL':cm['all'],**cm['views']}).get(view)
   if not new_m:motion_regression.append({'view':view,'reason':'missing continuity'});continue
   for typ in ('relativeAll','relativeSmallRoot'):
    bmax=base_m[typ]['max'];cmax=new_m[typ]['max']
    if cmax>bmax+eps:motion_regression.append({'view':view,'metric':typ,'before':bmax,'after':cmax})
  if motion_regression:failures.append('worst relative jump worsened')
  o.update(paired=n,pairedFraction=paired_fraction,mismatches=dict(mismatch),areaIncreaseFrames=dict(area_up),worstAreaIncrease=worst_increase,protectionTokensLost=token_lost[:10],motionRegressions=motion_regression,failures=failures,gatePass=not failures,pairedBaselineArea=area_summary([x for x,_ in pairs]),pairedCandidateArea=area_summary([z for _,z in pairs]))
 results.append(o)
ret={'baseline':bmeta,'candidate':cmeta,'cases':results,'allGatesPass':bool(C) and set(C)==set(B) and all(q.get('gatePass') for q in results)}
print(json.dumps(ret,ensure_ascii=False,separators=(',',':')))
