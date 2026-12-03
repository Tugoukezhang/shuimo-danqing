"""Two fresh complete natural games from the Git-recovered combined overlay.
Read-only actual Canvas target/label and stored state observations. Native touch;
virtual time advances real rules, no forced outcome, no images/media written.
"""
from pathlib import Path
import argparse,hashlib,importlib.util,json,traceback,runpy,re
from playwright.sync_api import sync_playwright
ap=argparse.ArgumentParser();ap.add_argument('--width',type=int,choices=(320,390));ap.add_argument('--log',type=Path,required=True);ap.add_argument('--combat',type=Path);ap.add_argument('--stage3',type=Path);ap.add_argument('--stage4',type=Path);ap.add_argument('--memo',type=Path);ap.add_argument('--checkout',type=Path);ap.add_argument('--base',type=Path);ap.add_argument('--entry-sha');ap.add_argument('--screen-sha');A=ap.parse_args()
here=Path(__file__).resolve().parent;root=here.parents[1];checkout=(A.checkout or root/'kitchen-next-20261203/restore-git-combat-6a07').resolve();base=(A.base or root/'R50-restored-clean').resolve()
if A.stage4:
 stage4=A.stage4.resolve()
 assert A.entry_sha and A.screen_sha
 builder=runpy.run_path(str(stage4/'assemble-game.py'))
 if A.memo:
  html,meta,parts=builder['build_sources'](base,checkout,stage4)
  assert meta['entrySHA256']=='8b90c281626eb13c356b8fe900c8aec272e1e6a45588e47420518321fcd1f639'
  memo=A.memo.resolve();source=(memo/'frame-memo.js').read_text();adapter=runpy.run_path(str(memo/'r50-frame-memo.py'))
  assert hashlib.sha256(source.encode()).hexdigest()=='2c42f1b670373bb9fa2a560b0a5c52561ac0979610aaced24d3d4144afb6f95d'
  assert hashlib.sha256((memo/'r50-frame-memo.py').read_bytes()).hexdigest()=='546db08735bc69e070abfff0e22af90dfd6d5c24310150edf91ea708ee615cfc'
  candidate=adapter['adapt_screen'](parts['screen'],source)
  assert html.count(parts['screen'])==1
  html=html.replace(parts['screen'],candidate,1)
  meta.update(screenSHA256=hashlib.sha256(candidate.encode()).hexdigest(),entrySHA256=hashlib.sha256(html.encode()).hexdigest(),entryBytes=len(html.encode()),experimentalMemo=True)
 else:html,meta=builder['build'](base,checkout,stage4)
 assert meta['entrySHA256']==A.entry_sha and meta['screenSHA256']==A.screen_sha
elif A.stage3:
 stage3=A.stage3.resolve()
 assert A.entry_sha and A.screen_sha
 html,meta=runpy.run_path(str(stage3/'assemble-ui.py'))['build'](base,checkout,stage3)
 assert meta['entrySHA256']==A.entry_sha and meta['screenSHA256']==A.screen_sha
elif A.combat:
 combat=A.combat.resolve()
 assert A.entry_sha and A.screen_sha
 html,meta=runpy.run_path(str(combat/'assemble-combat.py'))['build'](base,checkout,combat)
 assert meta['entrySHA256']==A.entry_sha and meta['screenSHA256']==A.screen_sha
else:
 spec=importlib.util.spec_from_file_location('assembly',checkout/'tools/assemble-r50.py');assembly=importlib.util.module_from_spec(spec);spec.loader.exec_module(assembly)
 html,meta=assembly.build(base,checkout,True,True);assert meta['entrySHA256']=='66382ee3bba48a282bcfbd5510b2786ae509651b95712c01e324e63b1c5690a3'
 parts=re.findall(r'<script(?:\s[^>]*)?>(.*?)</script>',html,re.S)
 screen=parts[2];new=runpy.run_path(str(here/'r50-terminal-adapter.py'))['adapt_screen'](screen,(here/'terminal-tail.js').read_text());html=html.replace(screen,new,1);meta.update(screenSHA256=hashlib.sha256(new.encode()).hexdigest(),entrySHA256=hashlib.sha256(html.encode()).hexdigest(),entryBytes=len(html.encode()))
html=html.encode()
sha=lambda x:hashlib.sha256(x.encode() if isinstance(x,str) else x).hexdigest()
URL='http://r50-combined-natural.invalid/play.html';chrome=root/'R49-browser-test/chrome-headless-shell-linux64/chrome-headless-shell'
HOOK=r"""(()=>{const C=CanvasRenderingContext2D.prototype,fr=C.fillRect,ft=C.fillText,P=Array.prototype.push;
 window.naturalFrame={labels:[],targets:[],active:null};window.naturalTouches=[];
 const main=g=>g.canvas===document.querySelector('canvas');
 function rect(g,x,y,w,h){const m=g.getTransform(),b=g.canvas.getBoundingClientRect(),kx=b.width/g.canvas.width,ky=b.height/g.canvas.height;
 return {x:b.x+(m.a*x+m.c*y+m.e)*kx,y:b.y+(m.b*x+m.d*y+m.f)*ky,w:Math.abs(m.a*w)*kx,h:Math.abs(m.d*h)*ky};}
 C.fillRect=function(x,y,w,h){if(main(this)&&x===0&&y===0&&w===this.canvas.width&&h===this.canvas.height)naturalFrame={labels:[],targets:[],active:null};return fr.call(this,x,y,w,h)};
 C.fillText=function(t,x,y,...a){if(main(this)){const n=Math.min(this.measureText(t).width,a[0]??Infinity),cx=x+(this.textAlign==='center'?-n/2:['right','end'].includes(this.textAlign)?-n:0),f=parseFloat((this.font.match(/[0-9.]+px/)||['0'])[0]);P.call(naturalFrame.labels,{t:String(t),...rect(this,cx,y,n,f)})}return ft.call(this,t,x,y,...a)};
 Array.prototype.push=function(...a){const q=a[0];if(a.length===1&&q&&typeof q.fn==='function'&&['x','y','w','h'].every(k=>Number.isFinite(q[k]))){const c=document.querySelector('canvas');if(c){if(naturalFrame.active!==this){naturalFrame.active=this;naturalFrame.targets=[]}P.call(naturalFrame.targets,{...rect(c.getContext('2d'),q.x,q.y,q.w,q.h),custom:typeof q.hit==='function'});}}return P.apply(this,a)};
 document.addEventListener('pointerup',e=>P.call(naturalTouches,{trusted:e.isTrusted,type:e.pointerType}),true);
})()"""
src=(here.parent/'qa-terminal/terminal-controlled.py').read_text()
OBS=src.split('OBS=r"""',1)[1].split('"""',1)[0]
RECORD=src.split('RECORD=r"""',1)[1].split('"""',1)[0]
HOOK+=';'+OBS
def run(br,w,h):
 ctx=br.new_context(viewport={'width':w,'height':h},device_scale_factor=2,has_touch=True);ctx.add_init_script(HOOK);ctx.route('**/*',lambda r:r.fulfill(status=200,content_type='text/html;charset=utf-8',body=html) if r.request.url==URL else r.abort())
 p=ctx.new_page();err=[];p.on('pageerror',lambda e:err.append(str(e)));out={'viewport':[w,h],'freshNoInjection':True,'steps':[],'actions':[],'touches':0,'trustedTouches':0,'tier':'novice' if w==320 else 'standard'}
 try:
  def boot(reload=False):
   if reload:
    out['trustedTouches']+=p.evaluate('naturalTouches.filter(v=>v.trusted&&v.type==="touch").length');p.reload(wait_until='domcontentloaded')
   else:p.goto(URL,wait_until='domcontentloaded')
   p.wait_for_function('Object.values(assets).every(v=>v.naturalWidth)',timeout=20000);p.clock.install();p.clock.pause_at(p.evaluate('Date.now()/1000')+.2);p.clock.run_for(70)
  def raw():return p.evaluate("localStorage.getItem('kitchen-room-v1')")
  def state():return json.loads(raw()) if raw() else None
  def frame():return p.evaluate('({labels:naturalFrame.labels,targets:naturalFrame.targets})')
  def names():return [v['t'] for v in frame()['labels']]
  def tick(ms):
   while ms>0:
    t=min(ms,180);p.clock.fast_forward(t);ms-=t
  def tap(x,y):
   p.touchscreen.tap(x,y);out['touches']+=1;p.clock.run_for(45)
  def center(q):tap(q['x']+q['w']/2,q['y']+q['h']/2)
  def click(label,exact=True,top=None):
   fr=frame();ls=[q for q in fr['labels'] if (q['t']==label if exact else label in q['t']) and (top is None or q['y']<top)]
   assert ls,('label absent',label,names());q=ls[-1];x=q['x']+q['w']/2;y=q['y']-q['h']*.35
   ts=[r for r in fr['targets'] if r['x']<=x<r['x']+r['w'] and r['y']<=y<r['y']+r['h']]
   assert ts,('label has no actual target',label,q,fr['targets']);center(min(ts,key=lambda r:r['w']*r['h']))
  def q(code,arg=None):return p.evaluate('(a)=>{const s=JSON.parse(localStorage.getItem("kitchen-room-v1"));'+code+'}',arg)
  def snap(tag,extra={}):
   s=state();out['steps'].append({'tag':tag,'t':s['t'] if s else None,'rawSHA':sha(raw()) if raw() else None,'state':s,'labels':names(),**extra})
  def tile(j):
   ts=[r for r in frame()['targets'] if r['custom']];assert len(ts)==len(state()['rooms'][3]['slots']),(ts,names());center(ts[j])
  def quote(j,k,lv=1):return q('return Rules.constructionCost(s.rooms[3],a[0],a[1],a[2])',[j,k,lv])
  def buy(j,k):
   s=state();pre=s['rooms'][3]['food'];cost=quote(j,k);assert s['rooms'][3]['slots'][j] is None and pre>=cost
   tile(j);name=q('return Rules.devices[a].name',k)
   if name not in names():
    group=q('return Object.keys(Rules.categories).find(k=>Rules.categories[k].includes(a))',k)
    if not any('分类 · '+group in x for x in names()):click('分类 ·',False);click(group)
    for _ in range(9):
     if name in names():break
     click('下一页',False)
   priceLabels=[x for x in names() if x==str(cost)+' 食材'];assert name in names(),(name,cost,names())
   if not (A.stage3 or A.stage4):assert priceLabels,(name,cost,names())
   # New preview is an actual native interaction, not an injected state change.
   click(name);v=state()
   if not v['rooms'][3]['slots'][j]:
    preview=names();assert v['rooms'][3]['food']==pre or v['t']!=s['t'],(name,preview)
    cta=[x for x in preview if x=='建造 '+str(cost)]
    assert len(cta)==1,(name,preview,cta)
    click(cta[0]);v=state()
   assert v['rooms'][3]['slots'][j] and v['rooms'][3]['slots'][j]['type']==k
   if v['t']==s['t']:assert pre-v['rooms'][3]['food']==cost
   return {'t':s['t'],'action':'build '+k,'slot':j,'quote':cost,'walletBefore':pre,'walletAfter':v['rooms'][3]['food'],'afterT':v['t']}
  def upgrade(j):
   s=state();item=s['rooms'][3]['slots'][j];price=quote(j,item['type'],item['level']+1);assert s['rooms'][3]['food']>=price
   tile(j);click('升级 '+str(price));v=state();assert v['rooms'][3]['slots'][j]['level']==item['level']+1
   return {'t':s['t'],'action':'upgrade '+item['type'],'slot':j,'quote':price,'walletBefore':s['rooms'][3]['food'],'walletAfter':v['rooms'][3]['food'],'afterT':v['t']}
  def stove():
   s=state();r=s['rooms'][3];cost=q('return Rules.stoveCost(s.rooms[3])');click(str(r['hp'])+'/65',top=60);click('灶台升级 '+str(cost));v=state();assert v['rooms'][3]['stove']==r['stove']+1
   return {'t':s['t'],'action':'stove 2','quote':cost,'walletBefore':r['food'],'walletAfter':v['rooms'][3]['food'],'afterT':v['t']}
  def rescue(kind):
   s=state();r=s['rooms'][3];click(str(r['door'])+'/90' if kind=='rebuild' else str(r['hp'])+'/65',top=60)
   label='重建门' if kind=='rebuild' else '暖汤';click(label,False);v=state();assert (v['rooms'][3]['door']>0 if kind=='rebuild' else v['rooms'][3]['hp']>r['hp'])
   return {'t':s['t'],'action':kind,'walletBefore':r['food'],'walletAfter':v['rooms'][3]['food'],'afterT':v['t']}
  boot();assert raw() is None;click('开始守灶');click('新手' if w==320 else '标准');click('选房入座')
  assert state()['status']=='seat' and state()['trail']['cal']['tier']==out['tier'] and state()['map']==0
  rooms=[r for r in frame()['targets'] if not r['custom'] and r['w']>60 and r['h']>70];assert len(rooms)==4,rooms;center(rooms[3])
  for _ in range(80):
   if state()['status']=='live':break
   tick(100)
  tick(70);s=state();assert s['status']=='live' and s['player']==3 and s['t']==0 and s['record']['firstGuide']=='edge'
  if A.stage4:assert s.get('freezeRuleVersion')==1,s.get('freezeRuleVersion')
  snap('actual room3 seat')
  j=q('return s.rooms[3].floor.findIndex((_,j)=>Rules.nearDoor(s.rooms[3],j))');assert j>=0
  a=buy(j,'spray');assert state()['record']['firstGuide']=='done' and a['quote']==27 and a['walletBefore']==50 and a['walletAfter']==23
  out['actions'].append(a);snap('actual first legal spray and tutorial done',{'action':a});nextAct=4;paused=False
  # Plain explicit policy; no forced outcome. Buy a small supported defence
  # (stove, repair, second spray/upgrade), rescue only when actually legal.
  for _ in range(600):
   s=state();t=s['t'];r=s['rooms'][3]
   if s['status']!='live':break
   if t>=15 and not paused:
    click('暂停');assert '厨房暂歇' in names();old=raw();tick(1500);assert raw()==old;snap('pause holds exact bytes')
    click('保存并返回标题');assert raw()==old;boot(True);assert raw()==old and '继续守厨房' in names();click('继续守厨房');assert raw()==old;snap('real reload and resume exact bytes');paused=True
   if t<nextAct:tick(600);continue
   free=[k for k,v in enumerate(r['slots']) if v is None];sprays=[k for k,v in enumerate(r['slots']) if v and v['type']=='spray'];act=None
   if not r['door'] and r['food']>=q('return Rules.doorCost(s.rooms[3])'):act=lambda:rescue('rebuild')
   elif r['hp']<42 and q("return Rules.guardianReady(s,3,'heal')"):act=lambda:rescue('heal')
   elif t<24 and r['stove']<2 and r['food']>=q('return Rules.stoveCost(s.rooms[3])'):act=stove
   elif free and not any(v and v['type']=='repair' for v in r['slots']) and r['food']>=quote(free[0],'repair'):act=lambda:buy(free[0],'repair')
   elif free and len(sprays)<2 and r['food']>=quote(free[0],'spray'):act=lambda:buy(free[0],'spray')
   elif sprays:
    k=min(sprays,key=lambda k:r['slots'][k]['level']);lv=r['slots'][k]['level']
    if lv<q("return Rules.maxLevel('spray')") and r['food']>=quote(k,'spray',lv+1):act=lambda:upgrade(k)
   if act:
    a=act();out['actions'].append(a);nextAct=t+4
   else:tick(1000)
  s=state();assert s['status'] in ['won','lost'] and paused and s['credited'] and s['record']['rounds']==1 and s['record']['wins']==int(s['status']=='won');terminal=raw();p.clock.run_for(1000);assert raw()==terminal;
  out['terminalEvidence']=p.evaluate('terminalEvidence()')
  tick(1500);assert raw()==terminal;snap('natural terminal credited once')
  click('返回标题');assert raw()==terminal;boot(True);assert raw()==terminal and '开始守灶' in names();snap('terminal close/reload stable')
  out['trustedTouches']+=p.evaluate('naturalTouches.filter(v=>v.trusted&&v.type==="touch").length');assert out['trustedTouches']==out['touches'] and not err
  out.update(passed=True,terminal=s['status'],terminalT=s['t'],record=s['record'],terminalSHA=sha(terminal))
 except Exception as e:
  out.update(passed=False,error=str(e)[:1800],traceback=traceback.format_exc()[-2000:])
  try:out['lastState']=state();out['lastFrame']=frame();out['trustedTouches']+=p.evaluate('naturalTouches.filter(v=>v.trusted&&v.type==="touch").length')
  except Exception:pass
 finally:out['pageErrors']=err;ctx.close()
 return out
with A.log.open('x',encoding='utf8') as f:
 def emit(v):f.write(json.dumps(v,ensure_ascii=False)+'\n');f.flush();print(json.dumps({k:x for k,x in v.items() if k not in ['steps','actions','lastState','lastFrame','traceback','terminalEvidence']},ensure_ascii=False)[:1800],flush=True)
 emit({'kind':'metadata','assembly':meta,'method':'Exact verified in-memory source composition, actual native touchscreen, two fresh natural games; accelerated virtual RAF; no direct state/Rules writes; canvas paint order only.'})
 with sync_playwright() as pw:
  br=pw.chromium.launch(executable_path=str(chrome),args=['--no-sandbox','--disable-gpu-shader-disk-cache','--disable-cache','--disk-cache-size=1','--media-cache-size=1'])
  try:
   for w,h in [(320,568),(390,844)]:
    if A.width is None or A.width==w:emit(run(br,w,h))
  finally:br.close()
