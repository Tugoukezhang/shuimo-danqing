"""Compare exact final Stage10 to its independently passing slot candidate.
Known header-only button geometry change normalized against the previous
actual full target table SHA; all untouched targets retain real observed
order/rects, not assumed identical. No product mutation."""
from pathlib import Path
import argparse,json,hashlib,collections
P=argparse.ArgumentParser();P.add_argument('--baseline',type=Path,required=True);P.add_argument('--final',type=Path,required=True);A=P.parse_args()
sha=lambda x:hashlib.sha256(x if isinstance(x,bytes) else x.encode()).hexdigest();jsha=lambda x:sha(json.dumps(x,ensure_ascii=False,separators=(',',':')))
def load(p):
 a=p.read_text().splitlines();assert len(a)==2;return json.loads(a[0]),json.loads(a[1])
m,b=load(A.baseline);n,c=load(A.final);assert m['actualScreen']=='31d58032584821955802b6bef985888b4055b81838fa4ee9b357deeafadc17df' and m['actualEntry']=='2f8cb9968be52089ec4c0b25c2d7e8c3be7cde4ef22e2e075e59dbf5f4b941da'
target=lambda q:dict(zip(('x','y','w','h','custom'),[*q,False]))
oldWorkshop=list(map(target,[(249,0,53,62),(303,0,53,62),(3,30,55,32),(59,30,59,32),(119,30,63,32),(183,30,64,32)]))
newWorkshop=list(map(target,[(235,0,58,62),(296,0,64,62),(4,30,80,32),(86,30,80,32),(169,0,64,62)]))
oldDistrict=list(map(target,[(6,22,81,32),(89,22,82,32),(173,0,65,54),(241,2,53,50),(299,2,53,50)]))
newDistrict=list(map(target,[(6,22,81,32),(89,22,82,32),(173,0,65,54),(239,0,54,54),(296,0,64,54)]))
def normalize(z,old):
 if z['targetsSHA']==old['targetsSHA']:return {'kind':'exact','hash':z['targetsSHA']}
 if z['page']=='workshop':a,b=newWorkshop,oldWorkshop
 elif z['page']=='district':a,b=newDistrict,oldDistrict
 else:return {'kind':'unexpected-page','hash':z['targetsSHA']}
 ts=z['targetTable'];assert jsha(ts)==z['targetsSHA']
 idx=[i for i in range(len(ts)-len(a)+1) if ts[i:i+len(a)]==a]
 if len(idx)!=1:return {'kind':'missing/ambiguous-header','matches':idx,'hash':z['targetsSHA']}
 i=idx[0];nt=ts[:i]+b+ts[i+len(a):];h=jsha(nt)
 return {'kind':'header-only' if h==old['targetsSHA'] else 'other-target-difference','hash':h,'index':i,'actualHeader':a,'oldHeader':b,'otherTargets':len(ts)-len(a)}
def key(f):return (f['stage'],f['page'],f['room'],f['t'],f['clock'])
x={key(f):f for f in b['frames']};y={key(f):f for f in c['frames']};ks=set(x)&set(y);pairs=[(x[k],y[k]) for k in sorted(ks)]
diff=collections.Counter();examples={};header=collections.Counter();normFailures=[];headerExample={}
for a,z in pairs:
 for k in ('stateSHA','artsSHA','clip','status','cats','layout','labels','protection','mapStatusPaint','area'):
  if a[k]!=z[k]:diff[k]+=1;examples.setdefault(k,{'phase':key(a),'before':a[k] if k not in ('layout','labels') else 'full numeric observation','after':z[k] if k not in ('layout','labels') else 'full numeric observation'})
 r=normalize(z,a);header[r['kind']]+=1;headerExample.setdefault(r['kind'],r)
 if r['kind'] not in ('exact','header-only'):normFailures.append({'phase':key(z),**r})
actionsA=[v['label'] for v in b['actions']];actionsB=[v['label'] for v in c['actions']]
out={'candidateSource':m['actualScreen'],'finalSource':n['actualScreen'],'finalEntry':n['actualEntry'],'finalModules':n['stage10Modules'],'baselineLogSHA':sha(A.baseline.read_bytes()),'finalLogSHA':sha(A.final.read_bytes()),'paired':len(pairs),'priorFrames':len(b['frames']),'finalFrames':len(c['frames']),'differences':dict(diff),'examples':examples,'headerTargetKinds':dict(header),'headerExamples':headerExample,'normalizedTargetFailures':normFailures[:8],'actualActionLabelsEqual':actionsA==actionsB,'actualActions':[{'prior':a,'final':z} for a,z in zip(b['actions'],c['actions'])],'finalPass':c['pass'],'gatePass':bool(c['pass'] and b['pass'] and len(pairs)==len(x)==len(y) and not diff and not normFailures and actionsA==actionsB)}
print(json.dumps(out,ensure_ascii=False,separators=(',',':')))
