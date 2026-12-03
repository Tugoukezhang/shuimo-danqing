"""Descriptive A/A noise and A/B/A gate. No trimming or inferred display FPS."""
from pathlib import Path
import argparse,json,statistics,hashlib,itertools,math
def read(p):
 a=[json.loads(l) for l in p.read_text().splitlines()];return a[0],a[1:]
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def med(x):return statistics.median(x) if x else None
def qt(x,q):
 if not x:return None
 a=sorted(x);p=(len(a)-1)*q;i=int(p);return a[i]+(a[min(i+1,len(a)-1)]-a[i])*(p-i)
def stats(x):return {'min':min(x),'median':med(x),'max':max(x)} if x else None
def cfg(x):return f'{x["width"]}:{x["cpu"]}:{x["fixture"]}'
def div(a,b):return a/b if b else None
def vals(x):
 m=x.get('metrics',{});s=x.get('sample',{});c=x.get('cold',{});cold=x.get('coldContinue',{});warm=x.get('warmPause',{})
 count=m.get('intervalCount',0)
 return {**{k:m.get(k) for k in ['intervalMedianMs','intervalP95Ms','intervalP99Ms','intervalMaxMs','intervalOver33_3','intervalOver50','callbackP95Ms','callbackP99Ms','callbackMaxMs','frameCallbacks','actualFXCalls','actualProjectileCalls','bodyDrawCalls']},
  'over33_3Fraction':div(m.get('intervalOver33_3',0),count),'over50Fraction':div(m.get('intervalOver50',0),count),
  'coldContinueMs':cold.get('latencyMs'),'warmPauseMs':warm.get('latencyMs'),'coldTitleEndMs':(c.get('title') or {}).get('callbackEnd'),
  'assetDimensionsObservedMs':(c.get('assetsDimensionsReady') or {}).get('observedAt'),'coldTouchAfterTitleMs':cold.get('tapAfterTitleMs'),
  'warmActualMs':s.get('warmActualMs'),'actualWindowMs':s.get('actualMs'),'firstCallbackAfterWindowMs':s.get('firstCallbackAfterWindowMs')}
KEYS=['intervalMedianMs','intervalP95Ms','intervalP99Ms','intervalMaxMs','intervalOver33_3','intervalOver50','over33_3Fraction','over50Fraction','callbackP95Ms','callbackP99Ms','callbackMaxMs','coldContinueMs','warmPauseMs','coldTitleEndMs','assetDimensionsObservedMs','coldTouchAfterTitleMs','warmActualMs','actualWindowMs','firstCallbackAfterWindowMs']
def complete_ticks(x):
 # Frames in the first and last logical ticks may be partial. All complete
 # intervening contiguous ticks are eligible, never selected by speed.
 a=[(t,list(f)) for t,f in itertools.groupby(x.get('frames',[]),key=lambda f:f['t'])]
 return {t:v for t,v in a[1:-1] if all(f['status']=='live' and f['page']=='workshop' for f in v)}
def tick_match(rows):
 maps=[complete_ticks(x) for x in rows]
 common=sorted(set.intersection(*(set(m) for m in maps))) if maps else []
 z=[]
 for x,m in zip(rows,maps):
  # Never stitch a RAF interval over an excluded tick: only adjacent frame
  # indices in the original ordered buffer are differenced.
  fs=x.get('frames',[]);selected=[f for f in fs if f['t'] in common]
  d=[b['ts']-a['ts'] for a,b in zip(fs,fs[1:]) if a['t'] in common and b['t'] in common]
  z.append({'label':x['label'],'frames':len(selected),'intervals':len(d),'p95':qt(d,.95),'p99':qt(d,.99),'max':max(d) if d else None})
 return {'commonCompleteTicks':common,'stats':z}
def row_summary(x):
 s=x.get('sample',{});m=x.get('metrics',{});return {'index':x['sampleIndex'],'label':x['label'],'passed':x['passed'],'error':x.get('error'),
  'initialSameFixture':x.get('initialActualStateSHA')==x.get('fixtureSHA'),'assetReadyBefore':s.get('assetReadyBefore'),
  'startSHA':s.get('startStateSHA'),'endSHA':s.get('endStateSHA'),'firstT':s.get('firstFrame',{}).get('t'),'lastT':s.get('lastFrame',{}).get('t'),
  'localRange':[m.get('actualLocalMin'),m.get('actualLocalMax')],'totalRange':[m.get('actualTotalMin'),m.get('actualTotalMax')],
  'quality':x.get('geometryBefore',{}).get('quality'),'backing':x.get('geometryBefore',{}).get('backing'),
  'values':vals(x)}
def aa(meta,rows):
 out={}
 for k in sorted(set(cfg(x) for x in rows)):
  group=[x for x in rows if cfg(x)==k];pairs=[]
  for rep in sorted(set(x['rep'] for x in group)):
   rr=[x for x in group if x['rep']==rep];pair={'rep':rep,'rows':[row_summary(x) for x in rr]}
   if len(rr)==2:
    a,b=[vals(x) for x in rr];pair['absDiff']={m:abs(a[m]-b[m]) if a.get(m) is not None and b.get(m) is not None else None for m in KEYS}
    pair['sameStartState']=rr[0].get('sample',{}).get('startStateSHA')==rr[1].get('sample',{}).get('startStateSHA')
    pair['sameEndState']=rr[0].get('sample',{}).get('endStateSHA')==rr[1].get('sample',{}).get('endStateSHA');pair['commonTickDiagnostic']=tick_match(rr)
   pairs.append(pair)
  noise={m:stats([p['absDiff'][m] for p in pairs if p.get('absDiff',{}).get(m) is not None]) for m in KEYS}
  ranges={m:stats([v for x in group if (v:=vals(x).get(m)) is not None]) for m in KEYS}
  out[k]={'pairs':pairs,'ranges':ranges,'observedAbsoluteDrift':noise}
 return out
def aba(rows,noise):
 out={}
 for k in sorted(set(cfg(x) for x in rows)):
  g=[x for x in rows if cfg(x)==k];triples=[]
  for rep in sorted(set(x['rep'] for x in g)):
   rr=[x for x in g if x['rep']==rep];t={'rep':rep,'rows':[row_summary(x) for x in rr]}
   if len(rr)==3 and [x['label'] for x in rr]==['A-before','B','A-after']:
    a,b,c=[vals(x) for x in rr]
    t['BMinusMeanA']={m:b[m]-(a[m]+c[m])/2 if None not in [a.get(m),b.get(m),c.get(m)] else None for m in KEYS}
    t['commonTickDiagnostic']=tick_match(rr)
   triples.append(t)
  agg={}
  for m in KEYS:
   d=[t['BMinusMeanA'][m] for t in triples if t.get('BMinusMeanA',{}).get(m) is not None]
   n=noise[k]['observedAbsoluteDrift'][m]
   mx=n['max'] if n else None
   agg[m]={'diffs':d,'medianDiff':med(d),'lowerCount':sum(v<0 for v in d),'higherCount':sum(v>0 for v in d),'aaMaxAbsDrift':mx,
      'improvementBeyondNoise':len(d)==3 and mx is not None and sum(v<0 for v in d)>=2 and med(d)<-mx,
      'regressionBeyondNoise':len(d)==3 and mx is not None and sum(v>0 for v in d)>=2 and med(d)>mx}
  critical=['intervalP99Ms','intervalMaxMs','over33_3Fraction','over50Fraction','coldContinueMs','warmPauseMs']
  out[k]={'triples':triples,'comparisons':agg,'p95Gate':agg['intervalP95Ms']['improvementBeyondNoise'],
     'criticalRegressions':[m for m in critical if agg[m]['regressionBeyondNoise']]}
 return out
P=argparse.ArgumentParser();P.add_argument('--aa',type=Path,required=True);P.add_argument('--aba',type=Path);P.add_argument('--out',type=Path,required=True);A=P.parse_args()
meta,rows=read(A.aa);assert meta.get('probeRevision')=='rev2-page-deadline';assert len(rows)==48 and len({v['sampleIndex'] for v in rows})==48
summary={'aaLogSHA':sha(A.aa),'probeSHA':meta['probeSHA'],'aaSamples':len(rows),'aaPassed':sum(x['passed'] for x in rows),
 'actualInitialFixtureMatches':sum(x.get('initialActualStateSHA')==x.get('fixtureSHA') for x in rows),
 'assetReadyBefore':sum(x.get('sample',{}).get('assetReadyBefore') is True for x in rows),
 'allPressureWindowsRetained':True,'windowRanges':{k:stats([v for x in rows if (v:=vals(x).get(k)) is not None]) for k in ['warmActualMs','actualWindowMs','firstCallbackAfterWindowMs','coldTouchAfterTitleMs']},
 'aa':aa(meta,rows),'notes':'Observed absolute drift of 3 pairs = conservative noise band, NOT confidence interval or significance. Main all actual elapsed windows; common complete tick metrics are secondary only. RAF callback/paint-command proxy not display scanout; no LoAF data.'}
if A.aba:
 m,r=read(A.aba);assert m['probeSHA']==meta['probeSHA'];summary.update(abaLogSHA=sha(A.aba),abaSamples=len(r),abaPassed=sum(x['passed'] for x in r),aba=aba(r,summary['aa']))
with A.out.open('x',encoding='utf8') as f:json.dump(summary,f,ensure_ascii=False,indent=2)
for k,v in summary['aa'].items():
 p=v['ranges']['intervalP95Ms'];n=v['observedAbsoluteDrift']['intervalP95Ms'];print(k,'p95 range/med',p,'AA max/med',n,'raw',[[round(r['values']['intervalP95Ms'],3) for r in q['rows']] for q in v['pairs']])
if A.aba:
 for k,v in summary['aba'].items():print(k,'B−meanA',v['comparisons']['intervalP95Ms'],'gate',v['p95Gate'],'regressions',v['criticalRegressions'])
