"""Reuse the exact Stage7 numeric canvas harness, adding ordinary-kill cue
measurements. Both source and entry independently hash-checked before probe.
No media output, screenshot, full HTML persistence or post-entry state injection."""
from pathlib import Path
import sys,hashlib
D=Path(__file__).resolve().parent;N=D.parents[1];H=N/'restore-git-ground-d1f15f9'/'shot-contact'/'shot-browser.py'
s=H.read_text();assert hashlib.sha256(s.encode()).hexdigest()=='cff586c427a5dc239d760fc7c262da8880eaa826fb7ae745505e549eaa723bfe'
candidate='--kill-candidate' in sys.argv
if candidate:sys.argv.remove('--kill-candidate')
a=s.index('expected={');b=s.index('actual_screen=sha(screen);actual_entry=sha(html)',a)
s=s[:a]+'''D=Path(__file__).resolve().parent
S7=N/'restore-git-ground-d1f15f9'
expected={'screenSHA256':'4c11269643c2c7ba2cf5cefc762f72925160bed9f7f5a9c681f8c265cc5e2173','rulesSHA256':'7537a8f6e987cffa7710d91b419e00c2a67ee67d83ffef019a06b5672eff7de9','entrySHA256':'167d0184ae4f6a294ee1b3a1ed7c3de0b789c425e65bf2f07766f5006907d519','hostSHA256':'4fce83a029913d0f824338d9fc5f769b606e49121b5670a50560d56d1aea41b2','nativeSHA256':'ed54f25576af07ec35a46275db41c72c14101bba7efe4b987411aaa5c14e7fa9'}
html,meta,out=runpy.run_path(str(S7/'assemble-ground-effects.py'))['build_sources'](BASE,C,S7,game=G,release=R)
assert all(meta[k]==v for k,v in expected.items()),meta
assert all(sha(out[k])==expected[k+'SHA256'] for k in ('screen','rules','host','native')) and sha(html)==expected['entrySHA256']
screen=out['screen'];original=screen
if KILL_CANDIDATE:
 screen=runpy.run_path(str(D/'r50-kill-feedback.py'))['adapt_screen'](screen,(D/'kill-feedback.js').read_text())
 html=html.replace(original,screen,1);original=screen
# B2 fixed shape assertions (not old baseline).
o.candidate=True
'''+s[b:]
def edit(a,b):
 global s
 assert s.count(a)==1,a[:80];s=s.replace(a,b,1)
edit("D=Path(__file__).resolve().parent;ROOT=D.parents[2];N=D.parents[1];", "D=Path(__file__).resolve().parent;ROOT=D.parents[2];N=D.parents[1];")
edit("fixtures=json.loads((D/'fixtures-v1.json').read_text())", "fixtures=json.loads((N/'ground-effects-stage7'/'shot-contact'/'fixtures-v1.json').read_text())")
edit("'kind':'source',**expected,'candidate':o.candidate", "'kind':'source',**expected,'candidate':KILL_CANDIDATE,'remoteCommit':'d1f15f99af820ed19853431bb246c32b18e7b860'")
edit("ui={page,clock,state:JSON.parse(JSON.stringify(s))}","ui={page,clock,activeShotTime:defenseClock.now(),state:JSON.parse(JSON.stringify(s))}")
edit("qaShotFrame={bodies:[],guns:[],flights:[],labels:[]};", "qaShotFrame={bodies:[],guns:[],flights:[],labels:[],killMarkers:[]};")
edit("['bodies','guns','flights']}|{'clock':q['ui']['clock']}", "['bodies','guns','flights','killMarkers']}|{'clock':q['ui']['clock'],'activeShotTime':q['ui']['activeShotTime']}")
edit("actualEffect:t>1,receipt:!!f.receipt,actualSource:f.actualSource??null", "actualEffect:t>1,receipt:!!f.receipt,actualSource:f.actualSource??null,target:f.target,at:f.at,duration:f.duration,selectedKillCue:!!f.killCue")
# Candidate module paints exactly one ellipse. Capture the actual shape and transform before its stroke.
if candidate:
 edit("html=html.replace(original,screen,1)\nHOOK=", """rep("  ctx.stroke();ctx.restore();","  ctx.stroke();window.qaShotFrame.killMarkers.push({actor:qaShotId.get(f.actor),slot:f.slot,target:f.target,rulePoint:f.receipt.worldPoint,arrival:f.at+f.duration,now,age,x,y,rx,ry,alpha:ctx.globalAlpha,width:ctx.lineWidth,center:qaShotPoint(ctx,x,y),stroke:ctx.strokeStyle});ctx.restore();")
html=html.replace(original,screen,1)
HOOK=""")
edit("res['pass']=not err", """res['killCueSamples']=sum(len(q['killMarkers']) for q in res['frames'])
  assert res['summary']['killedEffectNoBodySamples']>0,res['summary']
  if KILL_CANDIDATE:
   assert res['killCueSamples']>0
   for q in res['frames']:
    markers=q['killMarkers'];assert len(markers)<=1,markers
    for m in markers:
     d=next(v['detail'] for v in res['actualReceipt'] if v['actor']==m['actor'])
     f=next(v for v in q['flights'] if v['actor']==m['actor'] and v['slot']==m['slot'])
     assert d['shotKilled'] and m['slot'] in d['actualFireSlots'] and f['selectedKillCue']
     assert m['arrival']==f['at']+f['duration'] and m['target']==f['target'] and m['rulePoint']==d['worldPoint']
     assert 0<=m['age']<260 and 0<m['rx']<=12 and 0<m['ry']<=12*.38 and 0<m['alpha']<=.58 and 0<m['width']<=1.25, m
     assert math.hypot(m['x']-m['center']['x'],m['y']-m['center']['y'])<.0001
     assert not any(v['id']==m['actor'] for v in q['bodies']),m
  else: assert res['killCueSamples']==0
  res['pass']=not err""")
exec(compile(s,str(H),'exec'),{'__file__':str(__file__),'__name__':'__main__','KILL_CANDIDATE':candidate})
