"""Real CDP mobile safe insets, exact assembled game in memory.
Observes final actual target list, native trusted touches & camera state;
functional virtual time only, no screenshot/media output or user save changes."""
import argparse,hashlib,json,runpy,traceback
from pathlib import Path
from playwright.sync_api import sync_playwright
P=argparse.ArgumentParser();P.add_argument('--log',required=True,type=Path);P.add_argument('--width',type=int,choices=[320,390],default=None);P.add_argument('--inset',choices=['zero','medium','extreme'],default='extreme')
for k in ('stage9','checkout','game','release','ground','causal'):P.add_argument('--'+k,required=True,type=Path)
for k in ('entry','screen','rules','host','native'):P.add_argument('--'+k+'-sha',required=True)
A=P.parse_args();A.candidate=True
here=Path(__file__).resolve().parent;root=here.parents[2];d=root/'kitchen-next-20261203';stage=A.stage9.resolve()
html,meta,parts=runpy.run_path(str(stage/'assemble-readability.py'))['build_sources'](root/'R50-restored-clean',A.checkout.resolve(),stage,game=A.game.resolve(),release=A.release.resolve(),ground=A.ground.resolve(),causal=A.causal.resolve())
sha=lambda v:hashlib.sha256(v if isinstance(v,bytes) else v.encode()).hexdigest()
for k in ('entry','screen','rules','host','native'):
 expected=getattr(A,k+'_sha');assert sha(html if k=='entry' else parts[k])==expected==meta[k+'SHA256'],(k,expected,meta[k+'SHA256'])
assert meta['embeddedMediaChecked']==45 and meta['savedMedia'] is False
# Lawfully constructed exact live save from prior independent production history.
model=json.loads((d/'causal-vfx-stage8/production-flow/model-result.json').read_text())
fix=next(r['pre'] for r in model['results'] if r['spec']['id']=='economy')
s=parts['screen'];a="g.restore();env.frame(draw);\n }";assert s.count(a)==1
# Capture the ACTUAL list after map rail replaces/splices targets, not the
# intermediate push observer. Matrix is the actual current canvas transform.
s=s.replace(a,"window.safeControlQA.capture(g,{page,room,viewH,sceneTop,sceneBottom,pageOffset,scenePaused,lobbyMenu,drawer:sceneDrawer?.kind??null,clock,view:mapViews[viewKey('def')],buttons});g.restore();env.frame(draw);\n }",1)
html=html.replace(parts['screen'],s,1).encode();meta['qaEntrySHA256']=sha(html)
URL='http://safe-controls-final.invalid/play.html';chrome=root/'R49-browser-test/chrome-headless-shell-linux64/chrome-headless-shell'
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
 ctx.add_init_script(HOOK+';'+OBS+';if(localStorage.getItem("kitchen-room-v1")===null)localStorage.setItem("kitchen-room-v1",'+json.dumps(json.dumps(fix,ensure_ascii=False))+');')
 ctx.route('**/*',lambda r:r.fulfill(status=200,content_type='text/html;charset=utf-8',body=html) if r.request.url==URL else r.abort())
 p=ctx.new_page();cdp=ctx.new_cdp_session(p);errors=[];p.on('pageerror',lambda e:errors.append(str(e)));o={'viewport':[w,h],'inset':name,'requested':insets,'steps':[],'touches':0,'dragCount':0,'trustedTouches':0}
 try:
  cdp.send('Emulation.setSafeAreaInsetsOverride',{'insets':dict(zip(('top','right','bottom','left'),insets))});o['overrideAccepted']=True
  def raw():return p.evaluate("localStorage.getItem('kitchen-room-v1')")
  def last():return p.evaluate('safeControlQA.last')
  def labels():return [x['t'] for x in last()['labels']]
  def runfor(ms):p.clock.run_for(ms)
  def measure():return p.evaluate(MEASURE)
  def boot(reload=False):
   if reload:
    o['trustedTouches']+=p.evaluate('naturalTouches.filter(v=>v.trusted&&v.type==="touch").length')
    p.reload(wait_until='domcontentloaded')
   else:p.goto(URL,wait_until='domcontentloaded')
   p.wait_for_function('Object.values(assets).every(v=>v.naturalWidth)',timeout=25000);p.clock.install();p.clock.pause_at(p.evaluate('Date.now()/1000')+.2);runfor(70)
  def capture(label,where='any',index=-1):
   q=last();ly=lambda v:(v['y']-q['origin']['y'])/q['scale'][1]
   candidates=[v for v in q['labels'] if v['t']==label and (where=='any' or where=='header' and ly(v)<q['sceneTop'] or where=='rail' and ly(v)>q['sceneBottom']-110)]
   assert candidates,(label,where,labels())
   v=candidates[index];x=v['x']+v['w']/2;y=v['y']-v['h']*.35
   ts=[r for r in q['targets'] if r['x']<=x<r['x']+r['w'] and r['y']<=y<r['y']+r['h']]
   assert ts,(label,v,q['targets'])
   # Actual final selection priority: protected rail unshifted first, header
   # has no overlap; smallest rect resolves any ordinary actor target.
   r=min(ts,key=lambda z:z['w']*z['h']);return {**r,'label':label,'fontCSS':v['h']}
  def tap(q,ms=18):
   p.touchscreen.tap(q['x']+q['w']/2,q['y']+q['h']/2);o['touches']+=1
   if ms:runfor(ms)
  def click(label,where='any'):tap(capture(label,where))
  def drag(x,y,dx,dy):
   cdp.send('Input.dispatchTouchEvent',{'type':'touchStart','touchPoints':[{'x':x,'y':y,'id':4}]})
   cdp.send('Input.dispatchTouchEvent',{'type':'touchMove','touchPoints':[{'x':x+dx*.5,'y':y+dy*.5,'id':4}]})
   cdp.send('Input.dispatchTouchEvent',{'type':'touchMove','touchPoints':[{'x':x+dx,'y':y+dy,'id':4}]})
   cdp.send('Input.dispatchTouchEvent',{'type':'touchEnd','touchPoints':[]});o['touches']+=1;o['dragCount']+=1;runfor(18)
  def snap(tag,targets=[]):
   q=last();v={'tag':tag,'frame':q,'rawSHA':sha(raw()),'measured':measure(),'controls':targets};o['steps'].append(v);return v
  def header():
   q=last();r=json.loads(raw())['rooms'][q['room']];supply=p.evaluate('(r)=>Rules.energy(r)',r)
   return [capture(k,'header') for k in [str(json.loads(raw())['rooms'][fix['player']]['food']),f"{supply['made']}/{supply['need']}",str(r['door'])+'/90',str(r['hp'])+'/65','总图' if q['page']=='workshop' else '回己灶','暂停']]
  boot();o['measured']=measure();assert o['measured']['env']==list(insets),(o['measured'],insets);o['fixtureRawSHA']=sha(raw())
  click('继续守厨房');assert last()['page']=='workshop';start=raw()
  home=snap('workshop controls',header());o['workshop']=home['controls']
  if A.candidate:
   for r,expected in zip(o['workshop'][:4],['finance','finance','door','chef']):
    tap(r);assert last()['drawer']==expected,(expected,last()['drawer'],labels());click('关闭');assert last()['drawer'] is None
   o['actualFourStatusRoutes']=True;snap('actual status tiles route and close')
  click('暂停','header');assert last()['scenePaused'];pause=snap('pause controls',[capture('继续守厨房'),capture('声音 · 开'),capture('经典观察'),capture('保存并返回标题')]);o['pause']=pause['controls']
  p0=raw();runfor(520);assert raw()==p0
  r=capture('继续守厨房');drag(r['x']+r['w']*.45,r['y']+r['h']*.5,12,0);assert last()['scenePaused'] and raw()==p0;o['pauseDriftCancelled']=True
  click('继续守厨房');assert last()['page']=='workshop' and not last()['scenePaused']
  click('总图','header');assert last()['page']=='district';rail=[capture(v,'rail') for v in ['−','全览','＋']]
  world=snap('district controls',header()+rail);o['district']=world['controls'];oldView=last()['view']
  r=rail[2];drag(r['x']+r['w']*.42,r['y']+r['h']*.5,12,0);assert last()['page']=='district' and last()['view']==oldView,(oldView,last()['view']);o['railDriftCancelled']=True
  click('全览','rail');assert last()['view']['mode']=='fit';snap('actual fit',[capture(v,'rail') for v in ['−','聚焦','＋']])
  if A.candidate:
   q=last();rooms=[r for r in q['targets'] if 'if(travelling)' in r['fnSource'] and 'go(\'workshop\')' in r['fnSource']]
   assert len(rooms)==4,(len(rooms),q['targets'])
   def visiblePoint(r,q):
    for fy in (.45,.3,.65,.2,.8):
     for fx in (.45,.3,.65,.2,.8):
      x=r['x']+r['w']*fx;y=r['y']+r['h']*fy
      if not any(t['i']<r['i'] and t['x']<=x<t['x']+t['w'] and t['y']<=y<t['y']+t['h'] for t in q['targets']):return (x,y)
    return None
   points=[visiblePoint(r,q) for r in rooms];assert all(points),points;o['fitAllFourAccessiblePoints']=points
   rail=[capture(k,'rail') for k in ['−','聚焦','＋']];gapX=(rail[0]['x']+rail[0]['w']+rail[1]['x'])/2;gapY=rail[0]['y']+rail[0]['h']/2
   viewBefore=last()['view'];p.touchscreen.tap(gapX,gapY);o['touches']+=1;runfor(18);assert last()['view']==viewBefore and last()['page']=='district';o['railGapInert']=True
  click('＋','rail');assert last()['view']['mode']=='focus';v0=last()['view']
  q=last();x=q['origin']['x']+180*q['scale'][0];y=q['origin']['y']+(q['sceneTop']+q['sceneBottom'])/2*q['scale'][1]
  drag(x,y,30,26);v1=last()['view']
  if (v0.get('cx'),v0.get('cy'))==(v1.get('cx'),v1.get('cy')):drag(x,y,-35,-30);v1=last()['view']
  o['actualPanChanged']=(v0.get('cx'),v0.get('cy'))!=(v1.get('cx'),v1.get('cy'));assert o['actualPanChanged'] and v1['manual']
  click('−','rail');assert last()['view']['z']<v1['z'];snap('actual zoom and pan')
  if A.candidate:
   if last()['view']['mode']!='fit':click('全览','rail')
   q=last();rooms=[r for r in q['targets'] if 'if(travelling)' in r['fnSource'] and 'go(\'workshop\')' in r['fnSource']]
   ally=visiblePoint(rooms[0],q);assert ally
   p.touchscreen.tap(*ally);o['touches']+=1;runfor(18);assert last()['page']=='workshop' and last()['room']==0
   click('总图','header');assert last()['page']=='district';o['actualAllySelection']=True
  click('回己灶','header');assert last()['page']=='workshop' and last()['room']==fix['player']
  click('暂停','header');click('保存并返回标题');assert last()['page']=='title'
  exitRaw=raw();assert exitRaw==start,('rule changed',json.loads(exitRaw)['t'],json.loads(start)['t'])
  boot(True);assert raw()==exitRaw;click('继续守厨房');assert last()['page']=='workshop' and raw()==exitRaw;snap('actual reload',header())
  # Rects within actual safe CSS canvas, no overlap among distinct controls.
  for name in ('workshop','district','pause'):
   rects=o[name];q=home['frame']['canvas'];cc=[r for i,r in enumerate(rects) if not any(r['i']==v['i'] for v in rects[:i])]
   assert all(r['x']>=q['x']-.02 and r['y']>=q['y']-.02 and r['x']+r['w']<=q['x']+q['w']+.02 and r['y']+r['h']<=q['y']+q['h']+.02 for r in cc),name
  o['sameRawSHA']=sha(exitRaw);o['sameBacking']=all(a['frame']['canvas']['backing']==home['frame']['canvas']['backing'] for a in o['steps']);assert o['sameBacking']
  o['trustedTouches']+=p.evaluate('naturalTouches.filter(v=>v.trusted&&v.type==="touch").length');assert o['trustedTouches']==o['touches'] and not errors,(o['trustedTouches'],o['touches'],errors)
  o['minCSS']={k:[min(r['w'] for r in o[k]),min(r['h'] for r in o[k])] for k in ('workshop','district','pause')}
  o['functionalPass']=True;o['allPrimary44']=all(r['w']>=43.95 and r['h']>=43.95 for k in ('workshop','district','pause') for r in o[k])
  o['passed']=o['allPrimary44'] if A.candidate else True
 except Exception as e:o.update(passed=False,error=str(e)[:1400],traceback=traceback.format_exc()[-2400:])
 try:o['lastFrame']=last()
 except:pass
 finally:o['pageErrors']=errors;ctx.close()
 return o
with A.log.open('x',encoding='utf8') as f:
 def emit(v):f.write(json.dumps(v,ensure_ascii=False)+'\n');f.flush();print(json.dumps({k:x for k,x in v.items() if k not in ('steps','workshop','district','pause','lastFrame','traceback')},ensure_ascii=False)[:1900],flush=True)
 emit({'kind':'metadata','assembly':meta,'method':'Controlled lawful prior history save, actual CDP mobile insets/native touch and final target rects; exact in-memory read-only observer, virtual clock, no images/perf.'})
 with sync_playwright() as pw:
  br=pw.chromium.launch(executable_path=str(chrome),args=['--no-sandbox','--disable-gpu-shader-disk-cache','--disable-cache','--disk-cache-size=1','--media-cache-size=1'])
  try:
   for w,h in [(320,568),(390,844)]:
    if A.width and w!=A.width:continue
    for name,insets in [('zero',(0,0,0,0)),('medium',(44,4,34,4)),('extreme',(74,12,48,12))]:
     if A.inset and A.inset!=name:continue
     emit(run(br,w,h,name,insets))
  finally:br.close()
