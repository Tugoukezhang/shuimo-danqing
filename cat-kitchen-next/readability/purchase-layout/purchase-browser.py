"""Actual exact Stage8 H5 drawer and touch QA, no pixel output.
Fresh title→seat for both real mobile sizes, CDP real safe-area emulation
for two additional contexts, no game-state writes after entry.
"""
from pathlib import Path
import argparse,hashlib,json,runpy,sys,traceback,math,subprocess
sys.dont_write_bytecode=True
from playwright.sync_api import sync_playwright
P=argparse.ArgumentParser();P.add_argument('--log',type=Path,required=True);P.add_argument('--candidate',action='store_true');P.add_argument('--case',choices=['320','390','medium','extreme']);o=P.parse_args()
D=Path(__file__).resolve().parent;ROOT=D.parents[2];N=D.parents[1];S8=N/'restore-git-causal-dfcf8d3';S7=N/'restore-git-ground-d1f15f9';R=N/'restore-git-release-fbe67f5';BASE=ROOT/'R50-restored-clean';C=N/'restore-git-ui-8f2ad82';G=N/'restore-git-game-22c99c9';sha=lambda x:hashlib.sha256(x.encode() if isinstance(x,str) else x).hexdigest()
expected={'screenSHA256':'cac63b638232446a222f5ea40df67808646115359d0267b98820f961fe5ff03b','rulesSHA256':'8e91bde3ddbf76029493b14f2ae2b2e43501c01295b762400313e3a6fe25a941','entrySHA256':'888ecc169f4caa4a406e2321e9e57fb0ddebd382870059af20c6b839eae4bf88','hostSHA256':'4fce83a029913d0f824338d9fc5f769b606e49121b5670a50560d56d1aea41b2','nativeSHA256':'ed54f25576af07ec35a46275db41c72c14101bba7efe4b987411aaa5c14e7fa9'}
html,meta,out=runpy.run_path(str(S8/'assemble-causal-vfx.py'))['build_sources'](BASE,C,S8,game=G,release=R,ground=S7);assert all(meta[k]==v for k,v in expected.items()),meta
screen=out['screen'];original=screen
if o.candidate:
 screen=runpy.run_path(str(D/'purchase-layout-bridge.py'))['adapt_screen'](screen,(D/'purchase-layout.js').read_text());html=html.replace(original,screen,1);original=screen
actual_screen=sha(screen);actual_entry=sha(html)
def rep(a,b):
 global screen
 assert screen.count(a)==1,('probe',a[:100]);screen=screen.replace(a,b,1)
rep('function drawSceneDrawer(){','function drawSceneDrawer(){qaPurchaseFrame.drawerStart=qaPurchaseFrame.labels.length;')
mark='const rect=sceneContextRect(d,height,purchaseMeasure),y=rect.y,end=y+rect.h;' if o.candidate else 'const rect=sceneContextRect(d,height),y=rect.y,end=y+rect.h;'
rep(mark,mark+"qaPurchaseFrame.drawer={kind:d.kind,room:d.room,slot:d.slot,quoteType:d.quoteType||null,group:groupName,shelf,showGroups,rect};")
rep('if(!q){d.quoteType=null;return;}','if(!q){d.quoteType=null;return;}qaPurchaseFrame.quote=q;')
rep('function trayControl(x,y,w,h,label,fn,opts={}){','function trayControl(x,y,w,h,label,fn,opts={}){qaPurchaseFrame.tray.push({x,y,w,h,label,disabled:!!opts.disabled,primary:!!opts.primary});')
rep('g.restore();env.frame(draw);','qaPurchaseFrame.ui={page,room,clock,top:sceneTop,bottom:sceneBottom,H:viewH,offset:pageOffset,targets:buttons.map(b=>({x:b.x,y:b.y+pageOffset,w:b.w,h:b.h,custom:!!b.hit})),state:JSON.parse(JSON.stringify(s))};g.restore();env.frame(draw);')
html=html.replace(original,screen,1)
HOOK=r"""(()=>{window.qaPurchaseFrame={labels:[],tray:[]};window.qaPurchaseTouch=[];const C=CanvasRenderingContext2D.prototype,F=C.fillRect,T=C.fillText,main=g=>g.canvas===document.querySelector('canvas');C.fillRect=function(x,y,w,h){if(main(this)&&x===0&&y===0&&w===this.canvas.width&&h===this.canvas.height)qaPurchaseFrame={labels:[],tray:[]};return F.call(this,x,y,w,h)};C.fillText=function(t,x,y,...args){if(main(this)){const m=this.getTransform(),k=360/this.canvas.width,px=(m.a*x+m.c*y+m.e)*k,py=(m.b*x+m.d*y+m.f)*k,raw=this.measureText(String(t)).width,limit=args[0]??Infinity,used=Math.min(raw,limit),w=used*Math.abs(m.a)*k,font=Number(this.font.match(/([0-9.]+)px/)?.[1]||0),cx=px+(this.textAlign==='center'?0:['right','end'].includes(this.textAlign)?-w/2:w/2);qaPurchaseFrame.labels.push({t:String(t),x:cx,y:py,w,font,effectiveFont:font*Math.min(1,limit/raw),compression:raw>limit+.01,raw,limit:Number.isFinite(limit)?limit:null});}return T.call(this,t,x,y,...args)};document.addEventListener('pointerup',e=>qaPurchaseTouch.push({trusted:e.isTrusted,type:e.pointerType,x:e.clientX,y:e.clientY}),true);})()"""
URL='http://stage9-purchase.invalid/play.html';CHROME=ROOT/'R49-browser-test/chrome-headless-shell-linux64/chrome-headless-shell'
CASES=[('320',320,568,[0,0,0,0]),('390',390,844,[0,0,0,0]),('medium',390,844,[44,10,34,10]),('extreme',320,568,[72,24,64,24])]
def run(br,name,w,h,insets):
 ctx=br.new_context(viewport={'width':w,'height':h},device_scale_factor=2,has_touch=True,is_mobile=True);ctx.route('**/*',lambda r:r.fulfill(status=200,content_type='text/html;charset=utf-8',body=html) if r.request.url==URL else r.abort());ctx.add_init_script(HOOK)
 pg=ctx.new_page();err=[];pg.on('pageerror',lambda e:err.append(str(e)));res={'case':name,'viewport':[w,h],'insetsRequested':insets,'candidate':o.candidate,'errors':err,'samples':[],'actions':[],'pass':False}
 try:
  cdp=ctx.new_cdp_session(pg)
  if any(insets):cdp.send('Emulation.setSafeAreaInsetsOverride',{'insets':dict(zip(('top','right','bottom','left'),insets))});res['safeOverrideAccepted']=True
  pg.goto(URL,wait_until='domcontentloaded');pg.wait_for_function('Object.values(assets).every(v=>v.naturalWidth)',timeout=25000);pg.clock.install();pg.clock.pause_at(pg.evaluate('Date.now()/1000')+.25);pg.clock.run_for(70)
  res['safeObserved']=pg.evaluate("(()=>{let d=document.createElement('div');d.style.cssText='position:fixed;visibility:hidden;padding:env(safe-area-inset-top,0px) env(safe-area-inset-right,0px) env(safe-area-inset-bottom,0px) env(safe-area-inset-left,0px)';document.body.appendChild(d);let a=getComputedStyle(d),env=[a.paddingTop,a.paddingRight,a.paddingBottom,a.paddingLeft].map(parseFloat);d.remove();return env})()")
  if any(insets):assert res['safeObserved']==insets,(res['safeObserved'],insets)
  if o.candidate and name=='390':
   code="const R=require(process.argv[1]),s=R.create(0,false,{wins:0,rounds:0});R.seat(s,0);console.log(JSON.stringify(s));";oldRaw=json.loads(subprocess.check_output(['node','-e',code,str(BASE/'wechat/rules.js')],text=True));baseScreen=out['screen'];a=baseScreen.index(' function worldCamera(');b=baseScreen.index(' // Overview camera is UI-only.',a);c=baseScreen.index(' function sceneContextRect(');d=baseScreen.index(' function contextFrame(',c);geometrySource=baseScreen[a:b]+baseScreen[c:d]
   res['model']=pg.evaluate((D/'purchase-layout-model.js').read_text(),{'oldRaw':oldRaw,'geometrySource':geometrySource})
  def frame():return pg.evaluate('qaPurchaseFrame')
  def tick(ms):pg.clock.run_for(ms)
  def st():return frame()['ui']['state']
  def names():return [x['t'] for x in frame()['labels']]
  def tap(x,y,label,ms=18):
   box=pg.locator('canvas').bounding_box();k=box['width']/360;pg.touchscreen.tap(box['x']+x*k,box['y']+y*k);res['actions'].append({'label':label,'xy':[x,y]});
   if ms:tick(ms)
   assert pg.evaluate('qaPurchaseTouch.at(-1).trusted&&qaPurchaseTouch.at(-1).type==="touch"')
  def click(t,exact=True,ms=18):
   q=[x for x in frame()['labels'] if x['t']==t or (not exact and t in x['t'])];assert q,('missing',t,names());p=q[-1];tap(p['x'],p['y']-4,t,ms)
  def control(t,exact=True,ms=18):
   q=[x for x in frame()['tray'] if x['label']==t or (not exact and t in x['label'])];assert q,(t,frame()['tray']);p=q[-1];tap(p['x']+p['w']/2,p['y']+p['h']/2,t,ms);return p
  def tile(j):
   q=[x for x in frame()['ui']['targets'] if x['custom'] and abs(x['w']-62)<.1 and abs(x['h']-52)<.1];assert len(q)==len(st()['rooms'][st()['player']]['slots']),q;p=q[j];tap(p['x']+p['w']/2,p['y']+p['h']/2,'actual slot'+str(j));assert frame()['drawer']['slot']==j
  def snap(tag):
   q=frame();s=q['ui'].pop('state');q['tag']=tag;q['t']=s['t'];r=s['rooms'][s['player']] if s['player']>=0 else None;q['wallet']=r and r['food'];q['slots']=r and r['slots'];q['stateSHA']=sha(json.dumps(s,ensure_ascii=False,separators=(',',':')));box=pg.locator('canvas').bounding_box();q['canvas']=box;sc=box['width']/360;q['cssScale']=sc
   if q.get('drawer'):
    d=q['drawer']['rect'];q['drawerLabels']=[{**v,'cssFont':v['effectiveFont']*sc} for v in q['labels'][q['drawerStart']:]];q['trayCSS']=[{**v,'cssW':v['w']*sc,'cssH':v['h']*sc} for v in q['tray']];q['containsAllControls']=all(v['x']>=d['x']-.01 and v['x']+v['w']<=d['x']+d['w']+.01 and v['y']>=d['y']-.01 and v['y']+v['h']<=d['y']+d['h']+.01 for v in q['tray'])
   if o.candidate and q.get('drawer') and q['drawer']['rect'].get('side'):
    d=q['drawer']['rect'];assert d.get('purchasePlan') and q['containsAllControls'],q['drawer'];assert all(not v['compression'] and v['effectiveFont']>=12.99 for v in q['drawerLabels'] if v['t']),[(v['t'],v['effectiveFont']) for v in q['drawerLabels'] if v['compression'] or v['effectiveFont']<12.99];assert all(v['x']-v['w']/2>=d['x']-.2 and v['x']+v['w']/2<=d['x']+d['w']+.2 for v in q['drawerLabels'] if v['t']);assert all(v['cssH']>=43.9 and v['cssW']>=43.9 for v in q['trayCSS'] if not v['disabled']),q['trayCSS']
   res['samples'].append(q);return q
  def select_group(g):
   control('分类',False);snap('category picker');control(g);assert frame()['drawer']['group']==g;snap('actual group '+g)
  def seek(t):
   for _ in range(10):
    if t in names():break
    control('下一页',False)
   assert t in names(),names()
  def safe_action():
   if frame()['ui']['clock']>=930:tick(110)
  def quote(t):
   before=st();click(t);q=frame();assert q['drawer']['quoteType'] and q['quote']['name']==t
   after=st();assert before['rooms'][before['player']]['slots']==after['rooms'][after['player']]['slots']
   return snap('quote '+t)
  assert st()['status']=='seat';click('开始守灶');click('选房入座');assert frame()['ui']['page']=='mapSelect'
  ts=[q for q in frame()['ui']['targets'] if q['w']>80 and q['h']>80 and not q['custom']];assert len(ts)>=4,ts
  p=ts[3];tap(p['x']+p['w']/2,p['y']+p['h']/2,'actual room3')
  for _ in range(180):
   if st()['status']=='live' and frame()['ui']['page']=='workshop':break
   tick(34)
  assert st()['player']==3 and frame()['ui']['page']=='workshop';tick(70);snap('fresh actual seated')
  if '跳过' in names():click('跳过');tick(34)
  for _ in range(8):
   if any(x['custom'] and abs(x['w']-62)<.1 and abs(x['h']-52)<.1 for x in frame()['ui']['targets']):break
   tick(34)
  # Real narrow-left slot. No synthetic bottom placement.
  tile(1);z=snap('actual left list');assert z['drawer']['rect']['side']=='left',z['drawer']['rect']
  select_group('生产');seek('冻水轮');z=quote('冻水轮');assert z['drawer']['rect']['side']=='left';assert z['quote']['price']==22 and z['quote']['wallet']>=22
  if name in ('medium','extreme'):
   control('返回列表');control('关闭');assert not frame().get('drawer');res['pass']=not err;return res
  control('返回列表');select_group('建造');seek('援建泥刀');z=quote('援建泥刀');assert z['quote']['price']==23
  control('返回列表');select_group('生产');seek('冻水轮');q=quote('冻水轮')['quote'];safe_action();before=st();control('建造 '+str(q['price']));after=st();assert after['t']==before['t'] and after['rooms'][3]['slots'][1]['type']=='dynamo' and before['rooms'][3]['food']-after['rooms'][3]['food']==q['price'];snap('actual construction')
  tile(1);assert frame()['drawer']['kind']=='device';z=snap('left installed controls')
  control('效果详情');assert frame()['drawer']['kind']=='info';snap('true next level detail');control('返回');assert frame()['drawer']['kind']=='device'
  press=next(x for x in frame()['tray'] if '升级' in x['label']);assert press['disabled'],press;before=st();safe_action();before=st();control('升级',False);assert st()==before;snap('insufficient upgrade did not debit')
  control('回收',False);assert frame()['drawer']['kind']=='sell';z=snap('recycle confirm')
  confirm=next(x for x in frame()['tray'] if x['label']=='确认回收');safe_action();before=st();control('取消',ms=0);tap(confirm['x']+confirm['w']/2,confirm['y']+confirm['h']/2,'stale confirm after cancellation',ms=18);assert st()==before and frame()['drawer']['kind']=='device';snap('cancel stale confirm safely')
  # Actual drag across current tray, not a synthetic game-state edit.
  q=frame()['drawer']['rect'];box=pg.locator('canvas').bounding_box();sc=box['width']/360;x=box['x']+(q['x']+q['w']/2)*sc;y=box['y']+(q['y']+70)*sc
  safe_action();before=st();cdp.send('Input.dispatchTouchEvent',{'type':'touchStart','touchPoints':[{'x':x,'y':y}]});cdp.send('Input.dispatchTouchEvent',{'type':'touchMove','touchPoints':[{'x':x+45,'y':y+50}]});cdp.send('Input.dispatchTouchEvent',{'type':'touchEnd','touchPoints':[]});tick(18);assert st()==before;res['dragNoMutation']=True;snap('actual drift no fee')
  if not frame().get('drawer'):tile(1)
  while next(x for x in frame()['tray'] if '升级' in x['label'])['disabled'] and st()['t']<28:tick(250)
  p=next(x for x in frame()['tray'] if '升级' in x['label']);assert not p['disabled'];price=int(p['label'].split()[-1]);safe_action();before=st();control('升级',False);after=st();assert after['t']==before['t'] and after['rooms'][3]['slots'][1]['level']==2 and before['rooms'][3]['food']-after['rooms'][3]['food']==price;snap('real upgrade')
  tile(1);assert frame()['drawer']['kind']=='device';control('回收',False);refund=pg.evaluate('Rules.saleValue(qaPurchaseFrame.ui.state,3,1)');safe_action();before=st();control('确认回收');after=st();assert after['t']==before['t'] and after['rooms'][3]['slots'][1] is None and after['rooms'][3]['food']-before['rooms'][3]['food']==refund;snap('real recycle once')
  res['pass']=not err
 except Exception as e:
  res.update(error=str(e)[:1500],traceback=traceback.format_exc()[-2500:]);
  try:snap('failure')
  except Exception:pass
 finally:ctx.close()
 return res
log=o.log.resolve();assert log.parent==D and log.suffix=='.jsonl'
with log.open('x',encoding='utf8') as f:
 def emit(r):f.write(json.dumps(r,ensure_ascii=False)+'\n');f.flush();print(json.dumps({k:v for k,v in r.items() if k not in ('samples','actions','traceback')},ensure_ascii=False)[:1800],flush=True)
 emit({'kind':'source',**expected,'candidate':o.candidate,'actualScreenSHA':actual_screen,'actualEntrySHA':actual_entry,'method':'fresh trusted touch + numeric text/target/real drawer geometry, CDP genuine browser safe-area emulation, no image output'});
 with sync_playwright() as p:
  b=p.chromium.launch(executable_path=str(CHROME),args=['--no-sandbox','--disable-cache','--disable-gpu-shader-disk-cache'])
  try:
   for name,w,h,ins in CASES:
    if not o.case or o.case==name:emit(run(b,name,w,h,ins))
  finally:b.close()
