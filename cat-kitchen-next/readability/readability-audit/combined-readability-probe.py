"""Exact combined Stage9 test-only wrapper.
Executes the existing audited runner in memory, preserving legal fixture,
actual native touch sequence and every assertion. No product/media writes.
"""
from pathlib import Path
import argparse,hashlib,re,sys,ast
D=Path(__file__).resolve().parent;N=D.parents[1]
p=argparse.ArgumentParser()
for k in ('stage9','log'):p.add_argument('--'+k,required=True,type=Path)
for k in ('screen-sha','entry-sha'):p.add_argument('--'+k,required=True)
for k,name in (('checkout','restore-git-ui-8f2ad82'),('game','restore-git-game-22c99c9'),('release','restore-git-release-fbe67f5'),('ground','restore-git-ground-d1f15f9'),('causal','restore-git-causal-dfcf8d3')):
    p.add_argument('--'+k,type=Path,default=N/name)
p.add_argument('--map',type=int,choices=[0,9,18]);p.add_argument('--width',type=int,choices=[320,390]);p.add_argument('--safe',choices=['none','extreme'])
a=p.parse_args()
assert all(re.fullmatch('[0-9a-f]{64}',v) for v in (a.screen_sha,a.entry_sha))
prior=D/'readability-probe.py'
assert hashlib.sha256(prior.read_bytes()).hexdigest()=='8b56c094c3474cb1853b7d6b07c28ee350e4bb2125762ec899bb74d363588513'
src=prior.read_text()
def edit(old,new):
    global src
    assert src.count(old)==1,(old[:160],src.count(old))
    src=src.replace(old,new,1)
# Lock all five outputs, since Stage9 only changes the screen/entry. Exact
# manifest and independent file hashes are checked by the official composer.
edit("""S=N/'restore-git-causal-dfcf8d3'
html,meta,src=runpy.run_path(str(S/'assemble-causal-vfx.py'))['build_sources'](BASE,N/'restore-git-ui-8f2ad82',S,game=N/'restore-git-game-22c99c9',release=N/'restore-git-release-fbe67f5',ground=N/'restore-git-ground-d1f15f9')""",
     """S=Path(%r)
html,meta,src=runpy.run_path(str(S/'assemble-readability.py'))['build_sources'](BASE,Path(%r),S,game=Path(%r),release=Path(%r),ground=Path(%r),causal=Path(%r))
"""%tuple(str(getattr(a,k).resolve())for k in ('stage9','checkout','game','release','ground','causal')))
edit('cac63b638232446a222f5ea40df67808646115359d0267b98820f961fe5ff03b',a.screen_sha)
edit('888ecc169f4caa4a406e2321e9e57fb0ddebd382870059af20c6b839eae4bf88',a.entry_sha)
# Existing runner's --candidate must never regenerate a single-module
# variant on top of combined product. All prior real fixture and touch logic
# remain. Probe actual new rail rect (not stale Stage8 hardcoded dimensions).
edit("source=screen\nif A.candidate:\n source=runpy.run_path(str(D/'map-status-adapter.py'))['adapt_screen'](screen,(D/'map-status.json').read_text())",
     "source=screen\nassert not A.candidate and sha(src['host'])==LOCK['hostSHA256'] and sha(src['native'])==LOCK['nativeSHA256']")
edit(" mark='function mapLabel44(x,y,w,h,name,status){';",
     """ mark="panel(r.left,r.top,r.right-r.left,r.bottom-r.top,'rgba(33,49,39,.9)',9);";edit(mark,mark+"if(qaR.geom)qaR.geom.rail={...r};")
 mark='function mapLabel44(x,y,w,h,name,status){';""")
# Actual safe rail geometry will be included in all district samples. Keep
# original geometry audit, but use the current rail dimensions rather than
# a Stage8-only constant. In combined fit we require no world clipping and
# record actual rail-covered area explicitly (not silently count as clear).
edit("if not (g['kind']=='district' and 203<=px<=354 and bot-45<=py<=bot-3):pv+=1",
     "if not (g['kind']=='district' and (lambda r:r['left']<=px<=r['right'] and r['top']<=py<=r['bottom'])(g['rail'])):pv+=1")
# Add stricter real Canvas status geometry and fit assertions. The previous
# source contains only the prototype's status metadata; preserve every sample.
edit("def run(br,mapid,w,safe):",'''def verifyStage9Sample(row,s):
 g=s.get('geom')
 if not g:return
 if g['kind']=='district':
  assert 'rail' in g,('actual combined rail missing',s['tag'])
  cv=s['coverage']
  s['railWorldAreaFraction']=round(cv['stageUnion']-cv['uncoveredUnion'],6)
  if s['ui']['view']['mode']=='fit':
   assert cv['worldUnionVisible']==1 and cv['nodesIn']==cv['nodesCount'],('fit geometry changed',cv)
   assert abs(g['z']-g['zy'])<1e-8,('fit not uniform aspect',g['z'],g['zy'])
 if s['tag']=='focus':
  assert s['selectedLandmarksVisible'],('selected room landmarks clipped',g['rooms'][s['ui']['room']])
  r=g['rail'];w=g['rooms'][s['ui']['room']]
  covered=[q for q in [w['gate'],w['chef'],*w['cells']] if r['left']<=q['x']<=r['right'] and r['top']<=q['y']<=r['bottom']]
  s['selectedLandmarksCoveredByRail']=covered
 s['mapStatusInk']=[]
 for ar in s['mapArgs']:
  l=max(5,ar['x']+4);r=min(355,ar['x']+ar['w']-4);top=max(g['top']+3,ar['y']-15);b=min(g['bottom']-4,ar['y']+ar['h']-3);width=r-l
  if width<47 or b-top<47:continue
  w=min(width,117);x=l+max(0,(width-w)/2);y=b-15
  matches=[v for v in s['texts'] if v['text']==ar['status'] and abs(v['baseline']-(b-3))<.7 and abs(v['ink'][0]-(x+4))<3]
  assert len(matches)==1,('measured map status absent or duplicate',ar,s['tag'])
  v=matches[0];scale=v['font']/v['fontSource'];dy=v['baseline']-(b-3)*scale;dx=180*(1-scale)
  X,Y,W,H=dx+x*scale,dy+y*scale,w*scale,15*scale
  ink=v['ink'];margins=[ink[0]-X,ink[1]-Y,X+W-ink[0]-ink[2],Y+H-ink[1]-ink[3]]
  css=v['font']*row['backing']['w']/360*row['canvas']['height']/row['backing']['h']
  s['mapStatusInk'].append({'text':v['text'],'rect':[x,y,w,15],'cssFont':css,'compression':v['compression'],'margins':margins})
  assert min(margins)>=-1e-4,('actual text ink outside unchanged plate',ar,v,margins)
  if s['ui']['view']['mode']=='fit':
   assert v['compression']==1 and v['fontSource']==12,('fit status typography regressed',v)
 if s['ui']['view']['mode']=='fit' and g['kind']=='district':
  assert len(s['mapStatusInk'])==4,('fit lost status texts',s['mapStatusInk'])

def run(br,mapid,w,safe):''')
edit("o['samples'].append(dict(tag=tag,**x));return x",
     "x['tag']=tag;verifyStage9Sample(o,x);o['samples'].append(x);return x")
# The original verify routine checks label hit, state and real retreat route.
# No fixture, expected touch or action assertion changed.
ast.parse(src)
sys.argv=[str(prior),'--log',str(a.log.resolve())]
for k in ('map','width','safe'):
    if getattr(a,k) is not None:sys.argv.extend(['--'+k,str(getattr(a,k))])
exec(compile(src,str(prior),'exec'),{'__name__':'__main__','__file__':str(prior)})
