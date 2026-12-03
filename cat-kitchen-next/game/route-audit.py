"""Native-touch audit of actual menus and representative page/overlay states.
Exact owner-held source is assembled in memory. Observer only; no rules/state
writes, no screenshots, source/asset copies, or saved embedded entry.
"""
from pathlib import Path
import argparse,hashlib,runpy,re,json,traceback
from playwright.sync_api import sync_playwright
ap=argparse.ArgumentParser()
ap.add_argument('--checkout',type=Path,required=True)
ap.add_argument('--stage4',type=Path)
ap.add_argument('--entry-sha',required=True)
ap.add_argument('--screen-sha',required=True)
ap.add_argument('--width',type=int,choices=[320,390])
ap.add_argument('--case',choices=['menubook','mapchapter','cats','legacy','workshop'])
ap.add_argument('--log',type=Path,required=True)
A=ap.parse_args()
here=Path(__file__).resolve().parent;root=here.parents[1];base=root/'R50-restored-clean';checkout=A.checkout.resolve()
if A.stage4:
 stage=A.stage4.resolve();entry,meta,parts=runpy.run_path(str(stage/'assemble-game.py'))['build_sources'](base,checkout,stage)
else:
 entry,meta,parts=runpy.run_path(str(checkout/'ui/assemble-ui.py'))['build_sources'](base,checkout,checkout/'ui')
assert meta['screenSHA256']==A.screen_sha and meta['entrySHA256']==A.entry_sha,meta
s=parts['screen']
anchor='  g.restore();env.frame(draw);'
assert s.count(anchor)==1 and entry.count(s)==1
# Observer records private screen-local selections after normal rendering, without
# altering any game action or data. All actual controls below use native touch.
observer="""  if(typeof window!=='undefined')window.routeAuditScene={page,room,slot,sStatus:s.status,player:s.player,
    map:s.map,prepareMap:prepare46?.map??null,chapterPage,journalChapter,devicePage,catPage,selectedGroup,bookCats,
    wardrobePage,wardrobePose,outfit:s.record.outfit??0,nightChoice46,realtimePick,lobbyMenu,scenePaused,drawer:sceneDrawer?.kind??null};
"""
html=entry.replace(s,s.replace(anchor,observer+anchor,1),1).encode()
CHROME=root/'R49-browser-test/chrome-headless-shell-linux64/chrome-headless-shell';URL='http://stage4-route-audit.invalid/play.html'
HOOK=r"""(()=>{const C=CanvasRenderingContext2D.prototype,fr=C.fillRect,ft=C.fillText,P=Array.prototype.push;
 window.auditFrame={labels:[],targets:[],active:null};window.auditTouches=[];
 const main=g=>g.canvas===document.querySelector('canvas');
 function rect(g,x,y,w,h){const m=g.getTransform(),b=g.canvas.getBoundingClientRect(),kx=b.width/g.canvas.width,ky=b.height/g.canvas.height;return {x:b.x+(m.a*x+m.c*y+m.e)*kx,y:b.y+(m.b*x+m.d*y+m.f)*ky,w:Math.abs(m.a*w)*kx,h:Math.abs(m.d*h)*ky}}
 C.fillRect=function(x,y,w,h){if(main(this)&&x===0&&y===0&&w===this.canvas.width&&h===this.canvas.height)auditFrame={labels:[],targets:[],active:null};return fr.call(this,x,y,w,h)};
 C.fillText=function(t,x,y,...a){if(main(this)){const n=Math.min(this.measureText(t).width,a[0]??Infinity),cx=x+(this.textAlign==='center'?-n/2:['right','end'].includes(this.textAlign)?-n:0),f=parseFloat((this.font.match(/[0-9.]+px/)||['0'])[0]);P.call(auditFrame.labels,{t:String(t),...rect(this,cx,y,n,f)})}return ft.call(this,t,x,y,...a)};
 Array.prototype.push=function(...a){const q=a[0];if(a.length===1&&q&&typeof q.fn==='function'&&['x','y','w','h'].every(k=>Number.isFinite(q[k]))){const c=document.querySelector('canvas');if(c){if(auditFrame.active!==this){auditFrame.active=this;auditFrame.targets=[]}P.call(auditFrame.targets,{...rect(c.getContext('2d'),q.x,q.y,q.w,q.h),custom:typeof q.hit==='function'});}}return P.apply(this,a)};
 document.addEventListener('pointerup',e=>P.call(auditTouches,{trusted:e.isTrusted,type:e.pointerType}),true);
})()"""
OUTFITS=['田园围裙','鼠尾草领巾','莓果披肩','面包师护袖','茶园背带裙','靛蓝围腰','蜂蜜烤炉手套','栗色口袋裙','蓝印领结','稻穗胸针','湖蓝双袋围裙','烤栗围脖','星纹护腕']
sha=lambda x:hashlib.sha256(x.encode()).hexdigest() if x else None
def run(br,w,h,case):
 c=br.new_context(viewport={'width':w,'height':h},device_scale_factor=2,has_touch=True)
 c.add_init_script(HOOK);c.route('**/*',lambda r:r.fulfill(status=200,content_type='text/html;charset=utf-8',body=html) if r.request.url==URL else r.abort())
 p=c.new_page();errors=[];p.on('pageerror',lambda e:errors.append(str(e)))
 o={'case':case,'viewport':[w,h],'steps':[],'touches':0,'pages':[]}
 try:
  p.goto(URL,wait_until='domcontentloaded');p.wait_for_function('Object.values(assets).every(v=>v.naturalWidth)',timeout=30000)
  p.clock.install();p.clock.pause_at(p.evaluate('Date.now()/1000')+.8);p.clock.run_for(90)
  def scene():return p.evaluate('routeAuditScene')
  def frame():return p.evaluate('({labels:auditFrame.labels,targets:auditFrame.targets})')
  def names():return [v['t'] for v in frame()['labels']]
  def check(name):
   sc=scene();assert sc['page']==name,(name,sc,names());o['pages'].append(name)
  def tap(x,y):
   assert .0<=x<w and .0<=y<h,(x,y)
   p.touchscreen.tap(x,y);o['touches']+=1;p.clock.run_for(42)
  def center(r):tap(r['x']+r['w']/2,r['y']+r['h']/2)
  def click(label,substring=False,prefer='last'):
   fr=frame();ls=[q for q in fr['labels'] if (label in q['t'] if substring else label==q['t'])]
   opts=[]
   for q in ls:
    x=q['x']+q['w']/2;y=q['y']-q['h']*.35
    ts=[r for r in fr['targets'] if r['x']<=x<r['x']+r['w'] and r['y']<=y<r['y']+r['h']]
    if ts:opts.append((q,min(ts,key=lambda r:r['w']*r['h'])))
   assert opts,('no actual target',label,scene(),names(),fr['targets'])
   q,r=opts[-1 if prefer=='last' else 0];center(r)
  def snap(tag):
   raw=p.evaluate("localStorage.getItem('kitchen-room-v1')")
   o['steps'].append({'tag':tag,'scene':scene(),'labels':names(),'rawSHA':sha(raw)})
  def advance(ms):
   for _ in range(ms//100):p.clock.fast_forward(100)
  cats=p.evaluate('Rules.cats');dev=p.evaluate('Object.values(Rules.devices).map(v=>v.name)');chap=p.evaluate('Rules.campaign.map(v=>v.name)');themes=p.evaluate('Rules.chapters')
  check('title')
  if case=='menubook':
   click('衣橱');check('wardrobe')
   for i,n in enumerate(OUTFITS):
    if i==9:click('下一页')
    click(n);assert scene()['outfit']==i,(i,scene(),n);snap('outfit '+str(i))
   for j in range(4):
    click('动作 ·',True);assert scene()['wardrobePose']==(j+1)%4;snap('pose '+str((j+1)%4))
   click('返回大厅');check('title')
   click('厨房图鉴');check('book')
   seen=set()
   for j in range(30):
    seen.update(set(names())&set(dev));snap('facility page '+str(scene()['devicePage']))
    if j==0:
     name=next(x for x in names() if x in dev);click(name);check('detail');snap('facility detail '+name);click('返回');check('book')
    click('下一页')
    if scene()['devicePage']==0:break
   assert set(dev)==seen,(len(seen),set(dev)-seen);o['facilityVisible']=len(seen)
   click('筛选 ·',True);check('filters');snap('filters actual');click('返回');check('book')
   click('页目录');check('pageIndex');snap('page index');click('返回列表');check('book')
   click('守护灵');check('guardian');snap('guide-only guardian');click('返回');check('book')
   click('来猫');seen=set()
   for j in range(8):
    seen.update(set(names())&set(cats));snap('cat codex '+str(scene()['catPage']));click('下一页')
    if scene()['catPage']==0:break
   assert set(cats)==seen; o['catCodexVisible']=len(seen); click('返回');check('title')
  elif case=='mapchapter':
   click('章节手记');check('campaign');seen=set()
   for j in range(4):
    seen.update(set(names())&set(chap));snap('chapter page '+str(j))
    if j<3:click('下一页')
   assert set(chap)==seen,(len(seen),set(chap)-seen);o['chapterVisible']=len(seen)
   click('厨房备战');check('pantry');snap('daily and tool states');click('返回章节');check('campaign')
   click('地图印记');check('journal')
   for i,theme in enumerate(themes):
    click(theme);assert scene()['journalChapter']==i;snap('map journal '+str(i))
   click('返回标题');check('title');click('开始守灶');check('prepare')
   maps=[]
   for j in range(27):
    maps.append(scene()['prepareMap']);snap('prepared map '+str(maps[-1]));click('›')
   assert len(set(maps))==27 and scene()['prepareMap']==maps[0];o['mapChoices']=maps
   click('返回');check('title')
  elif case=='cats':
   click('猫咪夜访');check('nightHub');click('实时潜入');check('raidPick')
   seen=set()
   for j in range(5):
    for i,k in enumerate(cats):
     if k not in seen and k in names():
      # Some preview captions contain the already selected cat; choose its actual card.
      click(k);assert scene()['nightChoice46']==i,(k,scene());seen.add(k);snap('night cat '+k)
    if len(seen)==len(cats):break
    click('下页')
   assert seen==set(cats),(len(seen),set(cats)-seen);o['catSelected']=len(seen)
   click('开始潜入');check('night');snap('actual live night')
   click('暂停');snap('night pause')
   # Actual night pause options differ by mode; choose the displayed save/return.
   candidates=[n for n in names() if ('返回' in n or '保存' in n) and n!='返回']
   for n in candidates:
    try:click(n);break
    except AssertionError:continue
   if scene()['page']=='title':click('猫咪夜访')
   elif scene()['page']=='night':click('返回')
   check('nightHub');click('十二回合');check('raidPick');click('开始夜访');check('raid');snap('actual quick night')
   click('保存并返回');check('title')
  elif case=='legacy':
   click('开始守灶');check('prepare');click('新手');click('选房入座');check('mapSelect')
   click('菜单');snap('lobby overlay');click('经典设置');check('seat');click('全来客');check('forecast');snap('forecast');click('返回选房');check('seat')
   fr=frame();candidates=[q for q in fr['labels'] if ' 格' in q['t']]
   assert candidates;click(candidates[0]['t']);check('live');snap('legacy real seat')
   click('放大房间',True);check('room')
   fr=frame();targets=[q for q in fr['targets'] if 80<=q['w']<=130 and 35<=q['h']<=61 and q['y']>80]
   assert targets;center(targets[0]);check('shop');snap('legacy shop')
   first=next(x for x in names() if x in dev);click(first);check('detail');snap('legacy shop detail');click('返回');check('shop')
   click('返回房间');check('room');click('返回实时观察');check('live')
  elif case=='workshop':
   click('开始守灶');check('prepare');click('新手');click('选房入座');check('mapSelect')
   fr=frame();rooms=[r for r in fr['targets'] if not r['custom'] and r['w']>60 and r['h']>70];assert len(rooms)==4
   center(rooms[3])
   for j in range(80):
    if scene()['page']=='workshop':break
    advance(100)
   p.clock.run_for(70) # page flag may change in the last mapSelect paint; await the workshop's next genuine frame
   check('workshop');snap('real workshop')
   click('总图');check('district');snap('district');click('回己灶');check('workshop')
   click('暂停');assert scene()['scenePaused'];snap('pause overlay');click('保存并返回标题');check('title')
  o['trustedTouches']=p.evaluate('auditTouches.filter(v=>v.trusted&&v.type==="touch").length')
  assert o['trustedTouches']==o['touches'] and not errors
  o['passed']=True
 except Exception as e:
  o.update(passed=False,error=str(e)[:1500],traceback=traceback.format_exc()[-1800:])
  try:o['lastScene']=scene();o['lastFrame']=frame()
  except Exception:pass
 finally:o['pageErrors']=errors;c.close()
 return o
with A.log.open('x',encoding='utf8') as f:
 def emit(x):
  f.write(json.dumps(x,ensure_ascii=False)+'\n');f.flush()
  print(json.dumps({k:v for k,v in x.items() if k not in ['steps','lastScene','lastFrame','traceback']},ensure_ascii=False)[:2600],flush=True)
 emit({'kind':'metadata','assembly':meta,'observerOnly':True,'realNativeTouch':True})
 with sync_playwright() as pw:
  br=pw.chromium.launch(executable_path=str(CHROME),args=['--no-sandbox','--disable-gpu-shader-disk-cache','--disable-cache','--disk-cache-size=1','--media-cache-size=1'])
  try:
   for w,h in [(320,568),(390,844)]:
    if A.width and A.width!=w:continue
    for case in ('menubook','mapchapter','cats','legacy','workshop'):
     if not A.case or A.case==case:emit(run(br,w,h,case))
  finally:br.close()
