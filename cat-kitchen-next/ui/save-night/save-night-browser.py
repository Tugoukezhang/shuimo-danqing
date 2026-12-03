"""Actual stage2 web entry; native touchscreen and pure-text observations.
No screenshot, asset output, or persisted composed HTML. Fault contexts use
explicit synthetic malformed raw or quota fault; night is a real fresh run.
"""
from pathlib import Path
import argparse,hashlib,json,re,runpy,subprocess,traceback,sys
sys.dont_write_bytecode=True
from playwright.sync_api import sync_playwright
p=argparse.ArgumentParser();p.add_argument('--log',required=True,type=Path);p.add_argument('--candidate',action='store_true');p.add_argument('--width',type=int,choices=[320,390]);p.add_argument('--case',choices=['truncated','record','cats','quota','night','fresh']);p.add_argument('--ui',type=Path);p.add_argument('--checkout',type=Path);p.add_argument('--expected-screen');p.add_argument('--expected-rules');p.add_argument('--expected-host');p.add_argument('--expected-native');p.add_argument('--expected-entry');p.add_argument('--final-representative',action='store_true');o=p.parse_args()
o.expect_fixed=o.candidate or bool(o.ui)
D=Path(__file__).resolve().parent;ROOT=D.parents[2];BASE=ROOT/'R50-restored-clean';CHECK=ROOT/'kitchen-next-20261203/restore-git-combat-6a07'
sha=lambda t:hashlib.sha256((t if isinstance(t,bytes) else t.encode())).hexdigest()
if o.checkout:CHECK=o.checkout.resolve()
if o.ui:
 assert not o.candidate and all([o.expected_screen,o.expected_rules,o.expected_host,o.expected_native,o.expected_entry])
 U=o.ui.resolve();html,meta,sources=runpy.run_path(str(U/'assemble-ui.py'))['build_sources'](BASE,CHECK,U)
 for key,expected in [('screenSHA256',o.expected_screen),('rulesSHA256',o.expected_rules),('hostSHA256',o.expected_host),('nativeSHA256',o.expected_native),('entrySHA256',o.expected_entry)]:
  assert meta[key]==expected,(key,meta[key],expected)
 parts=re.findall(r'<script(?:\s[^>]*)?>(.*?)</script>',html,re.S)
 assert len(parts)==4 and sha(parts[2])==meta['screenSHA256'] and sha(parts[3])==meta['hostSHA256'] and sha(parts[1])==meta['rulesSHA256']
 screen=parts[2];host=parts[3]
else:
 html,meta=runpy.run_path(str(CHECK/'combat/assemble-combat.py'))['build'](BASE,CHECK,CHECK/'combat')
 assert meta['screenSHA256']=='864898d9a67344ad5076b1e00cccc057f96ee8ab43857efb9d82c8ac572d68d7',meta['screenSHA256']
 assert meta['rulesSHA256']=='a93153ecd1dfaeeec048f2a91d7c8b82a37f535b30387216c59dfeacb74f3ff5'
 parts=re.findall(r'<script(?:\s[^>]*)?>(.*?)</script>',html,re.S)
 assert len(parts)==4 and sha(parts[2])==meta['screenSHA256'] and sha(parts[3])=='81f3540381375d1e7ccd6a4df3be26239ccc44f5587436391093fffca5719b54'
 screen=parts[2];host=parts[3]
 if o.candidate:
  bridge=runpy.run_path(str(D/'r50-save-night-bridge.py'));mod=(D/'save-night.js').read_text()
  screen=bridge['adapt_screen'](screen,mod);host=bridge['adapt_host'](host,mod)
  html=html.replace(parts[2],screen,1).replace(parts[3],host,1)
meta={**meta,'actualScreenSHA':sha(screen),'actualHostSHA':sha(host),'actualEntrySHA':sha(html),'candidate':o.expect_fixed,'finalComposition':bool(o.ui)}
def replace(a,b):
 global screen
 assert screen.count(a)==1,('probe anchor',a[:100]);screen=screen.replace(a,b,1)
oldScreen=screen
replace('const camera=nightCamera(n,focus,p,height),{sx,sy,ox,oy,scale,project}=camera;', '''const camera=nightCamera(n,focus,p,height),{sx,sy,ox,oy,scale,project}=camera;
 qaSaveFrame.nightGeo={p:project(p),rooms:worlds.map((w,i)=>({center:project({x:w.x+w.w/2,y:w.y+w.h/2}),gate:project(w.gate),snack:project(activeLayout.nodes[7+i])}))};''')
replace('g.restore();env.frame(draw);', '''window.qaSaveState={page,state:JSON.parse(JSON.stringify(s)),paused:nightPaused,labels:qaSaveFrame.labels};g.restore();env.frame(draw);''')
html=html.replace(oldScreen,screen,1)
HOOK=r"""(()=>{
 const C=CanvasRenderingContext2D.prototype,F=C.fillRect,T=C.fillText,main=g=>g.canvas===document.querySelector('canvas');window.qaSaveFrame={labels:[]};window.qaSaveState=null;window.qaTouches=[];window.qaHidden=0;window.qaWrites=0;
 C.fillRect=function(x,y,w,h){if(main(this)&&x===0&&y===0&&w===this.canvas.width&&h===this.canvas.height)qaSaveFrame={labels:[]};return F.call(this,x,y,w,h)};
 C.fillText=function(txt,x,y,...args){if(main(this)){const m=this.getTransform(),k=360/this.canvas.width,px=(m.a*x+m.c*y+m.e)*k,py=(m.b*x+m.d*y+m.f)*k,n=Math.min(this.measureText(String(txt)).width,args[0]??Infinity)*Math.abs(m.a)*k,cx=px+(this.textAlign==='center'?0:['right','end'].includes(this.textAlign)?-n/2:n/2);qaSaveFrame.labels.push({t:String(txt),x:cx,y:py});}return T.call(this,txt,x,y,...args)};
 document.addEventListener('pointerup',e=>qaTouches.push({trusted:e.isTrusted,type:e.pointerType}),true);
 document.addEventListener('visibilitychange',()=>{if(document.hidden)qaHidden++});
 const orig=Storage.prototype.setItem;Storage.prototype.setItem=function(k,v){if(k==='kitchen-room-v1'){qaWrites++;if(window.qaFailWrite)throw new DOMException('controlled save failure','QuotaExceededError');}return orig.call(this,k,v)};
})()"""
# Legitimate historical shape from actual base rule APIs, then explicit
# corruption of only named field; no live gameplay state injection afterward.
fixtureJS="const R=require(process.argv[1]);const fresh=R.create(0,false,{wins:0,rounds:0,muted:false});const live=R.create(0,false,{wins:0,rounds:0,muted:false});R.seat(live,0);for(let i=0;i<31;i++)R.second(live);console.log(JSON.stringify({fresh,live}));"
fix=json.loads(subprocess.check_output(['node','-e',fixtureJS,str(BASE/'wechat/rules.js')],text=True))
fixtures={'truncated':'{"truncated":','record':json.dumps({**fix['fresh'],'record':None},ensure_ascii=False,separators=(',',':')),'cats':json.dumps({**fix['live'],'cats':None},ensure_ascii=False,separators=(',',':')),'quota':json.dumps(fix['fresh'],ensure_ascii=False,separators=(',',':'))}
URL='http://stage3-save-night.invalid/play.html';CHROME=ROOT/'R49-browser-test/chrome-headless-shell-linux64/chrome-headless-shell';KEY='kitchen-room-v1'
def run(br,w,h,kind):
 ctx=br.new_context(viewport={'width':w,'height':h},device_scale_factor=2,has_touch=True);ctx.route('**/*',lambda r:r.fulfill(status=200,content_type='text/html;charset=utf-8',body=html) if r.request.url==URL else r.abort());ctx.add_init_script(HOOK)
 rawInit=fixtures.get(kind)
 if rawInit is not None:ctx.add_init_script("if(!sessionStorage.getItem('controlledFixture')){sessionStorage.setItem('controlledFixture','1');localStorage.setItem("+json.dumps(KEY)+","+json.dumps(rawInit,ensure_ascii=False)+");}")
 pg=ctx.new_page();err=[];pg.on('pageerror',lambda e:err.append(str(e)));out={'case':kind,'viewport':[w,h],'controlledInitialFault':kind not in ('night','fresh'),'steps':[],'errors':err,'pass':False}
 def raw():return pg.evaluate("localStorage.getItem('kitchen-room-v1')")
 def state():return pg.evaluate('qaSaveState')
 def labels():return pg.evaluate('qaSaveFrame.labels')
 def names():return [a['t'] for a in labels()]
 def tick(ms):pg.clock.run_for(ms)
 def boot(reload=False):
  if reload:pg.reload(wait_until='domcontentloaded')
  else:pg.goto(URL,wait_until='domcontentloaded')
  pg.wait_for_function("Object.values(assets).every(a=>a.naturalWidth)",timeout=25000);pg.clock.install();pg.clock.pause_at(pg.evaluate('Date.now()/1000')+.25);tick(70)
 def tap(x,y,t,ms=34):
  box=pg.locator('canvas').bounding_box();k=box['width']/360;pg.touchscreen.tap(box['x']+x*k,box['y']+y*k);tick(ms);out.setdefault('actions',[]).append({'label':t,'x':x,'y':y})
 def click(t,exact=True,ms=40,first=False):
  q=[a for a in labels() if a['t']==t or not exact and t in a['t']];assert q,('missing actual label',t,names());v=q[0] if first else q[-1];tap(v['x'],v['y']-4,t,ms)
 def s():return state()['state']
 def n():return s()['night']
 def stored():return json.loads(raw()) if raw() else None
 def note(tag,**extra):
  q=raw();st=state();out['steps'].append({'tag':tag,'rawSHA':sha(q) if q is not None else None,'labels':names(),'uiPage':st and st['page'],'uiNight':st and st['state'].get('night') and {k:st['state']['night'].get(k) for k in ('time','food','hp','result','goal','at','next','progress')},'writes':pg.evaluate('qaWrites'),'hidden':pg.evaluate('qaHidden'),**extra})
 try:
  boot();note('boot',pageErrors=err.copy())
  if kind in ['truncated','record','cats']:
   before=raw();assert before==rawInit
   if not o.expect_fixed and kind=='record':
    # Baseline null record may fail before rendering a title.
    if err:note('actual startup error',error=err[-1])
    else:click('猫咪夜访');note('actual route')
   elif not o.expect_fixed and kind=='cats':
    click('继续守厨房');note('actual continue with corrupted live cats',pageErrors=err.copy())
   else:
    click('猫咪夜访');note('real title→nightHub')
   out['rawPreserved']=raw()==before;out['observableWarning']=any('存档异常' in x or '不保存' in x for st in out['steps'] for x in st['labels'])
   if o.expect_fixed:assert out['rawPreserved'] and out['observableWarning'] and not err
   else:out['negative']='raw overwritten' if not out['rawPreserved'] else 'render error' if err else 'no visible guard'
   out['pass']=True
  elif kind=='quota':
   before=raw();pg.evaluate('window.qaFailWrite=true');click('开');note('actual setting with controlled write exception',uiMuted=s()['record'].get('muted'));assert raw()==before
   out['observableWarning']=any('保存失败' in v for v in names());out['writeFailurePreserved']=True
   pg.evaluate('window.qaFailWrite=false');click('关');note('actual later successful retry',uiMuted=s()['record'].get('muted'));assert stored()['record']['muted']==False
   if o.expect_fixed:assert out['observableWarning'] and not any('保存失败' in v for v in names())
   out['pass']=not err
  elif kind=='fresh':
   assert raw() is None;click('开');note('fresh actual setting saved');st=stored();assert st['record']['muted']==True and not st.get('foyer')
   if o.expect_fixed:assert pg.evaluate('KitchenSaveGuardV1.valid(JSON.parse(localStorage.getItem("kitchen-room-v1")),Rules)')
   click('开始守灶');click('选房入座');tick(1200);note('actual confirmed lobby legal save')
   st=stored();assert st['status']=='seat' and st.get('foyer') and st['record']['muted']==True
   if o.expect_fixed:assert pg.evaluate('KitchenSaveGuardV1.valid(JSON.parse(localStorage.getItem("kitchen-room-v1")),Rules)')
   out['validSettingsAndFoyer']=True;out['pass']=not err
  else:
   assert raw() is None;click('猫咪夜访');click('实时潜入');click('橘猫',first=True);click('新手 · 1份');click('开始潜入')
   assert n()['kind']=='橘猫' and n()['food']==0
   if '全览' in names():click('全览')
   geo=pg.evaluate('qaSaveFrame.nightGeo');i=0;center=geo['rooms'][i]['center'];tap(center['x'],center['y'],'actual pantry target0')
   assert n()['goal']==7
   cast=False
   for _ in range(650):
    q=n()
    if q['result']!='live' or q['food']>0:break
    if not cast and q['at']==3 and q['next']==3 and q['rooms'][0]['door']>0 and q['cd']<=0 and '破闩' in names():
     click('破闩',ms=17);cast=True
    else:tick(19)
   q=n();assert q['result']=='live' and q['food']==1,(q['result'],q['food'],q['time'],q['hp'])
   pp=stored()['night'];note('actual automatic take before reload',actualTime=q['time'],actualFood=q['food'],persistedTime=pp['time'],persistedFood=pp['food'],actualLooted=q['rooms'][i]['looted'],persistedLooted=pp['rooms'][i]['looted'],actualMealTakenAt=q['rooms'][i].get('mealTakenAt'))
   out['midBeatPersisted']=pp['food']==q['food'] and pp['rooms'][i]['looted']==q['rooms'][i]['looted']
   clickBefore=pg.evaluate('qaTouches.filter(x=>x.trusted&&x.type==="touch").length')
   boot(True);note('real hard refresh',restoredFood=s()['night']['food'],restoredLooted=s()['night']['rooms'][i]['looted'])
   out['hardReloadPreserved']=s()['night']['food']==q['food'] and s()['night']['rooms'][i]['looted']==q['rooms'][i]['looted']
   if o.expect_fixed:assert out['midBeatPersisted'] and out['hardReloadPreserved']
   click('猫咪夜访');click('实时潜入')
   # Baseline stale save can re-take legally; no direct state changes.
   for _ in range(500):
    if n()['food']>0 or n()['result']!='live':break
    tick(23)
   assert n()['food']==1 and n()['result']=='live'
   note('actual resumed pantry taken',food=n()['food'])
   click('返回出口')
   for _ in range(650):
    if n()['result']!='live':break
    tick(25)
   q=n();note('real terminal return',actualResult=q['result'],record=s()['record']);assert q['result']=='won',(q['result'],q['hp'],q['time'])
   assert stored()['record']['nightWins']==1 and stored()['record']['nightSnacks']==1
   click('返回夜访');before=stored()['record'];boot(True);click('猫咪夜访');assert stored()['record']==before;note('second reload actual hub with no duplicate reward',record=stored()['record'])
   out['rewardOnce']=True;out['pass']=not err
 except Exception as e:
  out.update(error=str(e)[:1600],traceback=traceback.format_exc()[-2300:])
  try:note('failure')
  except Exception:pass
 finally:ctx.close()
 return out
log=o.log.resolve();assert log.parent==D and log.suffix=='.jsonl'
with log.open('x',encoding='utf8') as f:
 def emit(x):
  f.write(json.dumps(x,ensure_ascii=False)+'\n');f.flush();print(json.dumps({k:v for k,v in x.items() if k not in ('steps','actions','traceback')},ensure_ascii=False)[:1300],flush=True)
 emit({'kind':'source',**meta,'method':'Actual stage2 entry in memory, native Chromium touch, explicitly controlled raw faults and one fresh night; no screenshot'})
 with sync_playwright() as pw:
  b=pw.chromium.launch(executable_path=str(CHROME),args=['--no-sandbox','--disable-cache','--disable-gpu-shader-disk-cache'])
  try:
   if o.final_representative:
    assert o.ui and not o.width and not o.case
    for w,h,kind in [(320,568,'truncated'),(320,568,'quota'),(390,844,'night')]:emit(run(b,w,h,kind))
   else:
    for w,h in [(320,568),(390,844)]:
     if not o.width or o.width==w:
      for kind in ['truncated','record','cats','quota','night'] if not o.case else [o.case]:emit(run(b,w,h,kind))
  finally:b.close()
