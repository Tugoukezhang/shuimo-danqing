"""Exact combined Stage11 manual net/chill representative at 320×568.
Reuse the previously verified genuine legal fixture and native-touch route;
no new source overlay or repeated two-width sweep. All product components
hash-locked; only numeric test observations, no media/full HTML persistence."""
from pathlib import Path
import argparse,hashlib,re,sys,json,ast,math
D=Path(__file__).resolve().parent;N=D.parents[1];H=D/'control-browser.py'
s=H.read_text();assert hashlib.sha256(s.encode()).hexdigest()=='a09a0fc211acb8889d4b47d8cfd8b4b7caa5b34683b1b9db1205d8003cce146d'
P=argparse.ArgumentParser()
for k in ('stage11','log'):P.add_argument('--'+k,type=Path,required=True)
for k in ('screen-sha','rules-sha','entry-sha'):P.add_argument('--'+k,required=True)
for k,name in (('checkout','restore-git-ui-8f2ad82'),('game','restore-git-game-22c99c9'),('release','restore-git-release-fbe67f5'),('ground','restore-git-ground-d1f15f9'),('causal','restore-git-causal-dfcf8d3'),('readability','restore-git-readable-e263e12'),('stage10','restore-git-stage10-d6ddd4d')):
 P.add_argument('--'+k,type=Path,default=N/name)
A=P.parse_args()
assert all(re.fullmatch('[0-9a-f]{64}',v) for v in (A.screen_sha,A.rules_sha,A.entry_sha))
def edit(old,new):
 global s
 assert s.count(old)==1,(old[:120],s.count(old));s=s.replace(old,new,1)
edit("S=N/'restore-git-stage10-d6ddd4d'","S=Path(%r)"%str(A.stage11.resolve()))
edit("html,meta,out=runpy.run_path(str(S/'assemble-stage10.py'))['build_sources'](BASE,N/'restore-git-ui-8f2ad82',S,game=N/'restore-git-game-22c99c9',release=N/'restore-git-release-fbe67f5',ground=N/'restore-git-ground-d1f15f9',causal=N/'restore-git-causal-dfcf8d3',readability=N/'restore-git-readable-e263e12')",
     "html,meta,out=runpy.run_path(str(S/'assemble-stage11.py'))['build_sources'](BASE,Path(%r),S,game=Path(%r),release=Path(%r),ground=Path(%r),causal=Path(%r),readability=Path(%r),stage10=Path(%r))"%tuple(str(getattr(A,k).resolve()) for k in ('checkout','game','release','ground','causal','readability','stage10')))
edit('75e192607a29e953570ecad333a9190b51198891e5beb634abe1eada147fc897',A.screen_sha)
edit('8e91bde3ddbf76029493b14f2ae2b2e43501c01295b762400313e3a6fe25a941',A.rules_sha)
edit('f45888803818722096dc8c1c2448a355921f687db8c328ce05803ea94dc62981',A.entry_sha)
edit("old=out['screen'];screen=runpy.run_path(str(D/'control-adapter.py'))['adapt_screen'](old,(D/'control-visual.js').read_text()) if A.candidate else old",
     "old=out['screen'];screen=old;assert A.candidate and sha(screen)==expected['screenSHA256']")
ast.parse(s)
sys.argv=[sys.argv[0],'--candidate','--width','320','--log',str(A.log)]
exec(compile(s,str(H),'exec'),{'__file__':str(H),'__name__':'__main__'})
# Verify against the independent Stage11 actual route, not just the model.
reference=D/'control-after.jsonl'
assert hashlib.sha256(reference.read_bytes()).hexdigest()=='71b99d48ac28670335c8371d17723dc20f1bd1ee66b5d6072da737900179e300'
before=list(map(json.loads,reference.read_text().splitlines()))
base=next(v for v in before[1:] if v['width']==320);meta,row=map(json.loads,A.log.read_text().splitlines())
assert meta['screen']==A.screen_sha and meta['entry']==A.entry_sha and meta['expected']['rulesSHA256']==A.rules_sha
assert meta['fixture']==before[0]['fixture'] and row['pass'] and row['trustedTouches']==base['trustedTouches']==10
assert row['savedSHA']==base['savedSHA']
assert len(row['events'])==len(base['events'])==2
for x,y in zip(row['events'],base['events']):
 assert all(x[k]==y[k] for k in ('name','room','ok','beforeSHA','afterSHA'))
assert len(row['samples'])==len(base['samples'])==10
for x,y in zip(row['samples'],base['samples']):
 assert x['tag']==y['tag'] and x['stateSHA']==y['stateSHA'] and x['frost']==y['frost']
 assert len(x['netCues'])==len(y['netCues']) and len(x['repairs'])==len(y['repairs'])
 for a,b in zip(x['netCues'],y['netCues']):
  assert all(a[k]==b[k] for k in ('id','root','rect','stroke','segments'))
  assert a['actual']['path']==b['actual']['path'] and a['actual']['color']==b['actual']['color']
 for a,b in zip(x['repairs'],y['repairs']):
  assert all(a[k]==b[k] for k in ('stage','target','room','point','source','receipts'))
 # Source/crop identity retained; sample phase may vary by a rAF, but exact
 # same target's authored hurt/ground pose must remain the same.
 xx={v['id']:v for v in x['bodies']};yy={v['id']:v for v in y['bodies']};assert xx.keys()==yy.keys()
 for actor in xx:
  if not xx[actor]['walk']:
   assert all(xx[actor][k]==yy[actor][k] for k in ('pose','key','source','root','hp','dig','stun'))
print('EXACT STAGE11 CONTROL PASS:',row['trustedTouches'],'trusted touches; 2 exact operations, 10 exact states, save equal, all frost/repair/net cue identities preserved; no duplicate trace')
