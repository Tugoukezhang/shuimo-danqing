"""Fixed Stage9 actual view/secondary rail numeric regression. No product variant.
Executes the previously audited Stage9 fixture/projection/touch probe in memory.
No screenshots, raster reads/writes, full HTML files or network transfer.
"""
from pathlib import Path
import argparse,hashlib,sys,ast
D=Path(__file__).resolve().parent; N=D.parents[1]
P=argparse.ArgumentParser();P.add_argument('--log',required=True,type=Path);A=P.parse_args()
assert A.log.resolve().parent==D
prior=N/'readability-stage9/readability-audit/readability-probe.py'
assert hashlib.sha256(prior.read_bytes()).hexdigest()=='8b56c094c3474cb1853b7d6b07c28ee350e4bb2125762ec899bb74d363588513'
src=prior.read_text()
def edit(a,b):
 global src
 assert src.count(a)==1,(a[:160],src.count(a))
 src=src.replace(a,b,1)
edit("""S=N/'restore-git-causal-dfcf8d3'
html,meta,src=runpy.run_path(str(S/'assemble-causal-vfx.py'))['build_sources'](BASE,N/'restore-git-ui-8f2ad82',S,game=N/'restore-git-game-22c99c9',release=N/'restore-git-release-fbe67f5',ground=N/'restore-git-ground-d1f15f9')""",
     """S=N/'restore-git-readable-e263e12'
html,meta,src=runpy.run_path(str(S/'assemble-readability.py'))['build_sources'](BASE,N/'restore-git-ui-8f2ad82',S,game=N/'restore-git-game-22c99c9',release=N/'restore-git-release-fbe67f5',ground=N/'restore-git-ground-d1f15f9',causal=N/'restore-git-causal-dfcf8d3')""")
edit('cac63b638232446a222f5ea40df67808646115359d0267b98820f961fe5ff03b','3b47a2870a8de858092d2f02fe522ee06d57e7b4e13fa7f810c8d3b4024e22e0')
edit('888ecc169f4caa4a406e2321e9e57fb0ddebd382870059af20c6b839eae4bf88','3e6bc7f5fd9e1d506bf01c52732f0ac252c4bc0f7fd995a2c71192458350770a')
edit("""source=screen
if A.candidate:
 source=runpy.run_path(str(D/'map-status-adapter.py'))['adapt_screen'](screen,(D/'map-status.json').read_text())""",
     """source=screen
assert not A.candidate and sha(src['host'])==LOCK['hostSHA256'] and sha(src['native'])==LOCK['nativeSHA256']""")
edit(" mark='function mapLabel44(x,y,w,h,name,status){';",
     """ mark="panel(203,y-2,151,42,'rgba(33,49,39,.84)',9);";edit(mark,mark+"if(qaR.geom)qaR.geom.rail={paint:[203,y-2,151,42],hit:[203,y-2,151,44]};")
 mark='function mapLabel44(x,y,w,h,name,status,protectedStatus=false){';""")
# Prove real registered hit rectangles, no assumed visual rect. Compute true
# per-axis CSS scale from actual backing rounding and Canvas viewport.
edit("x['coverage']=area(geo)","""x['coverage']=area(geo)
    if geo['kind']=='district':
     rail=geo['rail'];rx,ry,rw,rh=rail['hit'];actual=x['ui']['buttons'][:3]
     assert len(actual)==3 and all(abs(v['y']-ry)<1e-7 and abs(v['h']-rh)<1e-7 for v in actual)
     assert actual[0]['x']==rx and abs(actual[-1]['x']+actual[-1]['w']-rx-rw)<1e-7
     assert all(abs(v['x']+v['w']-u['x'])<1e-7 for v,u in zip(actual,actual[1:]))
     factor=min(o['backing']['w']/360,o['backing']['h']/640)
     sx=factor*can['width']/o['backing']['w'];sy=factor*can['height']/o['backing']['h']
     x['actualRail']={'hit':actual,'cssSizes':[[v['w']*sx,v['h']*sy] for v in actual],'scale':[sx,sy],'paint':rail['paint']}
     assert min(min(q) for q in x['actualRail']['cssSizes'])>=28,('secondary target smaller than28CSS',x['actualRail'])
     if ui['view']['mode']=='fit':
      c=x['coverage'];assert c['worldUnionVisible']==1 and c['nodesIn']==c['nodesCount'] and c['stageUnion']==c['uncoveredUnion'],('fit incomplete/covered',c)
      assert abs(geo['z']-geo['zy'])<1e-8
     x['railWorldFraction']=round(x['coverage']['stageUnion']-x['coverage']['uncoveredUnion'],7)""")
edit("""  label('总图');x=sample('focus');assert x['ui']['page']=='district' and x['ui']['view']['mode']=='focus'
  label('全览');x=sample('fit');assert x['ui']['view']['mode']=='fit'""",
     """  label('总图');x=sample('focus');assert x['ui']['page']=='district' and x['ui']['view']['mode']=='focus' and any(v['text']=='厨房巡览' for v in x['texts'])
  start=x['ui']['view']['z'];rails=x['actualRail']['hit'];r=rails[0]
  tap(r['x']+1.5,r['y']+2,'real rail padded left minus')
  hit=o['touches'][-1]['hit'];assert hit and hit['rect']==[r[k] for k in ('x','y','w','h')] and q()['ui']['view']['z']<start
  r=rails[2];before=q()['ui']['view']['z'];tap(r['x']+r['w']-1.5,r['y']+r['h']-2,'real rail padded right plus')
  hit=o['touches'][-1]['hit'];assert hit and hit['rect']==[r[k] for k in ('x','y','w','h')] and q()['ui']['view']['z']>before and q()['ui']['view']['mode']=='focus'
  r=rails[1];tap(r['x']+r['w']-1.5,r['y']+r['h']/2,'real rail visual gap toggle')
  hit=o['touches'][-1]['hit'];assert hit and hit['rect']==[r[k] for k in ('x','y','w','h')]
  x=sample('fit');assert x['ui']['view']['mode']=='fit' and any(v['text']=='厨房总图' for v in x['texts'])
  assert x['geom']['z']<start
  label('聚焦');y=sample('focus return from fit');assert y['ui']['view']['mode']=='focus' and y['geom']['z']>x['geom']['z'] and y['selectedLandmarksVisible']
  label('全览');x=sample('fit again');assert x['ui']['view']['mode']=='fit'""")
edit("""  label('回己灶');x=q();assert x['ui']['page']=='workshop' and x['ui']['room']==x['ui']['player']==0
  r=x['geom']['rooms'][0];tap""",
     """  label('回己灶');x=sample('return own');assert x['ui']['page']=='workshop' and x['ui']['room']==x['ui']['player']==0 and x['selectedLandmarksVisible']
  before=x['ui']['rooms'];label('暂停');assert q()['ui']['paused']
  label('保存并返回标题');assert q()['ui']['page']=='title'
  label('继续守厨房');x=sample('title continue own');assert x['ui']['page']=='workshop' and x['ui']['room']==x['ui']['player']==0 and x['ui']['rooms']==before
  r=x['geom']['rooms'][0];tap""")
# Two representative topologies, both requested normal/extreme conditions.
edit("if A.width not in (None,w):continue","if (mapid,w) not in ((0,320),(18,390)) or A.width not in (None,w):continue")
ast.parse(src)
sys.argv=[str(prior),'--log',str(A.log.resolve())]
exec(compile(src,str(prior),'exec'),{'__name__':'__main__','__file__':str(D/'view-controls-probe.py')})
