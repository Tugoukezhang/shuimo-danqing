"""Exact combined Stage10 representative: one actual Orange quick route,
unchanged paw/skill/hurt/save assertion, no repeated 19-card or wardrobe sweep.
The prior runner/source and all five product components are hash-locked.
No production, image, media, or whole HTML file is modified."""
from pathlib import Path
import argparse,hashlib,re,json,sys,ast,math
D=Path(__file__).resolve().parent;N=D.parents[1]
P=argparse.ArgumentParser()
for k in ('stage10','log'):P.add_argument('--'+k,type=Path,required=True)
for k in ('screen-sha','entry-sha'):P.add_argument('--'+k,required=True)
for k,name in (('checkout','restore-git-ui-8f2ad82'),('game','restore-git-game-22c99c9'),('release','restore-git-release-fbe67f5'),('ground','restore-git-ground-d1f15f9'),('causal','restore-git-causal-dfcf8d3'),('readability','restore-git-readable-e263e12')):
 P.add_argument('--'+k,type=Path,default=N/name)
A=P.parse_args();assert all(re.fullmatch('[0-9a-f]{64}',k) for k in (A.screen_sha,A.entry_sha))
H=D/'quick-motion-browser.py';s=H.read_text()
assert hashlib.sha256(s.encode()).hexdigest()=='ba8a3d8dd81d724504ff107e5bb8d030a1374de1dd964997107bb06314c9a86d'
def edit(old,new):
 global s
 assert s.count(old)==1,(old[:120],s.count(old));s=s.replace(old,new,1)
edit("S=N/'restore-git-readable-e263e12'","S=Path(%r)"%str(A.stage10.resolve()))
edit("html,meta,out=runpy.run_path(str(S/'assemble-readability.py'))['build_sources'](BASE,N/'restore-git-ui-8f2ad82',S,game=N/'restore-git-game-22c99c9',release=N/'restore-git-release-fbe67f5',ground=N/'restore-git-ground-d1f15f9',causal=N/'restore-git-causal-dfcf8d3')",
     "html,meta,out=runpy.run_path(str(S/'assemble-stage10.py'))['build_sources'](BASE,Path(%r),S,game=Path(%r),release=Path(%r),ground=Path(%r),causal=Path(%r),readability=Path(%r))"%tuple(str(getattr(A,k).resolve()) for k in ('checkout','game','release','ground','causal','readability')))
edit('3b47a2870a8de858092d2f02fe522ee06d57e7b4e13fa7f810c8d3b4024e22e0',A.screen_sha)
edit('3e6bc7f5fd9e1d506bf01c52732f0ac252c4bc0f7fd995a2c71192458350770a',A.entry_sha)
edit("old=out['screen'];screen=runpy.run_path(str(D/'quick-motion-adapter.py'))['adapt_screen'](old,(D/'quick-motion.js').read_text()) if A.candidate else old",
     "old=out['screen'];screen=old;assert A.candidate and sha(screen)==EXPECTED['screenSHA256']")
edit("'fixedStage9':EXPECTED","'fixedStage10':EXPECTED")
# Single actual selected-card identity and preview instead of full historical
# 19-card loop. Same real Rules-created fixture and action path.
a=s.index('  seen=[]\n');b=s.index("  q=f();assert q['page']=='raid'",a)
s=s[:a]+"""  c=next(v for v in f()['cards'] if v['kind']=='橘猫');tap(c['x']+c['w']/2,c['y']+c['h']/2,'橘猫')
  q=f();preview=q['preview'];assert q['selected']==preview['kind']==c['kind'] and preview['index']==c['index']
  assert [v['kind'] for v in q['cards'] if v['selected']]==[c['kind']]
  actual=preview['draw'];key,src=expected_crop(c['kind'],2,actual);assert actual['key']==key and actual['source']==src
  assert any(abs(t['x']-c['x'])<.01 and abs(t['y']-c['y'])<.01 and t['w']==c['w'] and t['h']==c['h'] for t in q['targets'])
  r['cards'].append({**c,'actualPreview':preview,'selected':q['selected'],'cardPage':q['catPage']})
  label('独行');label('开始夜访')
"""+s[b:]
ast.parse(s)
sys.argv=[sys.argv[0],'--candidate','--width','320','--log',str(A.log)]
exec(compile(s,str(H),'exec'),{'__file__':str(H),'__name__':'__main__'})
# Compare exact committed state and actual draw against independent Stage10
# candidate. Only expired wall presentation age after reload is nondeterministic.
reference=D/'quick-after.jsonl'
assert hashlib.sha256(reference.read_bytes()).hexdigest()=='9957906a00ec3147cf630f0d7addc1eca066f6dc476a6954c59481672dcd23db'
ref=next(r for r in map(json.loads,reference.read_text().splitlines()) if r.get('viewport')==[320,568])
meta,row=map(json.loads,A.log.read_text().splitlines());assert row['pass'] and row['viewport']==[320,568] and len(row['cards'])==1
assert meta['screenSHA']==A.screen_sha and meta['entrySHA']==A.entry_sha
assert row['initial']['raid']==ref['initial']['raid'] and row['initial']['stateSHA']==ref['initial']['stateSHA']
assert row['pawRule']==ref['pawRule'] and row['skillRule']==ref['skillRule']
assert row['reload']['raid']==ref['reload']['raid'] and row['reload']['savedSHA']==ref['reload']['savedSHA'] and row['reload']['sameStore']
assert row['reload']['main']['draw']==ref['reload']['main']['draw'] and row['reload']['main']['age']>=480
for action in ('paw','skill'):
 assert len(row[action])==len(ref[action])==5
 for got,old in zip(row[action],ref[action]):
  assert all(got[k]==old[k] for k in ('kind','pose','rulePose','hitTurn','t'))
  assert got['draw']['key']==old['draw']['key'] and got['draw']['source']==old['draw']['source']
  assert got['draw']['alpha']==old['draw']['alpha']
  if got['age']==old['age']:assert got['draw']['rect']==old['draw']['rect']
  else:
   # A shortened picker route may shift the first observed rAF age, not the
   # product beat equation. Compare actual rect with its actual age formula.
   beat=math.sin(math.pi*min(1,max(0,got['age']/380)))
   assert math.isclose(got['x'],117-(14 if action=='paw' else 5)*beat,abs_tol=1e-8)
   assert math.isclose(got['y'],192+3*beat,abs_tol=1e-8)
print('EXACT COMBINED PASS:',row['trustedTouches'],'trusted actions, 1 selected card, 10 action draw samples, complete initial/paw/skill/save hashes equal; source crop and hurt preserved')
