"""Real CDP mobile safe insets, exact assembled game in memory.
Observes final actual target list, native trusted touches & camera state;
functional virtual time only, no screenshot/media output or user save changes."""
import argparse,hashlib,json,runpy,traceback
from pathlib import Path
from playwright.sync_api import sync_playwright
P=argparse.ArgumentParser();P.add_argument('--log',required=True,type=Path);P.add_argument('--width',type=int,choices=[320,390]);P.add_argument('--inset',choices=['zero','extreme']);P.add_argument('--skip-severe320',action='store_true');A=P.parse_args()
here=Path(__file__).resolve().parent;root=here.parents[2];d=root/'kitchen-next-20261203';stage=d/'restore-git-readable-e263e12'
original,meta,parts=runpy.run_path(str(stage/'assemble-readability.py'))['build_sources'](root/'R50-restored-clean',d/'restore-git-ui-8f2ad82',stage,game=d/'restore-git-game-22c99c9',release=d/'restore-git-release-fbe67f5',ground=d/'restore-git-ground-d1f15f9',causal=d/'restore-git-causal-dfcf8d3')
sha=lambda v:hashlib.sha256(v if isinstance(v,bytes) else v.encode()).hexdigest()
assert meta['entrySHA256']=='3e6bc7f5fd9e1d506bf01c52732f0ac252c4bc0f7fd995a2c71192458350770a'
assert sha(parts['screen'])=='3b47a2870a8de858092d2f02fe522ee06d57e7b4e13fa7f810c8d3b4024e22e0'
assert meta['embeddedMediaChecked']==45 and meta['savedMedia'] is False
source=(here/'defense-header.js').read_text();new=runpy.run_path(str(here/'r50-defense-header.py'))['adapt_screen'](parts['screen'],source)
candidate=original.replace(parts['screen'],new,1);candMeta={**meta,'screenSHA256':sha(new),'entrySHA256':sha(candidate),'entryBytes':len(candidate.encode())}
model=json.loads((d/'causal-vfx-stage8/production-flow/model-result.json').read_text());fix=next(r['pre'] for r in model['results'] if r['spec']['id']=='economy')
# Legitimate historical optional marker absence; no fabricated actor/HP/food.
fix.pop('freezeRuleVersion',None)
probe="g.restore();env.frame(draw);\n }"
observer="window.safeControlQA.capture(g,{page,room,viewH,sceneTop,sceneBottom,pageOffset,scenePaused,lobbyMenu,drawer:sceneDrawer?.kind??null,clock,view:mapViews[viewKey('def')],buttons});"
entries={}
for mode,h,scr,info in [('base',original,parts['screen'],meta),('candidate',candidate,new,candMeta)]:
 assert scr.count(probe)==1;obs=scr.replace(probe,observer+probe,1);data=h.replace(scr,obs,1).encode();info['qaEntrySHA256']=sha(data);entries[mode]=data
URL='http://defense-header-qa.invalid/play.html';chrome=root/'R49-browser-test/chrome-headless-shell-linux64/chrome-headless-shell'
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
def run(br,w,h,name,insets,mode):
 ctx=br.new_context(viewport={'width':w,'height':h},device_scale_factor=2,has_touch=True,is_mobile=True)
 ctx.add_init_script(HOOK+';'+OBS+';if(localStorage.getItem("kitchen-room-v1")===null)localStorage.setItem("kitchen-room-v1",'+json.dumps(json.dumps(fix,ensure_ascii=False))+');')
 ctx.route('**/*',lambda r:r.fulfill(status=200,content_type='text/html;charset=utf-8',body=entries[mode]) if r.request.url==URL else r.abort())
 p=ctx.new_page();cdp=ctx.new_cdp_session(p);errors=[];p.on('pageerror',lambda e:errors.append(str(e)));o={'viewport':[w,h],'mode':mode,'inset':name,'requested':insets,'steps':[],'touches':0,'dragCount':0,'trustedTouches':0}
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
  def headerText(q):return [v for v in q['labels'] if (v['y']-q['origin']['y'])/q['scale'][1]<=q['sceneTop']]
  o['ownHeaderText']=headerText(home['frame'])
  # Reading title/time is not an invisible status action. Test actual text taps.
  for label in ('铜壶工坊','101秒'):
   q=last();v=next(v for v in headerText(q) if v['t']==label);p.touchscreen.tap(v['x']+v['w']/2,v['y']-v['h']*.35);o['touches']+=1;runfor(18);assert last()['drawer'] is None and last()['page']=='workshop'
  o['titleTimeInert']=True
  if True:
   for r,expected in zip(o['workshop'][:4],['finance','finance','door','chef']):
    tap(r);assert last()['drawer']==expected,(expected,last()['drawer'],labels());click('关闭');assert last()['drawer'] is None
   o['actualFourStatusRoutes']=True;snap('actual status tiles route and close')
  q=capture('暂停','header');p.touchscreen.tap(q['x']+q['w']-1,q['y']+q['h']/2);o['touches']+=1;runfor(18);assert last()['scenePaused'];o['workshopPauseEdge']=True;pause=snap('pause controls',[capture('继续守厨房'),capture('声音 · 开'),capture('经典观察'),capture('保存并返回标题')]);o['pause']=pause['controls']
  p0=raw();runfor(520);assert raw()==p0
  r=capture('继续守厨房');drag(r['x']+r['w']*.45,r['y']+r['h']*.5,12,0);assert last()['scenePaused'] and raw()==p0;o['pauseDriftCancelled']=True
  click('继续守厨房');assert last()['page']=='workshop' and not last()['scenePaused']
  q=capture('总图','header');p.touchscreen.tap(q['x']+1,q['y']+q['h']/2);o['touches']+=1;runfor(18);assert last()['page']=='district';o['overviewEdge']=True
  q=capture('暂停','header');p.touchscreen.tap(q['x']+q['w']-1,q['y']+q['h']/2);o['touches']+=1;runfor(18);assert last()['scenePaused'];click('继续守厨房');assert last()['page']=='district' and not last()['scenePaused'];o['districtPauseEdge']=True
  rail=[capture(v,'rail') for v in ['−','全览','＋']]
  world=snap('district controls',header()+rail);o['district']=world['controls'];oldView=last()['view']
  r=rail[2];drag(r['x']+r['w']*.42,r['y']+r['h']*.5,12,0);assert last()['page']=='district' and last()['view']==oldView,(oldView,last()['view']);o['railDriftCancelled']=True
  click('全览','rail');assert last()['view']['mode']=='fit';snap('actual fit',[capture(v,'rail') for v in ['−','聚焦','＋']])
  if True:
   q=last();rooms=[r for r in q['targets'] if 'if(travelling)' in r['fnSource'] and 'go(\'workshop\')' in r['fnSource']]
   assert len(rooms)==4,(len(rooms),q['targets'])
   def visiblePoint(r,q):
    for fy in (.45,.3,.65,.2,.8):
     for fx in (.45,.3,.65,.2,.8):
      x=r['x']+r['w']*fx;y=r['y']+r['h']*fy
      if not any(t['i']<r['i'] and t['x']<=x<t['x']+t['w'] and t['y']<=y<t['y']+t['h'] for t in q['targets']):return (x,y)
    return None
   points=[visiblePoint(r,q) for r in rooms];assert all(points),points;o['fitAllFourAccessiblePoints']=points
  click('＋','rail');assert last()['view']['mode']=='focus';v0=last()['view']
  q=last();x=q['origin']['x']+180*q['scale'][0];y=q['origin']['y']+(q['sceneTop']+q['sceneBottom'])/2*q['scale'][1]
  drag(x,y,30,26);v1=last()['view']
  if (v0.get('cx'),v0.get('cy'))==(v1.get('cx'),v1.get('cy')):drag(x,y,-35,-30);v1=last()['view']
  o['actualPanChanged']=(v0.get('cx'),v0.get('cy'))!=(v1.get('cx'),v1.get('cy'));assert o['actualPanChanged'] and v1['manual']
  click('−','rail');assert last()['view']['z']<v1['z'];snap('actual zoom and pan')
  if True:
   if last()['view']['mode']!='fit':click('全览','rail')
   q=last();rooms=[r for r in q['targets'] if 'if(travelling)' in r['fnSource'] and 'go(\'workshop\')' in r['fnSource']]
   ally=visiblePoint(rooms[0],q);assert ally
   p.touchscreen.tap(*ally);o['touches']+=1;runfor(18);assert last()['page']=='workshop' and last()['room']==0
   o['allyHeaderText']=headerText(last());snap('actual ally room header',header())
   click('总图','header');assert last()['page']=='district';o['actualAllySelection']=True
  q=capture('回己灶','header');p.touchscreen.tap(q['x']+1,q['y']+q['h']/2);o['touches']+=1;runfor(18);assert last()['page']=='workshop' and last()['room']==fix['player'];o['returnEdge']=True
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
  o['markerAbsent']='freezeRuleVersion' not in json.loads(exitRaw);assert o['markerAbsent']
  o['passed']=True
 except Exception as e:o.update(passed=False,error=str(e)[:1400],traceback=traceback.format_exc()[-2400:])
 try:o['lastFrame']=last()
 except:pass
 finally:o['pageErrors']=errors;ctx.close()
 return o
def compare(b,c):
 def minT(row,k,label):return next(v for v in row[k] if v['label']==label)
 def world(row,k):
  q=next(v['frame'] for v in row['steps'] if v['tag']==k);return q['sceneTop'],q['sceneBottom'],q['view']
 def sameText(k):
  old={v['t']:v for v in b[k]};now={v['t']:v for v in c[k]}
  missing=sorted(set(old)-set(now));shrunk=[(t,old[t]['h'],now[t]['h'],old[t]['w'],now[t]['w']) for t in old.keys()&now.keys() if now[t]['h']<old[t]['h']-.005 or now[t]['w']<old[t]['w']-.005]
  return {'missing':missing,'shrunk':shrunk,'pass':not missing and not shrunk}
 widths={k:[minT(b,k,'暂停')['w'],minT(c,k,'暂停')['w'],minT(b,k,'暂停')['h'],minT(c,k,'暂停')['h']] for k in ('workshop','district')} if b.get('passed') and c.get('passed') else {}
 q={'viewport':b['viewport'],'inset':b['inset'],'baselinePass':b.get('passed',False),'candidatePass':c.get('passed',False),'pauseWidthsHeights':widths}
 if q['baselinePass'] and q['candidatePass']:
  q.update(sameRaw=b['sameRawSHA']==c['sameRawSHA'],worldBoundsSame=world(b,'workshop controls')==world(c,'workshop controls') and world(b,'district controls')==world(c,'district controls'),ownText=sameText('ownHeaderText'),allyText=sameText('allyHeaderText'))
  q['pass']=q['sameRaw'] and q['worldBoundsSame'] and q['ownText']['pass'] and q['allyText']['pass'] and all(v[1]>v[0] and v[3]>=v[2]-.005 for v in widths.values())
 else:q['pass']=False
 return q
with A.log.open('x',encoding='utf8') as f:
 def emit(v):f.write(json.dumps(v,ensure_ascii=False)+'\n');f.flush();print(json.dumps({k:x for k,x in v.items() if k not in ('steps','workshop','district','pause','lastFrame','traceback','ownHeaderText','allyHeaderText')},ensure_ascii=False)[:1900],flush=True)
 emit({'kind':'metadata','baseline':meta,'candidate':candMeta,'method':'Paired exact Stage9 source and bounded header candidate; real CDP/touch, old optional marker absence, actual target/font/route/save evidence; controlled functional time only.'})
 with sync_playwright() as pw:
  br=pw.chromium.launch(executable_path=str(chrome),args=['--no-sandbox','--disable-gpu-shader-disk-cache','--disable-cache','--disk-cache-size=1','--media-cache-size=1'])
  try:
   for w,h in [(320,568),(390,844)]:
    if A.width and w!=A.width:continue
    for name,insets in [('zero',(0,0,0,0)),('extreme',(74,12,48,12))]:
     if A.inset and A.inset!=name:continue
     if A.skip_severe320 and w==320 and name=='extreme':continue
     b=run(br,w,h,name,insets,'base');emit(b);c=run(br,w,h,name,insets,'candidate');emit(c);emit({'kind':'pair',**compare(b,c)})
  finally:br.close()
