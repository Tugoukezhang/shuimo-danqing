"""Real CDP mobile safe insets, exact assembled game in memory.
Observes final actual target list, native trusted touches & camera state;
functional virtual time only, no screenshot/media output or user save changes."""
import argparse,hashlib,json,runpy,traceback
from pathlib import Path
from playwright.sync_api import sync_playwright
P=argparse.ArgumentParser();P.add_argument('--log',required=True,type=Path);P.add_argument('--candidate',action='store_true');P.add_argument('--width',type=int,choices=[320,390]);P.add_argument('--inset',choices=['zero','medium','extreme']);A=P.parse_args()
here=Path(__file__).resolve().parent;root=here.parents[2];d=root/'kitchen-next-20261203';stage=d/'restore-git-causal-dfcf8d3'
html,meta,parts=runpy.run_path(str(stage/'assemble-causal-vfx.py'))['build_sources'](root/'R50-restored-clean',d/'restore-git-ui-8f2ad82',stage,game=d/'restore-git-game-22c99c9',release=d/'restore-git-release-fbe67f5',ground=d/'restore-git-ground-d1f15f9')
sha=lambda v:hashlib.sha256(v if isinstance(v,bytes) else v.encode()).hexdigest()
assert meta['entrySHA256']=='888ecc169f4caa4a406e2321e9e57fb0ddebd382870059af20c6b839eae4bf88'
assert sha(parts['screen'])=='cac63b638232446a222f5ea40df67808646115359d0267b98820f961fe5ff03b'
if True:
 s=runpy.run_path(str(here/'r50-safe-modal.py'))['adapt_screen'](parts['screen'],(here/'safe-modal.js').read_text());html=html.replace(parts['screen'],s,1);parts['screen']=s;meta.update(screenSHA256=sha(s),entrySHA256=sha(html),entryBytes=len(html.encode()))
assert meta['embeddedMediaChecked']==45 and meta['savedMedia'] is False
# Lawfully constructed exact live save from prior independent production history.
model=json.loads((d/'causal-vfx-stage8/production-flow/model-result.json').read_text())
fix=next(r['pre'] for r in model['results'] if r['spec']['id']=='economy')
s=parts['screen'];a="g.restore();env.frame(draw);\n }";assert s.count(a)==1
# Capture the ACTUAL list after map rail replaces/splices targets, not the
# intermediate push observer. Matrix is the actual current canvas transform.
s=s.replace(a,"window.safeControlQA.capture(g,{page,room,viewH,sceneTop,sceneBottom,pageOffset,scenePaused,lobbyMenu,drawer:sceneDrawer?.kind??null,clock,view:mapViews[viewKey('def')],buttons});g.restore();env.frame(draw);\n }",1)
html=html.replace(parts['screen'],s,1).encode();meta['qaEntrySHA256']=sha(html)
URL='http://safe-modal-fresh.invalid/play.html';chrome=root/'R49-browser-test/chrome-headless-shell-linux64/chrome-headless-shell'
HOOK=(d/'qa-natural/recovered-natural.py').read_text().split('HOOK=r"""',1)[1].split('"""',1)[0]
OBS=r"""window.safeControlQA={capture(g,q){
 const c=g.canvas,b=c.getBoundingClientRect(),m=g.getTransform(),kx=b.width/c.width,ky=b.height/c.height,project=(x,y)=>({x:b.x+(m.a*x+m.c*y+m.e)*kx,y:b.y+(m.b*x+m.d*y+m.f)*ky});
 const o=project(0,0),unit=project(1,1),sx=unit.x-o.x,sy=unit.y-o.y,v=q.view||{};
 this.last={page:q.page,room:q.room,viewH:q.viewH,sceneTop:q.sceneTop,sceneBottom:q.sceneBottom,pageOffset:q.pageOffset,scenePaused:q.scenePaused,lobbyMenu:q.lobbyMenu,drawer:q.drawer,clock:q.clock,
  view:{mode:v.mode,z:v.z,cx:v.cx,cy:v.cy,manual:v.manual,height:v.height},
  canvas:{x:b.x,y:b.y,w:b.width,h:b.height,backing:[c.width,c.height]},origin:o,scale:[sx,sy],
  targets:q.buttons.map((a,i)=>({...project(a.x,a.y),w:a.w*sx,h:a.h*sy,lx:a.x,ly:a.y,lw:a.w,lh:a.h,custom:typeof a.hit==='function',fnSource:Function.prototype.toString.call(a.fn),i})),
  labels:naturalFrame.labels.slice()};
}};"""
MEASURE=r"""()=>{let d=document.querySelector('#safe-probe');if(!d){d=document.createElement('div');d.id='safe-probe';d.style.cssText='position:fixed;visibility:hidden;pointer-events:none;padding:env(safe-area-inset-top,0px) env(safe-area-inset-right,0px) env(safe-area-inset-bottom,0px) env(safe-area-inset-left,0px)';document.body.appendChild(d)}const s=getComputedStyle(d);return {env:[s.paddingTop,s.paddingRight,s.paddingBottom,s.paddingLeft].map(parseFloat),viewport:[innerWidth,innerHeight],dpr:devicePixelRatio,visual:[visualViewport.width,visualViewport.height],meta:document.querySelector('meta[name=viewport]').content};}"""
def run(br,w,h,name,insets):
 ctx=br.new_context(viewport={'width':w,'height':h},device_scale_factor=2,has_touch=True,is_mobile=True)
 ctx.add_init_script(HOOK+';'+OBS);ctx.route('**/*',lambda r:r.fulfill(status=200,content_type='text/html;charset=utf-8',body=html) if r.request.url==URL else r.abort())
 p=ctx.new_page();cdp=ctx.new_cdp_session(p);errors=[];p.on('pageerror',lambda e:errors.append(str(e)));o={'viewport':[w,h],'inset':name,'requested':insets,'steps':[],'touches':0,'freshNoInjection':True}
 try:
  cdp.send('Emulation.setSafeAreaInsetsOverride',{'insets':dict(zip(('top','right','bottom','left'),insets))})
  def raw():return p.evaluate("localStorage.getItem('kitchen-room-v1')")
  def state():return json.loads(raw()) if raw() else None
  def last():return p.evaluate('safeControlQA.last')
  def labels():return [x['t'] for x in last()['labels']]
  def snap(tag,extra={}):o['steps'].append({'tag':tag,'frame':last(),'state':state(),**extra})
  def click(label,where='any'):
   q=last();ls=[v for v in q['labels'] if v['t']==label and (where=='any' or (v['y']-q['origin']['y'])/q['scale'][1]>q['sceneBottom']-110)]
   assert ls,(label,labels());v=ls[-1];x=v['x']+v['w']/2;y=v['y']-v['h']*.35
   ts=[r for r in q['targets'] if r['x']<=x<r['x']+r['w'] and r['y']<=y<r['y']+r['h']];assert ts,(label,v)
   r=min(ts,key=lambda x:x['w']*x['h']);tap(r['x']+r['w']/2,r['y']+r['h']/2);return r
  def tap(x,y,ms=18):
   p.touchscreen.tap(x,y);o['touches']+=1
   if ms:p.clock.run_for(ms)
  def visiblePoint(r,q):
   for fy in (.45,.3,.65,.2,.8):
    for fx in (.45,.3,.65,.2,.8):
     x=r['x']+r['w']*fx;y=r['y']+r['h']*fy
     if not any(t['i']<r['i'] and t['x']<=x<t['x']+t['w'] and t['y']<=y<t['y']+t['h'] for t in q['targets']):return (x,y)
   return None
  p.goto(URL,wait_until='domcontentloaded');p.wait_for_function('Object.values(assets).every(v=>v.naturalWidth)',timeout=25000)
  p.clock.install();p.clock.pause_at(p.evaluate('Date.now()/1000')+.2);p.clock.run_for(70);assert raw() is None
  click('开始守灶');click('新手');click('选房入座');assert last()['page']=='mapSelect' and state()['status']=='seat'
  menu=click('菜单');assert last()['lobbyMenu'];o['unchangedMenuCSS']=[menu['w'],menu['h']];snap('actual lobby menu unchanged hit',{'menu':menu})
  q=last();modal=[]
  for label in ('继续选房','调整玩法','经典设置','返回标题'):
   v=[x for x in q['labels'] if x['t']==label][-1];x=v['x']+v['w']/2;y=v['y']-v['h']*.35
   hits=[r for r in q['targets'] if r['x']<=x<r['x']+r['w'] and r['y']<=y<r['y']+r['h']];assert hits
   r=min(hits,key=lambda x:x['w']*x['h']);modal.append({'label':label,'w':r['w'],'h':r['h']})
  o['lobbyModalCSS']=modal;assert all(r['w']>=43.95 and r['h']>=43.95 for r in modal)
  resume=click('继续选房');assert not last()['lobbyMenu'] and resume['h']>=43.95
  if last()['view']['mode']!='fit':click('全览','rail')
  assert last()['view']['mode']=='fit'
  q=last();rooms=[r for r in q['targets'] if 'if(f.owners[i])' in r['fnSource'] and 'R.trailLobbyAim' in r['fnSource']]
  assert len(rooms)==4,(rooms,q['targets'])
  points=[visiblePoint(r,q) for r in rooms];assert all(points),points;snap('fitted four actual room targets',{'points':points,'rooms':rooms})
  picked=[]
  for i,pt in enumerate(points):
   tap(*pt);s=state();assert s['status']=='seat' and s['foyer']['player']['goal']==3+i,(i,s['foyer']['player']['goal'],labels())
   picked.append(s['foyer']['player']['goal'])
  o['actualFourRoomGoals']=picked;snap('all four native choice taps')
  for _ in range(90):
   if state()['status']=='live':break
   p.clock.fast_forward(100)
  p.clock.run_for(60);assert state()['status']=='live' and state()['player']==3 and last()['page']=='workshop'
  snap('actual route arrival',{'room':state()['player']});o['stateSHA']=sha(raw());o['trustedTouches']=p.evaluate('naturalTouches.filter(v=>v.trusted&&v.type==="touch").length');assert o['trustedTouches']==o['touches'] and not errors
  o['passed']=True
 except Exception as e:o.update(passed=False,error=str(e)[:1500],traceback=traceback.format_exc()[-2200:])
 try:o['lastFrame']=last();o['lastState']=state()
 except:pass
 finally:o['pageErrors']=errors;ctx.close()
 return o
with A.log.open('x',encoding='utf8') as f:
 def emit(v):f.write(json.dumps(v,ensure_ascii=False)+'\n');f.flush();print(json.dumps({k:x for k,x in v.items() if k not in ('steps','lastFrame','lastState','traceback')},ensure_ascii=False)[:1800],flush=True)
 emit({'kind':'metadata','assembly':meta,'method':'Fresh actual native touch title→preparation→lobby→four real room goals→actual arrival, CDP safe override, observer only.'})
 with sync_playwright() as pw:
  br=pw.chromium.launch(executable_path=str(chrome),args=['--no-sandbox','--disable-gpu-shader-disk-cache','--disable-cache','--disk-cache-size=1','--media-cache-size=1'])
  try:
   for w,h,name,insets in [(320,568,'extreme',(74,12,48,12)),(390,844,'medium',(44,4,34,4))]:
    if A.width and w!=A.width:continue
    emit(run(br,w,h,name,insets))
  finally:br.close()
