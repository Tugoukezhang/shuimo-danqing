"""Exact combined Stage9 numeric night-controls regression. Prior true touch
route and all assertions reused; source overlay is never reapplied. No product,
image or full HTML writes. Default map9 includes the two severe safe-area sizes."""
from pathlib import Path
import argparse,hashlib,re,sys,ast
D=Path(__file__).resolve().parent;N=D.parents[1]
p=argparse.ArgumentParser()
for k in ('stage9','log'):p.add_argument('--'+k,required=True,type=Path)
for k in ('screen-sha','entry-sha'):p.add_argument('--'+k,required=True)
for k,name in (('checkout','restore-git-ui-8f2ad82'),('game','restore-git-game-22c99c9'),('release','restore-git-release-fbe67f5'),('ground','restore-git-ground-d1f15f9'),('causal','restore-git-causal-dfcf8d3')):
 p.add_argument('--'+k,type=Path,default=N/name)
p.add_argument('--map',type=int,choices=[0,9,18],default=9);p.add_argument('--width',type=int,choices=[320,390]);a=p.parse_args()
assert all(re.fullmatch('[0-9a-f]{64}',v) for v in (a.screen_sha,a.entry_sha))
H=D/'night-controls-browser.py';s=H.read_text()
assert hashlib.sha256(s.encode()).hexdigest()=='ab8537ad9f3b2fbd0069e75af85919b8bba80ebcd1c74c7bd283c1a295d743d9'
def edit(old,new):
 global s
 assert s.count(old)==1,(old[:120],s.count(old));s=s.replace(old,new,1)
edit("""S8=N/'restore-git-causal-dfcf8d3'
expected=""","""S8=Path(%r)
expected="""%str(a.stage9.resolve()))
edit("""html,meta,components=runpy.run_path(str(S8/'assemble-causal-vfx.py'))['build_sources'](B,C,S8,game=G,release=N/'restore-git-release-fbe67f5',ground=N/'restore-git-ground-d1f15f9')""",
     """html,meta,components=runpy.run_path(str(S8/'assemble-readability.py'))['build_sources'](B,Path(%r),S8,game=Path(%r),release=Path(%r),ground=Path(%r),causal=Path(%r))"""%tuple(str(getattr(a,k).resolve()) for k in ('checkout','game','release','ground','causal')))
edit('cac63b638232446a222f5ea40df67808646115359d0267b98820f961fe5ff03b',a.screen_sha)
edit('888ecc169f4caa4a406e2321e9e57fb0ddebd382870059af20c6b839eae4bf88',a.entry_sha)
edit("src=runpy.run_path(str(D/'night-controls-adapter.py'))['adapt_screen'](old,(D/'night-controls.js').read_text()) if A.candidate else old",
     "src=old;assert A.candidate and sha(src)==expected['screenSHA256'] # candidate assertions on exact combined source")
insert=s.index("exec(compile(s,str(H)")
# Retain actual text bounds and real rail targets in the final representative;
# this is diagnostic instrumentation, not a production edit.
extension=r'''
edit("  # Freeze the actual logical rule timeline during pause.", """  v=f();top=n()['clip'][1];hud=[q for q in v['labels'] if q['y']<=top+.2]
  out['hudLabels']=hud;out['actualRailHits']=v['targets'][:3];assert all(q['h']==44 for q in out['actualRailHits'])
  wanted=[q for q in hud if q['t'].startswith('掘地猫 ·') or q['t'] in [str(n()['hp'])+'/'+str(json.loads(v['raw'])['maxHp']),str(n()['food'])+'/1'] or q['t'].endswith('秒')]
  assert len(wanted)==4 and wanted[0]['font'] in ('700 17px sans-serif','bold 17px sans-serif') and all(q['font'] in ('700 14px sans-serif','bold 14px sans-serif') for q in wanted[1:]),wanted
  rr=lambda q:[q['x']-q['w']/2,q['top'],q['w'],q['bottom']-q['top']]
  for i,q in enumerate(wanted):
   r=rr(q);assert r[0]>=-.1 and r[0]+r[2]<=360.1 and r[1]>=-.1 and r[1]+r[3]<=top+.2
   assert all(overlap(r,rr(other))<.01 for other in wanted[i+1:])
   assert all(overlap(r,[c['x'],c['y'],c['w'],c['h']])<.01 for c in out['liveFit']['controls'] if c.get('kind')=='nightAction' and c['y']<top)
  out['hudStatusLabels']=wanted
  # Freeze the actual logical rule timeline during pause.""")
'''
s=s[:insert]+extension+s[insert:]
ast.parse(s)
sys.argv=[sys.argv[0],'--candidate','--log',str(a.log),'--map',str(a.map)]+(['--width',str(a.width)] if a.width else [])
exec(compile(s,str(H),'exec'),{'__file__':str(H),'__name__':'__main__'})
