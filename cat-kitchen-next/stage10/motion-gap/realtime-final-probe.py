"""Exact fixed Stage10 severe 390×844 realtime map9 retained regression.
The unchanged prior Stage9 route is replayed before a bounded new-session
dodge/disabled-tap check, preserving comparable rule hashes/reward. Only
numerical text, no product/media/persisted complete H5 or state injection."""
from pathlib import Path
import hashlib,sys,ast,re,json
D=Path(__file__).resolve().parent;N=D.parents[1];P=N/'readability-stage9/night-controls';H=P/'night-controls-browser.py'
s=H.read_text();assert hashlib.sha256(s.encode()).hexdigest()=='ab8537ad9f3b2fbd0069e75af85919b8bba80ebcd1c74c7bd283c1a295d743d9'
import argparse
p=argparse.ArgumentParser();p.add_argument('--log',type=Path,required=True);a=p.parse_args()
stage=N/'restore-git-stage10-d6ddd4d';assert (stage/'assemble-stage10.py').is_file()
screenSHA='75e192607a29e953570ecad333a9190b51198891e5beb634abe1eada147fc897'
entrySHA='f45888803818722096dc8c1c2448a355921f687db8c328ce05803ea94dc62981'
def edit(old,new):
 global s
 assert s.count(old)==1,(old[:120],s.count(old));s=s.replace(old,new,1)
edit("S8=N/'restore-git-causal-dfcf8d3'","S8=Path(%r)"%str(stage.resolve()))
edit("html,meta,components=runpy.run_path(str(S8/'assemble-causal-vfx.py'))['build_sources'](B,C,S8,game=G,release=N/'restore-git-release-fbe67f5',ground=N/'restore-git-ground-d1f15f9')",
     "html,meta,components=runpy.run_path(str(S8/'assemble-stage10.py'))['build_sources'](B,C,S8,game=G,release=N/'restore-git-release-fbe67f5',ground=N/'restore-git-ground-d1f15f9',causal=N/'restore-git-causal-dfcf8d3',readability=N/'restore-git-readable-e263e12')")
edit('cac63b638232446a222f5ea40df67808646115359d0267b98820f961fe5ff03b',screenSHA)
edit('888ecc169f4caa4a406e2321e9e57fb0ddebd382870059af20c6b839eae4bf88',entrySHA)
edit("src=runpy.run_path(str(D/'night-controls-adapter.py'))['adapt_screen'](old,(D/'night-controls.js').read_text()) if A.candidate else old",
     "src=old;assert A.candidate and sha(src)==expected['screenSHA256']")
edit("sub('  const nav=buttons.splice(start);',", "sub('  const nav=buttons.splice(start);buttons.unshift(...KitchenCameraTouch.railTargets(nav,203,y-2,354,bottom-1));',")
edit("const nav=buttons.splice(start);')", "const nav=buttons.splice(start);buttons.unshift(...KitchenCameraTouch.railTargets(nav,203,y-2,354,bottom-1));')")
# Actual retained HUD checks as in the accepted Stage9 combined probe.
i=s.index("exec(compile(s,str(H)")
extra=r'''
edit("  # Freeze the actual logical rule timeline during pause.", """  v=f();top=n()['clip'][1];hud=[q for q in v['labels'] if q['y']<=top+.2]
  out['hudLabels']=hud;out['actualRailHits']=v['targets'][:3];assert all(q['h']==44 for q in out['actualRailHits'])
  wanted=[q for q in hud if q['t'].startswith('掘地猫 ·') or q['t'] in [str(n()['hp'])+'/'+str(json.loads(v['raw'])['maxHp']),str(n()['food'])+'/1'] or q['t'].endswith('秒')]
  assert len(wanted)==4 and wanted[0]['font'] in ('700 17px sans-serif','bold 17px sans-serif') and all(q['font'] in ('700 14px sans-serif','bold 14px sans-serif') for q in wanted[1:]),wanted
  rr=lambda q:[q['x']-q['w']/2,q['top'],q['w'],q['bottom']-q['top']]
  for j,q in enumerate(wanted):
   r=rr(q);assert r[0]>=-.1 and r[0]+r[2]<=360.1 and r[1]>=-.1 and r[1]+r[3]<=top+.2
   assert all(overlap(r,rr(other))<.01 for other in wanted[j+1:])
   assert all(overlap(r,[c['x'],c['y'],c['w'],c['h']])<.01 for c in out['liveFit']['controls'] if c.get('kind')=='nightAction' and c['y']<top)
  out['hudStatusLabels']=wanted
  # Freeze the actual logical rule timeline during pause.""")
edit("  live=[m for m in out['retreat'] if m['result']=='live']", """  # Preserve the exact full comparison route above; use a fresh lawful
  # second night only for real dodge and disabled-control checks.
  out['retainedActions']=len(out['actions'])
  label('实时潜入');label('掘地猫',first=True);label('新手 · 1份');label('开始潜入')
  dodge0=json.loads(f()['raw']);assert dodge0['result']=='live' and dodge0['dodgeCd']==0
  label('侧步避弹');dodge1=json.loads(f()['raw']);assert dodge1['dodgeCd']>0 and dodge1['side']!=dodge0.get('side')
  label('侧步冷却');dodge2=json.loads(f()['raw']);assert 0<dodge2['dodgeCd']<=dodge1['dodgeCd'] and dodge2['side']==dodge1['side']
  assert all(dodge0[k]==dodge1[k]==dodge2[k] for k in ['goal','at','next','food','hp'])
  out['dodgeActual']={'before':dodge0['dodgeCd'],'after':dodge1['dodgeCd'],'disabledAfter':dodge2['dodgeCd'],'side':dodge1['side'],'goalUnchanged':True,'hp':dodge2['hp'],'food':dodge2['food'],'newSession':True}
  live=[m for m in out['retreat'] if m['result']=='live']""")
'''
s=s[:i]+extra+s[i:]
ast.parse(s)
sys.argv=[sys.argv[0],'--candidate','--width','390','--map','9','--log',str(a.log)]
exec(compile(s,str(H),'exec'),{'__file__':str(__file__),'__name__':'__main__'})
ref=P/'combined-night-severe-map9.jsonl';assert hashlib.sha256(ref.read_bytes()).hexdigest()=='cc8a3a87940bae490378b168701aae54efc3419dda486bbcb0c4d2d867cac438'
old=next(q for q in map(json.loads,ref.read_text().splitlines()) if q.get('viewport')==[390,844] and q.get('map')==9)
meta,cur=map(json.loads,a.log.read_text().splitlines());assert cur['pass'] and cur['retainedActions']==old['trustedTouches']==24
assert meta['actualScreen']==screenSHA and meta['actualEntry']==entrySHA and cur['trustedTouches']==30
for k in ('liveInitial','liveFit'):assert cur[k]['stateSHA']==old[k]['stateSHA']
assert cur['quickActual']['afterHide']==old['quickActual']['afterHide'] and cur['winRecord']==old['winRecord']
assert [q['rawSHA'] for q in cur['samples']]==[q['rawSHA'] for q in old['samples']]
assert [q['rawSHA'] for q in cur['retreat']]==[q['rawSHA'] for q in old['retreat']]
assert cur['samples'][0]['roomCoverage']==old['samples'][0]['roomCoverage'] and cur['samples'][3]['roomCoverage']==old['samples'][3]['roomCoverage']
assert cur['maxBodyRail']==cur['railFootFrames']==cur['railExitFrames']==cur['maxGateToast']==cur['toastExitFrames']==0
assert cur['hudStatusLabels']==old['hudStatusLabels'] and cur['actualRailHits']==old['actualRailHits']
print('EXACT STAGE10 REALTIME PASS:',cur['trustedTouches'],'trusted, 24 retained actions + 6 dodge checks; 6 sample +',len(cur['retreat']),'retreat raw hashes and reward exact; separate fresh dodge/disabled checks',cur['dodgeActual'])
