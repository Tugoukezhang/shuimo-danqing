"""Fresh actual settings and one-shot cue lifecycle, exact source in-memory.
No source/product/asset output; only trusted touch/state and media metadata."""
import argparse,json,pathlib,runpy,re,hashlib,traceback
from playwright.sync_api import sync_playwright
ap=argparse.ArgumentParser()
ap.add_argument('--log',type=pathlib.Path,required=True)
ap.add_argument('--width',type=int,choices=[320,390])
ap.add_argument('--ui',type=pathlib.Path,required=True)
ap.add_argument('--checkout',type=pathlib.Path,required=True)
ap.add_argument('--entry-sha',required=True)
ap.add_argument('--screen-sha',required=True)
ap.add_argument('--host-sha',required=True)
ap.add_argument('--rules-sha')
ap.add_argument('--native-sha')
A=ap.parse_args()
here=pathlib.Path(__file__).resolve().parent;root=here.parents[2];base=root/'R50-restored-clean'
ui=A.ui.resolve();checkout=A.checkout.resolve()
# Exact final composer only; no second patch, fixture or media writes.
html,meta,sources=runpy.run_path(str(ui/'assemble-ui.py'))['build_sources'](base,checkout,ui)
sha=lambda x:hashlib.sha256(x.encode() if isinstance(x,str) else x).hexdigest()
for kind,expected in [('entry',A.entry_sha),('screen',A.screen_sha),('host',A.host_sha),('rules',A.rules_sha),('native',A.native_sha)]:
 digest=sha(html if kind=='entry' else sources[kind])
 assert meta[kind+'SHA256']==digest and (expected is None or digest==expected),(kind,digest,expected)
assert meta['embeddedMediaChecked']==45 and meta['savedMedia'] is False
html=html.encode();URL='http://r50-settings-audio-combined.invalid/play.html'
chrome=root/'R49-browser-test/chrome-headless-shell-linux64/chrome-headless-shell'
src=(root/'kitchen-next-20261203/qa-natural/recovered-natural.py').read_text()
HOOK=src.split('HOOK=r"""',1)[1].split('"""',1)[0]
AUDIO=r"""(()=>{
 const M=HTMLMediaElement.prototype,play=M.play,pause=M.pause;
 const calls=[],name=a=>{if(typeof cues!=='undefined')return Object.keys(cues).find(n=>cues[n]===a)||'other';return 'unknown'};
 const state=a=>({name:name(a),paused:a.paused,ended:a.ended,time:a.currentTime,duration:Number.isFinite(a.duration)?a.duration:null,ready:a.readyState});
 const record=(type,a,extra={})=>calls.push({type,...state(a),...extra});
 M.play=function(...args){record('play',this);let p;try{p=play.apply(this,args)}catch(e){record('throw',this,{error:e.name});throw e;}
  if(p&&typeof p.then==='function')p.then(()=>record('resolved',this),e=>record('rejected',this,{error:e.name}));return p};
 M.pause=function(...args){record('pause-before',this);const v=pause.apply(this,args);record('pause-after',this);return v};
 window.audioEvidence=()=>({calls:calls.slice(),cues:typeof cues!=='undefined'?Object.values(cues).map(state):[]});
 document.addEventListener('pointerup',e=>{if(e.bubbles&&typeof cues!=='undefined')calls.push({type:'pointerup',trusted:e.isTrusted,pointerType:e.pointerType,cues:Object.values(cues).map(state)});},false);
})()"""
def run(br,w,h):
 ctx=br.new_context(viewport={'width':w,'height':h},device_scale_factor=2,has_touch=True);ctx.add_init_script(HOOK+';'+AUDIO)
 ctx.route('**/*',lambda r:r.fulfill(status=200,content_type='text/html;charset=utf-8',body=html) if r.request.url==URL else r.abort())
 p=ctx.new_page();errors=[];p.on('pageerror',lambda e:errors.append(str(e)))
 o={'viewport':[w,h],'steps':[],'trustedTouches':0,'touches':0,'freshNoInjection':True}
 try:
  def raw():return p.evaluate("localStorage.getItem('kitchen-room-v1')")
  def state():return json.loads(raw()) if raw() else None
  def frame():return p.evaluate('({labels:naturalFrame.labels,targets:naturalFrame.targets})')
  def names():return [r['t'] for r in frame()['labels']]
  def media():return p.evaluate('audioEvidence()')
  def boot(reload=False):
   if reload:o['trustedTouches']+=p.evaluate('naturalTouches.filter(v=>v.trusted&&v.type==="touch").length');p.reload(wait_until='domcontentloaded')
   else:p.goto(URL,wait_until='domcontentloaded')
   p.wait_for_function('Object.values(assets).every(v=>v.naturalWidth)',timeout=25000)
   p.clock.install();p.clock.pause_at(p.evaluate('Date.now()/1000')+.2);p.clock.run_for(70)
  def step(tag,more={}):
   s=state()
   o['steps'].append({'tag':tag,'rawSHA':sha(raw()) if raw() else None,'record':s.get('record') if s else None,'status':s.get('status') if s else None,'foyer':bool(s and s.get('foyer')),'t':s.get('t') if s else None,'labels':names(),'media':media(),**more})
  def rect(label):
   fr=frame();ls=[v for v in fr['labels'] if v['t']==label];assert ls,('label missing',label,names())
   q=ls[-1];x=q['x']+q['w']/2;y=q['y']-q['h']*.35
   ts=[r for r in fr['targets'] if r['x']<=x<r['x']+r['w'] and r['y']<=y<r['y']+r['h']]
   assert ts,('target missing',label,q,fr['targets']);return min(ts,key=lambda r:r['w']*r['h'])
  def tap(q,advance=45):
   p.touchscreen.tap(q['x']+q['w']/2,q['y']+q['h']/2);o['touches']+=1
   if advance:p.clock.run_for(advance)
  def click(label,advance=45):tap(rect(label),advance)
  def run_until(t):
   for _ in range(240):
    if state()['t']>=t:return
    p.clock.fast_forward(180)
   raise AssertionError('timed out')
  def nplay():return sum(x['type']=='play' for x in media()['calls'])
  def nstop():return sum(x['type']=='pause-after' for x in media()['calls'])
  def last_up():
   return next((x for x in reversed(media()['calls']) if x['type']=='pointerup'),None)
  def buy(j,k,cancel_preview=False):
   s=state();r=s['rooms'][3];cost=p.evaluate('([r,j,k])=>Rules.constructionCost(r,j,k,1)',[r,j,k])
   assert r['food']>=cost and r['slots'][j] is None
   plays=nplay()
   tiles=[x for x in frame()['targets'] if x['custom']];assert len(tiles)==len(r['slots']),tiles
   tap(tiles[j]);name=p.evaluate('k=>Rules.devices[k].name',k)
   if name not in names():
    group=p.evaluate('k=>Object.keys(Rules.categories).find(x=>Rules.categories[x].includes(k))',k)
    click(next(x for x in names() if '分类 ·' in x));click(group)
    for _ in range(9):
     if name in names():break
     click(next(x for x in names() if '下一页' in x))
   assert name in names(),(name,names())
   assert nplay()==plays,'opening list played unintended cue'
   def preview():
    before=state();click(name)
    after=state();assert before==after,'preview changed stored state'
    assert nplay()==plays,'preview played unintended cue'
    assert '建造预览' in names() and any('价格 '+str(cost)+' 食材' in x for x in names()),(cost,names())
    assert any('己粮' in x for x in names()) and f'建造 {cost}' in names()
    return sha(raw())
   psha=preview()
   if cancel_preview:
    before=raw();click('返回列表')
    assert raw()==before and nplay()==plays,'preview cancel committed'
    assert preview()==psha
   quote=state();wallet=quote['rooms'][3]['food'];assert quote['rooms'][3]['slots'][j] is None and wallet>=cost
   click(f'建造 {cost}',16);after=state()
   assert after['rooms'][3]['slots'][j]['type']==k
   assert after['t']==quote['t'] and wallet-after['rooms'][3]['food']==cost,('not exact same beat debit',wallet,cost,quote['t'],after['t'])
   assert nplay()==plays+1,'new legal commit expected exactly one cue'
   return {'slot':j,'type':k,'cost':cost,'beforeFood':wallet,'afterFood':after['rooms'][3]['food'],'previewSHA':psha,'previewCueCount':plays,'canceledAndReopened':cancel_preview}
  boot();assert raw() is None
  click('开');s=state();assert s['record']['muted'] is True;old=raw();step('first mute real write')
  boot(True);assert raw()==old and '关' in names();o['freshMuteRestartCorrect']='开始守灶' in names() and '继续选房' not in names()
  step('reloaded initial mute title')
  assert o['freshMuteRestartCorrect'],names()
  click('开始守灶');assert '今晚的准备' in names();click('新手');click('选房入座',16)
  # Real state was already saved by actual confirmation before lobby RAF.
  o['immediateConfirmedFoyer']=bool(state().get('foyer'));step('actual confirmed foyer')
  assert o['immediateConfirmedFoyer'];confirmed=raw()
  boot(True);assert raw()==confirmed and '继续选房' in names(),names()
  step('true confirmed foyer survives actual reload')
  click('继续选房')
  rooms=[r for r in frame()['targets'] if not r['custom'] and r['w']>60 and r['h']>70];assert len(rooms)==4,rooms;tap(rooms[3])
  for _ in range(80):
   if state()['status']=='live':break
   p.clock.fast_forward(100)
  p.clock.run_for(70);s=state();assert s['status']=='live' and s['player']==3 and s['record']['muted'] is True
  assert nplay()==0;step('actual muted seat')
  click('暂停');assert '厨房暂歇' in names();click('声音 · 关');assert state()['record']['muted'] is False
  before=nplay();click('继续守厨房');assert nplay()==before
  pause=rect('暂停')
  j=p.evaluate('s=>s.rooms[3].floor.findIndex((_,j)=>Rules.nearDoor(s.rooms[3],j))',state())
  action=buy(j,'spray',cancel_preview=True);assert state()['record']['firstGuide']=='done'
  step('actual buy before immediate pause',{'action':action})
  assert nplay()>before
  # Tap the actual already-observed HUD pause coordinate immediately after
  # legal commit. Its callback and media calls are recorded synchronously
  # at event dispatch, not inferred from a cue ending naturally later.
  oldstop=nstop();tap(pause,16);up=last_up();assert '厨房暂歇' in names(),names()
  o['pauseStopInvoked']=nstop()>oldstop;o['pauseUP']=up
  step('actual immediate pause')
  oldstop=nstop();click('声音 · 开');assert state()['record']['muted'] is True
  o['muteStopInvoked']=nstop()>oldstop;step('actual pause mute')
  same=nplay();click('继续守厨房');assert nplay()==same
  # Purchase stove on remaining 23: a real legal transaction while muted.
  hp=str(state()['rooms'][3]['hp'])+'/65';click(hp);price=p.evaluate('r=>Rules.stoveCost(r)',state()['rooms'][3])
  click('灶台升级 '+str(price));assert state()['rooms'][3]['stove']==2 and nplay()==same
  step('actual muted stove commit')
  click('暂停');click('声音 · 关');assert state()['record']['muted'] is False
  same=nplay();click('继续守厨房');assert nplay()==same
  run_until(9);s=state();free=next(i for i,x in enumerate(s['rooms'][3]['slots']) if x is None)
  before=nplay();action=buy(free,'spray');assert nplay()>before
  step('unmute new legitimate commit only',{'action':action})
  oldstop=nstop();p.evaluate('game.hide()');p.clock.run_for(16);o['hideStopInvoked']=nstop()>oldstop
  step('actual game.hide() host boundary (not OS background)')
  o['trustedTouches']+=p.evaluate('naturalTouches.filter(v=>v.trusted&&v.type==="touch").length')
  assert o['trustedTouches']==o['touches'] and not errors
  o['passed']=True
  assert o['pauseStopInvoked'] and o['muteStopInvoked'] and o['hideStopInvoked'] and all(x['paused'] and x['time']==0 for x in o['pauseUP']['cues'])
 except Exception as e:
  o.update(passed=False,error=str(e)[:1600],traceback=traceback.format_exc()[-2000:])
  try:o['lastLabels']=names();o['lastState']=state();o['lastMedia']=media()
  except Exception:pass
 finally:o['pageErrors']=errors;ctx.close()
 return o
with A.log.open('x',encoding='utf8') as f:
 def emit(v):
  f.write(json.dumps(v,ensure_ascii=False)+'\n');f.flush();print(json.dumps({k:x for k,x in v.items() if k not in ['steps','lastMedia','lastState','traceback','pauseUP']},ensure_ascii=False)[:2200],flush=True)
 emit({'kind':'metadata','assembly':meta,'method':'Exact Stage3 build_sources output (no secondary patches), actual native touchscreen and real HTMLMediaElement methods, preview/cancel/commit same-beat fee and cue parity, virtual RAF only for rules; no media output or listening claim.'})
 with sync_playwright() as pw:
  br=pw.chromium.launch(executable_path=str(chrome),args=['--no-sandbox','--disable-gpu-shader-disk-cache','--disable-cache','--disk-cache-size=1','--media-cache-size=1'])
  try:
   for w,h in [(320,568),(390,844)]:
    if A.width is None or w==A.width:emit(run(br,w,h))
  finally:br.close()
