"""Narrow actual 320 severe safe-area HUD text and save/reload check.
Independent probe reuse, no product/media edits."""
from pathlib import Path
import hashlib,sys
D=Path(__file__).resolve().parent;H=D/'night-controls-browser.py';s=H.read_text()
assert hashlib.sha256(s.encode()).hexdigest()=='ab8537ad9f3b2fbd0069e75af85919b8bba80ebcd1c74c7bd283c1a295d743d9'
a=s.index("exec(compile(s,str(H)")
addition=r'''
edit("  # Freeze the actual logical rule timeline during pause.", """  # Actual text ink bounds and font size in header, not just button rectangles.
  v=f();top=n()['clip'][1];hud=[q for q in v['labels'] if q['y']<=top+.2]
  out['hudLabels']=hud;out['actualRailHits']=v['targets'][:3];assert all(q['h']==44 for q in out['actualRailHits']),out['actualRailHits']
  wanted=[q for q in hud if q['t'].startswith('掘地猫 ·') or q['t'] in [str(n()['hp'])+'/'+str(json.loads(v['raw'])['maxHp']),str(n()['food'])+'/1'] or q['t'].endswith('秒')]
  assert len(wanted)==4,wanted
  assert wanted[0]['font'] in ('700 17px sans-serif','bold 17px sans-serif') and all(q['font'] in ('700 14px sans-serif','bold 14px sans-serif') for q in wanted[1:]),wanted
  for q in wanted:
   rect=[q['x']-q['w']/2,q['top'],q['w'],q['bottom']-q['top']]
   assert rect[0]>=-.1 and rect[0]+rect[2]<=360.1 and rect[1]>=-.1 and rect[1]+rect[3]<=top+.2,(q,rect)
   for c in [c for c in out['liveFit']['controls'] if c.get('kind')=='nightAction' and c['y']<top]:
    assert overlap(rect,[c['x'],c['y'],c['w'],c['h']])<.01,(q,c)
  for i,q in enumerate(wanted):
   a=[q['x']-q['w']/2,q['top'],q['w'],q['bottom']-q['top']]
   for v in wanted[i+1:]:
    b=[v['x']-v['w']/2,v['top'],v['w'],v['bottom']-v['top']];assert overlap(a,b)<.01,(q,v)
  out['hudStatusLabels']=wanted
  # Freeze the actual logical rule timeline during pause.""")
edit("  if '全览' in names():label('全览')\n  # Nearest non-ice room", """  if '全览' in names():label('全览')
  dodge0=json.loads(f()['raw']);label('侧步避弹');dodge1=json.loads(f()['raw']);assert dodge1['dodgeCd']>0 and dodge1['side']!=dodge0.get('side')
  label('侧步冷却');dodge2=json.loads(f()['raw']);assert 0<dodge2['dodgeCd']<=dodge1['dodgeCd'] and dodge2['side']==dodge1['side'] and dodge2['goal']==dodge1['goal']
  out['dodgeActual']={'before':dodge0['dodgeCd'],'after':dodge1['dodgeCd'],'disabledAfter':dodge2['dodgeCd'],'goalUnchanged':True,'side':dodge1['side']}
  # Nearest non-ice room""")
edit("  snap('real pantry pickup');label('返回出口',ms=16);", """  snap('real pantry pickup')
  # Pause and save the real picked-up state, then refresh the same page and
  # return via title; no injection or rule-time advance during the reload.
  label('暂停');paused=f();assert paused['night']['paused'];saved=p.evaluate("localStorage.getItem('kitchen-room-v1')");savedState=json.loads(saved)
  assert savedState['night']==json.loads(paused['raw'])
  label('保存并离开');assert f()['page']=='nightHub';assert p.evaluate("localStorage.getItem('kitchen-room-v1')")==saved
  preReloadTouches=sum(t['trusted'] and t['kind']=='touch' for t in p.evaluate('qaTouch'))
  p.reload(wait_until='domcontentloaded');p.wait_for_function("Object.values(assets).every(a=>a.naturalWidth)",timeout=20000)
  p.clock.install(time=origin);p.clock.pause_at(origin+timedelta(seconds=1));tick(100)
  assert p.evaluate("localStorage.getItem('kitchen-room-v1')")==saved and f()['page']=='title'
  label('猫咪夜访');label('实时潜入')
  resumed=n();assert resumed['food']==paused['night']['food'] and resumed['hp']==paused['night']['hp'] and resumed['goal']==paused['night']['goal']
  assert f()['rule']['record']==savedState['record']
  out['reload']={'savedSHA':sha(saved),'persistedNightSHA':sha(paused['raw']),'savedAfterReloadSHA':sha(p.evaluate("localStorage.getItem('kitchen-room-v1')")),'food':resumed['food'],'hp':resumed['hp'],'goal':resumed['goal'],'recordEqual':True,'preReloadTrustedTouches':preReloadTouches}
  label('返回出口',ms=16);""")
edit("out['trustedTouches']=sum(t['trusted'] and t['kind']=='touch' for t in p.evaluate('qaTouch'));","out['trustedTouches']=preReloadTouches+sum(t['trusted'] and t['kind']=='touch' for t in p.evaluate('qaTouch'));")
'''
s=s[:a]+addition+s[a:]
sys.argv.extend(['--width','320','--map','9'])
exec(compile(s,str(H),'exec'),{'__file__':str(H),'__name__':'__main__'})
