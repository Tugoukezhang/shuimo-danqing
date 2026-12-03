"""Compare exact paired rule/target/role/label geometry and actual cue rectangles.
Only numeric logs; visual alpha/actual pixel occlusion and device timing untested."""
from pathlib import Path
import argparse,json,hashlib,collections
P=argparse.ArgumentParser();P.add_argument('--baseline',nargs='+',type=Path,required=True);P.add_argument('--candidate',nargs='+',type=Path,required=True);A=P.parse_args()
def load(paths):
 d={};hashes={};locks=[]
 for p in paths:
  b=p.read_bytes();hashes[str(p)]=hashlib.sha256(b).hexdigest();rows=[json.loads(x) for x in b.splitlines()];locks.append(rows[0]['lock']);
  for r in rows[1:]:
   k=(tuple(r['viewport']),r['fixture']);assert k not in d,k;d[k]=r
 return d,hashes,locks
b,bh,bl=load(A.baseline);c,ch,cl=load(A.candidate);assert b.keys()==c.keys(),(b.keys(),c.keys());I=lambda a,b:max(0,min(a[0]+a[2],b[0]+b[2])-max(a[0],b[0]))*max(0,min(a[1]+a[3],b[1]+b[3])-max(a[1],b[1]));
def clip(a,b):
 x=max(a[0],b[0]);y=max(a[1],b[1]);X=min(a[0]+a[2],b[0]+b[2]);Y=min(a[1]+a[3],b[1]+b[3]);return [x,y,max(0,X-x),max(0,Y-y)]
def normalize(rows):return [{k:v for k,v in r.items() if k not in ('order','lastOrder','ref')} for r in rows]
def key(f):return (f['stage'],f['page'],f['room'],f['t'],f['clock'])
def label_regions(obj):
 # Exact mapLabel44 paints separate distant 17px name / 15px status panels.
 # The measured compact union is NOT itself a label. Reconstruct the two
 # rectangles from that union and the locked source width caps119/117.
 # Around exactly119 width, the 1..2px possible status inset is conservatively
 # enclosed rather than claiming exact x; .02px accounts for transform float.
 if obj['role']!='mapLabel' or len(obj.get('text',[]))<2:return [obj['rect']]
 x,y,w,h=obj['rect'];eps=.02;name=[x-eps,y-eps,min(w,119)+2*eps,17+2*eps];sw=min(w,117)
 if w>119+.01:sx=x+w-117
 elif w<119-.01:sx=x+(w-sw)/2
 else:sx=x+1;sw=118
 status=[sx-eps,y+h-15-eps,sw+2*eps,15+2*eps];return [name,status]
def cue_stats(case):
 kinds={};worst=[]
 for f in case['frames']:
  clip0=f['clip'];per={}
  for cue in f['vfx']:
   k=cue['kind'];p=clip(cue['rect'],clip0);z=per.setdefault(k,{'shapes':0,'outside':0,'overlap':collections.Counter(),'overdraw':collections.Counter(),'w':0,'h':0,'alpha':0,'maxStroke':0});z['shapes']+=1;z['w']=max(z['w'],cue['rect'][2]);z['h']=max(z['h'],cue['rect'][3]);z['alpha']=max(z['alpha'],cue['alpha']);z['maxStroke']=max(z['maxStroke'],cue.get('width',0));z['outside']+=cue['rect'][2]*cue['rect'][3]-p[2]*p[3]
   for role,rows in [('label',f['labels']),('art',f['arts'])]:
    for obj in rows:
     name=role if role=='label' else obj['role'];regions=label_regions(obj) if role=='label' else [obj['rect']];area=sum(I(p,clip(q,clip0)) for q in regions)
     if area<=1e-8:continue
     z['overlap'][name]+=area
     if cue['order']>obj.get('lastOrder',obj['order']):
      z['overdraw'][name]+=area
      if name=='label' and k not in ('existingFX','existingProjectile'):worst.append({'kind':k,'rect':cue['rect'],'label':obj.get('id'),'labelRect':obj['rect'],'area':area,'at':[f['page'],f['t'],f['clock']]})
  for k,p in per.items():
   z=kinds.setdefault(k,{'frames':0,'shapes':0,'outside':0,'maxW':0,'maxH':0,'maxAlpha':0,'maxStroke':0,'sumOverlap':collections.Counter(),'sumOverdraw':collections.Counter(),'maxOverlap':collections.Counter(),'maxOverdraw':collections.Counter()});z['frames']+=1;z['shapes']+=p['shapes'];z['outside']+=p['outside'];z['maxW']=max(z['maxW'],p['w']);z['maxH']=max(z['maxH'],p['h']);z['maxAlpha']=max(z['maxAlpha'],p['alpha']);z['maxStroke']=max(z['maxStroke'],p['maxStroke']);z['sumOverlap'].update(p['overlap']);z['sumOverdraw'].update(p['overdraw']);
   for role,a in p['overlap'].items():z['maxOverlap'][role]=max(z['maxOverlap'][role],a)
   for role,a in p['overdraw'].items():z['maxOverdraw'][role]=max(z['maxOverdraw'][role],a)
 return kinds,sorted(worst,key=lambda x:x['area'],reverse=True)[:8]
out=[]
for k,v in c.items():
 o=b[k];old={key(f):f for f in o['frames']};new={key(f):f for f in v['frames']};common=old.keys()&new.keys();diff=[];counts=collections.Counter()
 for f in common:
  x,y=old[f],new[f];z={'state':x['stateSHA']==y['stateSHA'],'targets':x['targetsSHA']==y['targetsSHA'],'clip':x['clip']==y['clip'],'labels':normalize(x['labels'])==normalize(y['labels']),'arts':normalize(x['arts'])==normalize(y['arts'])};counts.update(n for n,b0 in z.items() if b0)
  if not all(z.values()):diff.append({'at':f,'different':[n for n,b0 in z.items() if not b0]})
 kstats,worst=cue_stats(v);bstats,_=cue_stats(o)
 out.append({'viewport':v['viewport'],'fixture':v['fixture'],'bothPass':o['pass'] and v['pass'],'baselineFrames':len(old),'candidateFrames':len(new),'paired':len(common),'exactEqual':dict(counts),'firstDifferences':sorted(diff,key=lambda x:x['at'])[:12],'sameFixture':o['fixtureSHA']==v['fixtureSHA'],'sameCanvas':o['canvas']==v['canvas'],'trustedActions':len(v.get('trustedTouch',[])),'baselineCues':bstats,'candidateCues':kstats,'worstNewLabelOverdraw':worst})
print(json.dumps({'baselineLogs':bh,'candidateLogs':ch,'baselineLocks':bl,'candidateLocks':cl,'cases':out},ensure_ascii=False,separators=(',',':')))
