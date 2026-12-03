"""Exact Stage9 real dual-width installed ice upgrade disclosure regression.
Only controlled legal historical initial saves, actual user touches after entry,
no screenshots, asset/pixel readout or full entry writes."""
from pathlib import Path
import argparse,hashlib,json,runpy,sys,traceback,subprocess
sys.dont_write_bytecode=True
from playwright.sync_api import sync_playwright
P=argparse.ArgumentParser();P.add_argument('--log',type=Path,required=True);P.add_argument('--candidate',action='store_true');P.add_argument('--case',choices=['320','390']);o=P.parse_args()
D=Path(__file__).resolve().parent;ROOT=D.parents[2];N=D.parents[1];S9=N/'restore-git-readable-e263e12';S8=N/'restore-git-causal-dfcf8d3';S7=N/'restore-git-ground-d1f15f9';R=N/'restore-git-release-fbe67f5';BASE=ROOT/'R50-restored-clean';C=N/'restore-git-ui-8f2ad82';G=N/'restore-git-game-22c99c9';sha=lambda x:hashlib.sha256(x.encode() if isinstance(x,str) else x).hexdigest()
expected={'screenSHA256':'3b47a2870a8de858092d2f02fe522ee06d57e7b4e13fa7f810c8d3b4024e22e0','rulesSHA256':'8e91bde3ddbf76029493b14f2ae2b2e43501c01295b762400313e3a6fe25a941','entrySHA256':'3e6bc7f5fd9e1d506bf01c52732f0ac252c4bc0f7fd995a2c71192458350770a','hostSHA256':'4fce83a029913d0f824338d9fc5f769b606e49121b5670a50560d56d1aea41b2','nativeSHA256':'ed54f25576af07ec35a46275db41c72c14101bba7efe4b987411aaa5c14e7fa9'}
html,meta,out=runpy.run_path(str(S9/'assemble-readability.py'))['build_sources'](BASE,C,S9,game=G,release=R,ground=S7,causal=S8);assert all(meta[k]==v for k,v in expected.items()),meta
screen=out['screen'];original=screen
fixtures=json.loads(subprocess.check_output(['node',str(D/'upgrade-fixtures.js'),str(BASE/'wechat/rules.js')],input=out['rules'],text=True));assert fixtures['rulesSHA']==expected['rulesSHA256']
if o.candidate:
 screen=runpy.run_path(str(D/'upgrade-forecast-bridge.py'))['adapt_screen'](screen,(D/'upgrade-forecast.js').read_text());html=html.replace(original,screen,1);original=screen
actual_screen=sha(screen);actual_entry=sha(html)
def rep(a,b):
 global screen
 assert screen.count(a)==1,('probe',a[:100]);screen=screen.replace(a,b,1)
rep('function drawSceneDrawer(){','function drawSceneDrawer(){qaCatalogFrame.drawerStart=qaCatalogFrame.labels.length;')
mark='const rect=sceneContextRect(d,height,purchaseMeasure),y=rect.y,end=y+rect.h;';rep(mark,mark+"qaCatalogFrame.drawer={kind:d.kind,room:d.room,slot:d.slot,rect};")
rep('function trayControl(x,y,w,h,label,fn,opts={}){','function trayControl(x,y,w,h,label,fn,opts={}){qaCatalogFrame.tray.push({x,y,w,h,label,disabled:!!opts.disabled,primary:!!opts.primary});')
rep('g.restore();env.frame(draw);','qaCatalogFrame.ui={page,room,clock,feedback,top:sceneTop,bottom:sceneBottom,targets:buttons.map(b=>({x:b.x,y:b.y+pageOffset,w:b.w,h:b.h,custom:!!b.hit})),state:JSON.parse(JSON.stringify(s))};g.restore();env.frame(draw);')
html=html.replace(original,screen,1)
HOOK=r"""(()=>{window.qaCatalogFrame={labels:[],tray:[]};window.qaCatalogTouch=[];const C=CanvasRenderingContext2D.prototype,F=C.fillRect,T=C.fillText,main=g=>g.canvas===document.querySelector('canvas');C.fillRect=function(x,y,w,h){if(main(this)&&x===0&&y===0&&w===this.canvas.width&&h===this.canvas.height)qaCatalogFrame={labels:[],tray:[]};return F.call(this,x,y,w,h)};C.fillText=function(t,x,y,...args){if(main(this)){const m=this.getTransform(),k=360/this.canvas.width,px=(m.a*x+m.c*y+m.e)*k,py=(m.b*x+m.d*y+m.f)*k,raw=this.measureText(String(t)).width,limit=args[0]??Infinity,used=Math.min(raw,limit),w=used*Math.abs(m.a)*k,font=+this.font.match(/([0-9.]+)px/)?.[1]||0,cx=px+(this.textAlign==='center'?0:['right','end'].includes(this.textAlign)?-w/2:w/2);qaCatalogFrame.labels.push({t:String(t),x:cx,y:py,w,font,effectiveFont:font*Math.min(1,limit/raw),compression:raw>limit+.01});}return T.call(this,t,x,y,...args)};document.addEventListener('pointerup',e=>qaCatalogTouch.push({trusted:e.isTrusted,type:e.pointerType}),true)})()"""
URL='http://stage10-catalog.invalid/play.html';CHROME=ROOT/'R49-browser-test/chrome-headless-shell-linux64/chrome-headless-shell'
def run(br,w,h,legacy):
 f=fixtures['old' if legacy else 'new'];ctx=br.new_context(viewport={'width':w,'height':h},device_scale_factor=2,has_touch=True,is_mobile=True);ctx.route('**/*',lambda r:r.fulfill(status=200,content_type='text/html;charset=utf-8',body=html) if r.request.url==URL else r.abort());ctx.add_init_script(HOOK);ctx.add_init_script('localStorage.setItem("kitchen-room-v1",'+json.dumps(json.dumps(f['pre'],ensure_ascii=False))+')')
 pg=ctx.new_page();err=[];pg.on('pageerror',lambda e:err.append(str(e)));res={'viewport':[w,h],'oldLegalHistory':legacy,'controlledInitialOnly':True,'candidate':o.candidate,'errors':err,'actions':[],'steps':[],'pass':False}
 try:
  pg.goto(URL,wait_until='domcontentloaded');pg.wait_for_function('Object.values(assets).every(v=>v.naturalWidth)',timeout=25000);pg.clock.install();pg.clock.pause_at(pg.evaluate('Date.now()/1000')+.25);pg.clock.run_for(70)
  def frame():return pg.evaluate('qaCatalogFrame')
  def tick(ms):pg.clock.run_for(ms)
  def st():return frame()['ui']['state']
  def tap(x,y,label):
   box=pg.locator('canvas').bounding_box();k=box['width']/360;pg.touchscreen.tap(box['x']+x*k,box['y']+y*k);tick(34);assert pg.evaluate('qaCatalogTouch.at(-1)')=={'trusted':True,'type':'touch'};res['actions'].append(label)
  def click(t):
   q=[x for x in frame()['labels'] if x['t']==t];assert q,(t,[x['t'] for x in frame()['labels']]);p=q[-1];tap(p['x'],p['y']-4,t)
  def control(t,exact=True):
   q=[x for x in frame()['tray'] if x['label']==t or not exact and t in x['label']];assert q,(t,frame()['tray']);p=q[-1];tap(p['x']+p['w']/2,p['y']+p['h']/2,t)
  def snap(tag):
   q=frame();s=q['ui'].pop('state');q['tag']=tag;q['t']=s['t'];q['food']=s['rooms'][3]['food'];q['ice']=s['rooms'][3]['slots'][1]['level'];q['markerAbsent']='freezeRuleVersion' not in s;q['stateSHA']=sha(json.dumps(s,ensure_ascii=False,separators=(',',':')));q['energy']=pg.evaluate('Rules.energy(qaCatalogFrame.ui.state.rooms[3])');box=pg.locator('canvas').bounding_box();sc=box['width']/360;q['cssScale']=sc
   if q.get('drawer'):
    d=q['drawer']['rect'];ls=q['labels'][q['drawerStart']:];q['drawerLabels']=ls;q['forecastPainted']=any('供/需' in z['t'] for z in ls) and any('有效冰喷' in z['t'] for z in ls)
    if o.candidate:
     assert all(not z['compression'] and z['effectiveFont']>=12.99 for z in ls if z['t']);assert d['y']>=q['ui']['top']+5.9 and d['y']+d['h']<=q['ui']['bottom']-7.9;assert all(z['x']>=d['x'] and z['x']+z['w']<=d['x']+d['w']+.1 and z['y']>=d['y'] and z['y']+z['h']<=d['y']+d['h']+.1 for z in q['tray'])
   res['steps'].append(q);return q
  click('继续守厨房');tick(70);assert st()==f['pre'];snap('actual historical legal state continued')
  ts=[x for x in frame()['ui']['targets'] if x['custom'] and abs(x['w']-62)<.1 and abs(x['h']-52)<.1];assert len(ts)==len(st()['rooms'][3]['slots']);p=ts[1];tap(p['x']+p['w']/2,p['y']+p['h']/2,'actual installed ice slot1');assert frame()['drawer']['kind']=='device' and st()==f['pre'];q=snap('before upgrade, actual shortfall 2')
  assert q['drawer']['rect']['side']=='left';assert q['forecastPainted']==o.candidate and q['energy']==f['beforeEnergy'];assert any('升级' in z['label'] and '缺 2' in z['label'] and z['disabled'] for z in q['tray'])
  if o.candidate:assert '供/需 1/1→1/2' in [z['t'] for z in q['drawerLabels']] and '有效冰喷 1→1级' in [z['t'] for z in q['drawerLabels']]
  control('效果详情');q=snap('actual next level detail before debit');assert q['drawer']['kind']=='info' and q['forecastPainted']==o.candidate and st()==f['pre'];control('返回');control('升级',False);assert st()==f['pre'];snap('disabled actual shortage no debit')
  while st()['t']<f['ready']['t']:tick(120)
  assert st()==f['ready'];q=snap('natural production makes actual upgrade ready');assert q['forecastPainted']==o.candidate and any('升级 76'==z['label'] and not z['disabled'] for z in q['tray'])
  control('升级 76');assert st()==f['post'];q=snap('actual upgraded, paid exactly 76, effective ice unchanged');assert q['energy']==f['afterEnergy'] and q['food']==0 and q['ice']==2 and q['markerAbsent']==legacy
  assert pg.evaluate('JSON.parse(localStorage.getItem("kitchen-room-v1"))')==f['post'];res['postStateSHA']=q['stateSHA'];res['beforeDisclosureDefect']=not o.candidate;res['exactRuleState']=True
  if o.candidate and not legacy:
   res['model']=pg.evaluate((D/'upgrade-model.js').read_text())
  res['pass']=not err
 except Exception as e:
  res.update(error=str(e)[:1500],traceback=traceback.format_exc()[-3000:]);
  try:snap('failure')
  except Exception:pass
 finally:ctx.close()
 return res
log=o.log.resolve();assert log.parent==D and log.suffix=='.jsonl'
with log.open('x',encoding='utf8') as f:
 def emit(r):f.write(json.dumps(r,ensure_ascii=False)+'\n');f.flush();print(json.dumps({k:v for k,v in r.items() if k not in ('steps','actions','traceback')},ensure_ascii=False)[:1800],flush=True)
 emit({'kind':'source',**expected,'candidate':o.candidate,'actualScreenSHA':actual_screen,'actualEntrySHA':actual_entry,'fixtureModel':{k:{q:v[q] for q in ['legacy','price','preSHA','readySHA','postSHA','beforeEnergy','afterEnergy','history']} for k,v in fixtures.items() if k!='rulesSHA'},'method':'trusted actual touch, actual Rules/API historical initial only, numeric text; no pixel output'})
 with sync_playwright() as p:
  br=p.chromium.launch(executable_path=str(CHROME),args=['--no-sandbox','--disable-cache','--disable-gpu-shader-disk-cache']);
  try:
   for w,h,legacy in [(320,568,False),(390,844,True)]:
    if not o.case or o.case==str(w):emit(run(br,w,h,legacy))
  finally:br.close()
