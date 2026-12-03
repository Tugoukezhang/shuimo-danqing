"""Stage6 night lifecycle: exact Stage4 shipped sources, no state injection,
real Chromium pointer-touch on canvas labels/room geometry. Virtual-clock
acceleration (not performance/hardware evidence). No screen or media output.
"""
from pathlib import Path
import argparse,hashlib,json,runpy,sys,traceback
sys.dont_write_bytecode=True
from playwright.sync_api import sync_playwright
P=argparse.ArgumentParser();P.add_argument('--log',required=True,type=Path);P.add_argument('--width',type=int,choices=[320,390]);P.add_argument('--case',choices=['skill-gate','skill-heal','quick-soup']);P.add_argument('--candidate',action='store_true');o=P.parse_args()
D=Path(__file__).resolve().parent;ROOT=D.parents[2];BASE=ROOT/'R50-restored-clean';NEXT=D.parents[1];CHECK=NEXT/'restore-git-ui-8f2ad82';G=NEXT/'restore-git-game-22c99c9'
sha=lambda s:hashlib.sha256(s if isinstance(s,bytes) else s.encode()).hexdigest()
expected={'screenSHA256':'7cee8b97974abf0dd0cbe8860ad717c090483c688ba29a4fd380e1e0feacd3bd','rulesSHA256':'7537a8f6e987cffa7710d91b419e00c2a67ee67d83ffef019a06b5672eff7de9','entrySHA256':'8b90c281626eb13c356b8fe900c8aec272e1e6a45588e47420518321fcd1f639','hostSHA256':'70d902fdb745b0a5f9c6cdb092fca52fe9e0f4ef49479030eb92c3bcef203fe8','nativeSHA256':'85e25247a37aec1f8192cada95454fbfa60b1cf58ac8bcedd0dd4c235812e881'}
html,meta,out=runpy.run_path(str(G/'assemble-game.py'))['build_sources'](BASE,CHECK,G)
assert all(meta[k]==v for k,v in expected.items()),meta
screen=out['screen'];original=screen
if o.candidate:
 bridge=runpy.run_path(str(D/'night-skill-bridge.py'));screen=bridge['adapt_screen'](screen,(D/'night-skill-reason.js').read_text());html=html.replace(original,screen,1);original=screen
actual_screen=sha(screen);actual_entry=sha(html)
def replace(a,b):
 global screen
 assert screen.count(a)==1,('probe',a[:80]);screen=screen.replace(a,b,1)
replace('const camera=nightCamera(n,focus,p,height),{sx,sy,ox,oy,scale,project}=camera;', '''const camera=nightCamera(n,focus,p,height),{sx,sy,ox,oy,scale,project}=camera;
 qaNightFrame.geo={p:project(p),rooms:worlds.map((w,i)=>({center:project({x:w.x+w.w/2,y:w.y+w.h/2}),gate:project(w.gate),snack:project(activeLayout.nodes[7+i])}))};''')
replace('g.restore();env.frame(draw);', 'window.qaNightState={page,state:JSON.parse(JSON.stringify(s)),paused:nightPaused,until:s.raid&&R.raidSprayIn(s.raid)};g.restore();env.frame(draw);')
html=html.replace(original,screen,1)
HOOK=r"""(()=>{const C=CanvasRenderingContext2D.prototype,F=C.fillRect,T=C.fillText,main=g=>g.canvas===document.querySelector('canvas');window.qaNightFrame={labels:[]};window.qaNightState=null;window.qaTouches=[];window.qaWrites=0;C.fillRect=function(x,y,w,h){if(main(this)&&x===0&&y===0&&w===this.canvas.width&&h===this.canvas.height)qaNightFrame={labels:[]};return F.call(this,x,y,w,h)};C.fillText=function(txt,x,y,...args){if(main(this)){const m=this.getTransform(),k=360/this.canvas.width,px=(m.a*x+m.c*y+m.e)*k,py=(m.b*x+m.d*y+m.f)*k,n=Math.min(this.measureText(String(txt)).width,args[0]??Infinity)*Math.abs(m.a)*k,cx=px+(this.textAlign==='center'?0:['right','end'].includes(this.textAlign)?-n/2:n/2);qaNightFrame.labels.push({t:String(txt),x:cx,y:py});}return T.call(this,txt,x,y,...args)};document.addEventListener('pointerup',e=>qaTouches.push({trusted:e.isTrusted,type:e.pointerType}),true);const orig=Storage.prototype.setItem;Storage.prototype.setItem=function(k,v){if(k==='kitchen-room-v1')qaWrites++;return orig.call(this,k,v)};})()"""
URL='http://stage6-night-lifecycle.invalid/play.html';CHROME=ROOT/'R49-browser-test/chrome-headless-shell-linux64/chrome-headless-shell';KEY='kitchen-room-v1'
def run(br,w,h,case):
 ctx=br.new_context(viewport={'width':w,'height':h},device_scale_factor=2,has_touch=True);ctx.route('**/*',lambda r:r.fulfill(status=200,content_type='text/html;charset=utf-8',body=html) if r.request.url==URL else r.abort());ctx.add_init_script(HOOK)
 pg=ctx.new_page();err=[];pg.on('pageerror',lambda e:err.append(str(e)));res={'case':case,'viewport':[w,h],'trueFresh':True,'stateInjection':False,'steps':[],'actions':[],'errors':err,'pass':False}
 def frame():return pg.evaluate('qaNightFrame')
 def st():return pg.evaluate('qaNightState')
 def s():return st()['state']
 def a():return s()['raid']
 def n():return s()['night']
 def raw():return pg.evaluate('localStorage.getItem("kitchen-room-v1")')
 def saved():return json.loads(raw()) if raw() else None
 def names():return [x['t'] for x in frame()['labels']]
 def tick(ms):pg.clock.run_for(ms)
 def boot(reload=False):
  if reload:pg.reload(wait_until='domcontentloaded')
  else:pg.goto(URL,wait_until='domcontentloaded')
  pg.wait_for_function('Object.values(assets).every(v=>v.naturalWidth)',timeout=25000);pg.clock.install();pg.clock.pause_at(pg.evaluate('Date.now()/1000')+.25);tick(70)
 def tap(x,y,label,ms=34):
  box=pg.locator('canvas').bounding_box();k=box['width']/360;pg.touchscreen.tap(box['x']+x*k,box['y']+y*k);tick(ms);seen=pg.evaluate('qaTouches.at(-1)');assert seen=={'trusted':True,'type':'touch'},seen;res['actions'].append({'label':label,'x':x,'y':y,'touch':seen})
 def click(t,exact=True,ms=38,first=False):
  q=[x for x in frame()['labels'] if x['t']==t or (not exact and t in x['t'])];assert q,('missing actual label',t,names());p=q[0] if first else q[-1];tap(p['x'],p['y']-4,t,ms)
 def note(tag,**kw):
  q=s();r=raw();n0=q.get('night');a0=q.get('raid');res['steps'].append({'tag':tag,'page':st()['page'],'rawSHA':sha(r) if r is not None else None,'labels':names(),'record':q['record'],'raid':a0,'night':n0 and {k:n0.get(k) for k in ('time','hp','food','result','finishReason','goal','at','next','cd','dodgeCd','seed','tier')},**kw})
 def hub(mode=None):
  click('猫咪夜访')
  if mode:click(mode)
 def pick(kind,mode,partner=None,tier='新手 · 1份'):
  hub(mode)
  for _ in range(3):
   if kind in names():break
   click('下页')
  click(kind,first=True)
  if partner:click(partner)
  if mode=='实时潜入':click(tier);click('开始潜入')
  else:click('开始夜访')
 def quick_action(label,expected=True,exact=True):
  old=a();click(label,exact=exact);new=a();assert new['t']==old['t']+(1 if expected else 0),(label,old,new)
  if not expected:assert new==old
  assert saved()['raid']==new
  note('quick action',tap=label,expected=expected)
  return new
 def finish_quick(policyWin):
  for k in range(13):
   old=a()
   if old['result']!='live':break
   until=st()['until']
   if policyWin and until>1 and not old['cooldown']:quick_action('隔门取食')
   else:quick_action('贴墙躲藏')
  q=a();assert q['result']==('won' if policyWin else 'lost'),q
  note('quick terminal')
  assert saved()['raid']==q and not s()['record'].get('nightWins',0) and not s()['record'].get('nightSnacks',0)
  click('回到标题');prev=saved();boot(True);assert saved()==prev;hub('十二回合');assert st()['page']=='raidPick' and a()==q;note('quick terminal reload: new picker, old result unchanged')
 def night_wait_until(predicate,limit=650):
  for _ in range(limit):
   q=n()
   if predicate(q):return q
   tick(25)
  return n()
 try:
  boot();assert raw() is None;note('true fresh title')
  if case=='skill-gate':
   pick('橘猫','实时潜入');assert n()['at']==n()['next']==0;note('initial exit: skill reason');old=n()
   if o.candidate:assert '靠近门口' in names(),names()
   else:assert '技能' in names()
   click('破闩',ms=19);q=n();assert q['cd']==0 and [r['door'] for r in q['rooms']]==[r['door'] for r in old['rooms']];note('actual invalid gate skill touch')
   if not o.candidate:assert any('技能需要合适位置或目标' in t for t in names()),names()
   if '全览' in names():click('全览')
   center=frame()['geo']['rooms'][0]['center'];tap(center['x'],center['y'],'actual target room0')
   q=night_wait_until(lambda q:q['at']==3 and q['next']==3 and q['rooms'][0]['door']>0);assert q['at']==q['next']==3 and q['rooms'][0]['door']>0
   note('actual valid at gate');assert '技能' in names() and '靠近门口' not in names()
   click('破闩',ms=19);q2=n();assert q2['cd']>0 and q2['rooms'][0]['door']<=max(0,q['rooms'][0]['door']-47);note('actual gate skill committed and cooldown')
   before=q2;click('技能冷却',ms=19);assert n()['cd']<=before['cd'];note('actual disabled cooldown touch')
  elif case=='skill-heal':
   pick('尝汤猫','实时潜入');q=n();assert q['hp']==q['maxHp'];note('actual full HP: skill reason');
   if o.candidate:assert '体力已满' in names()
   else:assert '技能' in names()
   click('尝汤疗伤',ms=19);assert n()['hp']==q['hp'] and n()['cd']==0;note('actual full HP heal touch')
   if not o.candidate:assert any('技能需要合适位置或目标' in t for t in names()),names()
  else:
   pick('尝汤猫','十二回合');assert a()['food']==0 and a()['hp']==5;note('quick soup ready full HP zero food')
   quick_action('舀汤 · +1份' if o.candidate else '舀汤或疗伤');assert a()['food']==1 and a()['cooldown']==2
   while a()['cooldown'] or a()['hp']==5:
    assert a()['t']<9
    if st()['until']==1:quick_action('拍击门闩')
    else:quick_action('贴墙躲藏')
   while st()['until']==1:quick_action('贴墙躲藏')
   before=a();assert before['food']>0 and before['hp']<5 and before['cooldown']==0;note('quick soup ready wounded with food')
   expected='耗1份 · 回'+str(min(3,5-before['hp']))+'体力'
   q=quick_action(expected if o.candidate else '舀汤或疗伤');assert q['food']==before['food']-1 and q['hp']==min(5,before['hp']+3);note('actual committed soup cost and healing')
  res['pass']=not err
 except Exception as e:
  res.update(error=str(e)[:1500],traceback=traceback.format_exc()[-2600:]);
  try:note('failure')
  except Exception:pass
 finally:ctx.close()
 return res
log=o.log.resolve();assert log.parent==D and log.suffix=='.jsonl'
with log.open('x',encoding='utf8') as f:
 def emit(q):f.write(json.dumps(q,ensure_ascii=False)+'\n');f.flush();print(json.dumps({k:v for k,v in q.items() if k not in ('steps','actions','traceback')},ensure_ascii=False)[:1800],flush=True)
 emit({'kind':'source',**expected,'candidate':o.candidate,'actualScreenSHA':actual_screen,'actualEntrySHA':actual_entry,'instrumentation':'observation only state/labels/geometry; actual H5 native touch; virtual clock; no screenshot or state injection'})
 with sync_playwright() as p:
  b=p.chromium.launch(executable_path=str(CHROME),args=['--no-sandbox','--disable-cache','--disable-gpu-shader-disk-cache'])
  try:
   for w,h in [(320,568),(390,844)]:
    if o.width and w!=o.width:continue
    for case in ['skill-gate','skill-heal','quick-soup'] if not o.case else [o.case]:emit(run(b,w,h,case))
  finally:b.close()
