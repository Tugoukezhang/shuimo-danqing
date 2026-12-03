"""Actual Stage6/7 recovered H5 touch QA; no game state injection or media output.
Tests retained map navigation, hit priority, save/reload, legal migration.
All HTML and test probes exist only in memory. Numeric/text logs only."""
from pathlib import Path
import argparse,hashlib,json,re,runpy,traceback,math
from datetime import datetime,timezone,timedelta
from playwright.sync_api import sync_playwright
P=argparse.ArgumentParser();P.add_argument('--release-dir',type=Path,required=True);P.add_argument('--expected-json',required=True);P.add_argument('--log',type=Path,required=True);P.add_argument('--width',type=int,choices=(320,390));P.add_argument('--map',type=int,choices=(0,9,18));P.add_argument('--safe',action='store_true');A=P.parse_args()
D=Path(__file__).resolve().parent;ROOT=D.parents[2];K=ROOT/'kitchen-next-20261203';B=ROOT/'R50-restored-clean';C=K/'restore-git-ui-8f2ad82';G=K/'restore-git-game-22c99c9';release=A.release_dir.resolve();expected=json.loads(A.expected_json)
sha=lambda x:hashlib.sha256(x.encode() if isinstance(x,str) else x).hexdigest()
# Stage7's verified composer can call Stage6 with its own explicit locks.
if (release/'assemble-ground-effects.py').is_file():
 build=runpy.run_path(str(release/'assemble-ground-effects.py'))['build_sources'];html,meta,components=build(B,C,release,game=G,release=K/'restore-git-release-fbe67f5')
elif (release/'assemble-release.py').is_file():
 html,meta,components=runpy.run_path(str(release/'assemble-release.py'))['build_sources'](B,C,release,game=G)
else:raise ValueError('No exact recovered composer available')
assert set(expected)=={'screenSHA256','rulesSHA256','entrySHA256','hostSHA256','nativeSHA256'} and all(meta[k]==v for k,v in expected.items()),{k:meta.get(k) for k in expected}
old=components['screen'];assert sha(old)==expected['screenSHA256'] and sha(html)==expected['entrySHA256'];probe=old
def sub_in(fn,a,b):
 global probe
 i=probe.index('function '+fn+'(');j=probe.find('\n function ',i+2);j=len(probe) if j<0 else j;part=probe[i:j];assert part.count(a)==1,(fn,a);probe=probe[:i]+part.replace(a,b,1)+probe[j:]
# Exact actual matrices and model feet/room targets; no use of guessed geometry.
proj="{mode:mapViews[viewKey('def')].mode,z:project.z,center:[mapViews[viewKey('def')].cx,mapViews[viewKey('def')].cy],clip:[0,sceneTop,360,sceneBottom],nodes:activeLayout.nodes.map(project),rooms:worlds.map(w=>{const a=project(w),b=project({x:w.x+w.w,y:w.y+w.h});return {rect:[a.x,a.y,b.x-a.x,b.y-a.y],center:project({x:w.x+w.w/2,y:w.y+w.h/2}),gate:project(w.gate),chef:project(w.chef)}})}"
a='const project=overviewCamera(),z=project.z;';sub_in('mapSelect',a,a+'qa7.world='+proj+';qa7.world.foyer={owners:[...f.owners],player:{at:f.player.at,next:f.player.next,goal:f.player.goal},time:f.time};')
a='const trail=R.trailActive(s),travelling=R.trailTravelling(s),project=overviewCamera(),z=project.z;';sub_in('district',a,a+'qa7.world='+proj+';if(travelling){const p=R.retreatPosition(s,Math.min(1,clock/1000));if(p)qa7.world.travelFoot=project(p);qa7.world.ruleFoot=p;}')
a='  const r=s.rooms[room],world=worlds[room],project=camera(room);';sub_in('workshop',a,a+'qa7.cook=project(world.chef);')
a='g.restore();env.frame(draw);';assert probe.count(a)==1
probe=probe.replace(a,"qa7.ui={page,room,status:s.status,map:s.map,player:s.player,t:s.t,clock,sceneTop,sceneBottom,scenePaused,lobbyMenu,feedback,guide:s.record.firstGuide,prep:page==='prepare'&&prepare46?{...prepare46}:null,trail:s.trail?{occupancy:[...s.trail.occupancy||[]],movesUsed:s.trail.movesUsed,travel:s.trail.travel?{...s.trail.travel}:null}:null,rooms:s.rooms.map(r=>({food:r.food,hp:r.hp,door:r.door})),targets:buttons.map(b=>({x:b.x,y:b.y+pageOffset,w:b.w,h:b.h,custom:!!b.hit}))};qa7.raw=JSON.stringify(s);"+a,1)
html=html.replace(old,probe,1).encode()
HOOK=r"""(()=>{const C=CanvasRenderingContext2D.prototype,f=C.fillText,r=C.fillRect,main=g=>g.canvas===document.querySelector('canvas');window.qa7={labels:[],frames:0};window.touch7=[];C.fillRect=function(x,y,w,h){if(main(this)&&x===0&&y===0&&w===this.canvas.width&&h===this.canvas.height)qa7={labels:[],frames:qa7.frames+1};return r.call(this,x,y,w,h)};C.fillText=function(t,x,y,...a){if(main(this)){const m=this.getTransform(),k=360/this.canvas.width,w=Math.min(this.measureText(t).width,a[0]??Infinity)*Math.abs(m.a)*k;qa7.labels.push({t:String(t),x:(x*m.a+y*m.c+m.e)*k+(this.textAlign==='center'?0:['end','right'].includes(this.textAlign)?-w/2:w/2),y:(x*m.b+y*m.d+m.f)*k})}return f.call(this,t,x,y,...a)};for(const k of ['pointerdown','pointerup'])document.addEventListener(k,e=>touch7.push({k,trusted:e.isTrusted,type:e.pointerType}),true);})();"""
URL='http://retained-map7.invalid/play.html';chrome=ROOT/'R49-browser-test/chrome-headless-shell-linux64/chrome-headless-shell'
def stable(v):
 u=v['ui'];tr=u.get('trail') or {};m=tr.get('travel');f=(v.get('world') or {}).get('foyer');return {'map':u['map'],'owner':u['player'],'status':u['status'],'occupancy':tr.get('occupancy'),'travel':{k:m.get(k) for k in ('at','next','goal','from','to','locked','arrived')} if m else None,'foyerGoal':f['player']['goal'] if f else None}
def route(v):
 u=v['ui'];tr=(u.get('trail') or {}).get('travel');return [u['map'],u['player'],(u.get('trail') or {}).get('occupancy'),[tr.get(k) for k in ('from','to','goal','locked','arrived')] if tr else None]
def run(browser,w,m):
 h=568 if w==320 else 844;p=browser.new_page(viewport={'width':w,'height':h},device_scale_factor=2,is_mobile=True,has_touch=True);session=p.context.new_cdp_session(p)
 o={'kind':'case','viewport':[w,h],'map':m,'safe':A.safe,'samples':[],'actions':[],'errors':[],'negative':[],'pass':False}
 p.route('**/*',lambda r:r.fulfill(status=200,content_type='text/html;charset=utf-8',body=html) if r.request.url==URL else r.abort());p.add_init_script(HOOK);p.on('pageerror',lambda e:o['errors'].append(str(e)))
 try:
  if A.safe:session.send('Emulation.setSafeAreaInsetsOverride',{'insets':{'top':44,'right':4,'bottom':34,'left':4}})
  p.goto(URL,wait_until='load');p.wait_for_function("qa7.ui&&Object.values(assets).every(a=>a.naturalWidth)",timeout=20000)
  base=datetime(2026,1,1,tzinfo=timezone.utc);p.clock.install(time=base);p.clock.pause_at(base+timedelta(seconds=1));p.clock.run_for(100)
  box=p.locator('canvas').bounding_box();sc=box['width']/360;o['canvas']=box;o['logicalScale']=sc
  if A.safe:assert box['y']>=43.9 and box['y']+box['height']<=h-34+.1 and box['x']>=4-.1 and box['x']+box['width']<=w-4+.1,box
  def f():return p.evaluate('qa7')
  def tick(ms=34):p.clock.run_for(ms)
  def labels():return [v['t'] for v in f()['labels']]
  def snap(tag):
   v=f();raw=v.pop('raw');v['rawSHA']=sha(raw);v['tag']=tag;v['stateCheck']=stable(v);o['samples'].append(v);return v
  def point(x,y):return {'x':box['x']+x*sc,'y':box['y']+y*sc}
  def tap(x,y,name,ms=34):
   pp=point(x,y);p.touchscreen.tap(pp['x'],pp['y']);o['actions'].append({'label':name,'xy':[x,y]});tick(ms)
  def label(t,ms=34):
   q=[v for v in f()['labels'] if v['t']==t];assert q,(t,labels());v=q[-1];x,y=v['x'],v['y']-4;hit=next((b for b in f()['ui']['targets'] if b['x']<=x<=b['x']+b['w'] and b['y']<=y<=b['y']+b['h']),None);assert hit,(t,x,y);tap(x,y,t,ms);o['actions'][-1]['hit']=hit
  def click_room(i,name):
   v=f();r=v['world']['rooms'][i];x,y=r['center']['x'],r['center']['y'];clip=v['world']['clip'];assert clip[0]<x<clip[2] and clip[1]<y<clip[3],(i,r,clip);assert not(x>=203 and y>=clip[3]-45),(i,r,clip);tap(x,y,name,16)
  def fit():
   if f()['world']['mode']!='fit':label('全览',16)
   assert f()['world']['mode']=='fit',f()['world']
  def drag(start,end):
   session.send('Input.dispatchTouchEvent',{'type':'touchStart','touchPoints':[dict(point(*start),id=0)]});tick(16)
   for k in range(1,5):
    a=[start[j]+(end[j]-start[j])*k/4 for j in range(2)];session.send('Input.dispatchTouchEvent',{'type':'touchMove','touchPoints':[dict(point(*a),id=0)]});tick(16)
   session.send('Input.dispatchTouchEvent',{'type':'touchEnd','touchPoints':[]});tick(16);o['actions'].append({'label':'trusted drag','xy':[start,end]})
  assert f()['ui']['page']=='title';label('开始守灶');label('追香巡灶');label('新手')
  # Every theme selection is through existing real prepare arrows, not model seeding.
  current=f()['ui']['prep']['map'];delta=(m-current)%27
  for _ in range(min(delta,27-delta)):label('›' if delta<=13 else '‹',16)
  assert f()['ui']['prep']['map']==m;snap('prepared selected actual map');label('选房入座',16)
  p.wait_for_function("Object.values(assets).every(a=>a.naturalWidth)",timeout=20000);tick(34)
  assert f()['ui']['page']=='mapSelect' and f()['ui']['map']==m;fit();before=snap('fit lobby actual world')
  target=before['world']['foyer']['player']['goal'];label('＋',16);label('＋',16);assert f()['world']['mode']=='focus' and f()['world']['foyer']['player']['goal']==target
  v=snap('zoom rail priority no room goal mutation');c=v['world']['center'];drag([100,170],[265,325]);v2=snap('pan release no room goal mutation');assert v2['world']['foyer']['player']['goal']==target
  if math.hypot(v2['world']['center'][0]-c[0],v2['world']['center'][1]-c[1])<.01:
   drag([260,330],[80,140]);v2=snap('reverse pan no room goal mutation');assert v2['world']['foyer']['player']['goal']==target
  assert math.hypot(v2['world']['center'][0]-c[0],v2['world']['center'][1]-c[1])>.01,'pan did not move actual camera'
  fit();v=f();owners=v['world']['foyer']['owners'];owner=3 if not owners[3] else next(i for i,x in enumerate(owners) if not x);click_room(owner,'actual free room '+str(owner));assert f()['world']['foyer']['player']['goal']==owner+3
  for _ in range(90):
   if f()['ui']['page']=='workshop':break
   tick(96)
  # mapSelect can legally switch page after its draw has already begun; wait
  # for the next real workshop paint rather than using an empty target table.
  if not f().get('cook'):tick(16)
  v=snap('actual owner seated');assert v['ui']['page']=='workshop' and v['ui']['player']==owner and v['ui']['room']==owner
  occ=v['ui']['trail']['occupancy'];ally=next(i for i,x in enumerate(occ) if x=='helper');vacant=next(i for i,x in enumerate(occ) if x=='vacant');o.update(owner=owner,ally=ally,vacant=vacant)
  label('总图',16);fit();p0=route(f());click_room(ally,'actual allied room '+str(ally));v=snap('allied room view no ownership mutation');assert v['ui']['page']=='workshop' and v['ui']['room']==ally and route(v)==p0
  label('总图',16);label('回己灶',16);v=snap('return actual own room');assert v['ui']['room']==owner and v['ui']['player']==owner and v['ui']['page']=='workshop' and route(v)==p0
  cup=v['cook'];tap(cup['x'],cup['y']-25,'actual owned chef body');entry=next(t for t in labels() if t.startswith('撤离厨房 · '));label(entry,16);label('确认撤离',16)
  v=snap('actual migration confirmed');assert v['ui']['page']=='district' and v['ui']['trail']['travel']['from']==owner and (v['ui']['trail']['travel']['to'] is None or v['ui']['trail']['travel']['to']<0)
  label('找空灶',16);v=snap('actual legal fit vacancy');assert v['world']['mode']=='fit';p1=route(v)
  click_room(owner,'abandoned owner invalid');v=snap('abandoned denial');assert route(v)==p1 and '不可回返' in v['ui']['feedback'],v['ui']['feedback']
  click_room(ally,'helper room invalid');v=snap('ally denial');assert route(v)==p1 and '队友房不可前往' in v['ui']['feedback'],v['ui']['feedback']
  click_room(vacant,'actual reserve destination '+str(vacant));v=snap('valid migration target');assert v['ui']['trail']['travel']['to']==vacant
  # Save immediately using existing UI, then real browser navigation reload.
  label('暂停',16);label('保存并返回标题',16);v=snap('title with pending legal migration');assert v['ui']['page']=='title';saved=p.evaluate("JSON.parse(localStorage.getItem('kitchen-room-v1'))");savedCheck={'map':saved['map'],'player':saved['player'],'to':saved['trail']['travel']['to'],'goal':saved['trail']['travel']['goal'],'occupancy':saved['trail']['occupancy'],'t':saved['t']};assert savedCheck['to']==vacant;o['savedSHA']=sha(json.dumps(saved,ensure_ascii=False,separators=(',',':')));o['savedCheck']=savedCheck
  o['touchesBeforeReload']=p.evaluate('touch7');p.reload(wait_until='load');tick(100);v=snap('reloaded title');assert v['ui']['page']=='title';assert v['ui']['map']==m and v['ui']['player']==owner and v['ui']['trail']['travel']['to']==vacant and v['ui']['trail']['travel']['goal']==savedCheck['goal'];label('继续守厨房',16);v=snap('resume pending migration survey');assert v['ui']['page']=='district' and v['world']['mode']=='fit' and v['ui']['trail']['travel']['to']==vacant
  for _ in range(240):
   v=f();
   if v['ui']['page']=='workshop':break
   assert v['ui']['status']=='live';tick(48)
  if not f().get('cook'):tick(16)
  v=snap('actual completed migration');assert v['ui']['page']=='workshop' and v['ui']['player']==vacant and v['ui']['room']==vacant and not v['ui']['trail']['travel'];assert v['ui']['trail']['occupancy'][vacant]=='player' and v['ui']['trail']['occupancy'][owner]=='vacant'
  label('总图',16);label('回己灶',16);v=snap('return new ownership after migration');assert v['ui']['player']==vacant and v['ui']['room']==vacant
  o['touchesAfterReload']=p.evaluate('touch7');events=o['touchesBeforeReload']+o['touchesAfterReload'];o['trustedUps']=sum(x['k']=='pointerup' and x['trusted'] and x['type']=='touch' for x in events);assert o['trustedUps']==len(o['actions']),(o['trustedUps'],len(o['actions']))
  o['pass']=not o['errors'];o['terminalCheck']=stable(v)
 except Exception as e:
  o.update(error=str(e)[:900],traceback=traceback.format_exc()[-1500:]);
  try:v=f();v.pop('raw',None);o['last']=v
  except Exception:pass
 finally:p.close()
 return o
assert A.log.resolve().parent==D and A.log.suffix=='.jsonl'
with A.log.open('x',encoding='utf-8') as log:
 def emit(o):print(json.dumps(o,ensure_ascii=False),file=log,flush=True)
 emit({'kind':'source','lock':expected,'actualScreen':sha(old),'probe':sha(probe+HOOK),'release':release.name})
 with sync_playwright() as pw:
  browser=pw.chromium.launch(executable_path=str(chrome),args=['--no-sandbox','--disable-dev-shm-usage','--disable-gpu-shader-disk-cache','--disable-cache','--disk-cache-size=1','--media-cache-size=1'])
  try:
   for w,m in ([(A.width,A.map)] if A.width and A.map is not None else [(320,0),(390,18)]):
    r=run(browser,w,m);emit(r);print(w,m,r['pass'],r.get('owner'),r.get('vacant'),r.get('trustedUps'),r.get('error',''),flush=True)
  finally:browser.close()
