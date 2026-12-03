"""First-run teaching flow, direct H5 touches and real rule tick; no raster output."""
from pathlib import Path
import argparse,hashlib,json,runpy,subprocess,traceback
from datetime import datetime,timezone,timedelta
from playwright.sync_api import sync_playwright
P=argparse.ArgumentParser();P.add_argument('--log',required=True,type=Path);P.add_argument('--width',type=int,choices=[320,390]);P.add_argument('--candidate',action='store_true');P.add_argument('--stage-root',type=Path,default=Path('stage-rail-restored-00912cf'));P.add_argument('--base',type=Path,default=Path('R50-restored-clean'));P.add_argument('--browser',type=Path,default=Path('R49-browser-test/chrome-headless-shell-linux64/chrome-headless-shell'));A=P.parse_args()
D=A.stage_root.resolve();BASE=A.base.resolve();ROOT=D.parent
html,meta,src=runpy.run_path(str(D/'menu-audit/assemble-lobby-status.py'))['build_sources'](BASE,D,D/'menu-audit')
sha=lambda x:hashlib.sha256(x if isinstance(x,bytes)else (x or '').encode()).hexdigest()
assert meta['screenSHA256']=='05f17a818bc92123809320ea7d6a6d10a271c2f20977b9fab07d0aaafab3c9fc' and meta['entrySHA256']=='869371887e9ed12ec6d4f1875a54a23457c4fc3d3221b94f0a8935cd0855af36' and meta['rulesSHA256']=='48c27f661f37c3eb3f772796b6021c55cf27917ca00e0ad2e8265cde96f724ae' and meta['embeddedMediaChecked']==45 and not meta['savedMedia']
screen=src['screen'];source=screen
anchor="    const q=selected || opts.reduce((a,b)=>a.price<=b.price?a:b);\n";replacement="    const q=selected || opts.reduce((a,b)=>a.price<=b.price?a:b);\n    if(drawer?.kind==='build' && drawer.room===room && !selected){\n      const step=drawer.quoteType?'返回列表→关闭':'关闭';\n      const next=q.nearDoor?'点金边':'点金格';\n      return '2/3 '+step+'→'+next+(q.shortfall?' · 差'+q.shortfall+'粮':' · 喷'+q.price+'粮');\n    }\n"
assert source.count(anchor)==1
if A.candidate: source=source.replace(anchor,replacement,1)
def probe(s):
 def edit(a,b):
  nonlocal s
  assert s.count(a)==1,(a[:100],s.count(a));s=s.replace(a,b,1)
 mark='function draw(now){';edit(mark,mark+"qaR={texts:[],paints:[],roles:[],rooms:[],cells:[],hint:null,scope:null};")
 for fn,scope in [('menu','title'),('prepareOverlay46','prepare'),('mapSelect','lobby'),('lobbyOverlay','lobbyMenu'),('sceneHint','hint'),('drawSceneDrawer','drawer')]:
  import re
  z=re.search(r'function '+fn+r'\([^)]*\)\{',s)
  mark=z.group(0); edit(mark,mark+"qaR.scope='"+scope+"';")
 mark='const {x,y,w,h}=roomOnCamera(i,project);wall(i,project,z,true);'
 edit(mark,"const {x,y,w,h}=roomOnCamera(i,project);qaR.rooms.push({i,x,y,w,h,owner:f.owners[i]});wall(i,project,z,true);")
 mark='floorMount48(x,y,cellW,cellH,selected,guide,true,!!item);'
 edit(mark,mark+"qaR.cells.push({j,x,y,selected,guide,item:item?.type??null,near:R.nearDoor(r,j)});")
 mark="fitText(35,top+19,hint,showSkip?251:315,13,'#fff2d4',650);"
 edit(mark,mark+"qaR.hint={text:hint,urgent,showSkip,teaching,top};qaR.scope=null;")
 mark='g.restore();env.frame(draw);';edit(mark,"qaR.ui={page,viewH,status:s.status,room,player:s.player,t:s.t,map:s.map,guide:s.record.firstGuide,available:page==='workshop'?firstBuildGuide.recommended(s,room):[],door:s.rooms[s.player]?.door??null,food:s.rooms[s.player]?.food??null,foes:s.cats.filter(c=>c.room===s.player&&c.hp>0).map(c=>({kind:c.kind,walk:c.walk,delay:c.delay,inside:c.inside})),drawer:sceneDrawer?{...sceneDrawer}:null,groups:showGroups,groupName,feedback,foyer:s.foyer?{time:s.foyer.time,owners:s.foyer.owners,goal:s.foyer.player.goal}:null,lobbyMenu,paused:scenePaused,state:JSON.stringify(s),buttons:buttons.map(b=>({x:b.x,y:b.y,w:b.w,h:b.h}))};"+mark)
 mark='const b=inputGuardStage3.pick(buttons,x,y,!!panInfo44(x,y));if(b){';edit(mark,mark+"qaRtap={x,y,rect:[b.x,b.y,b.w,b.h]};")
 return s
HOOK=r"""(()=>{
const p=CanvasRenderingContext2D.prototype,ft=p.fillText,di=p.drawImage;
window.qaR={texts:[],roles:[],mapArgs:[],paints:[],mapPlates:[],combatPlates:[],obstacles:[],protect:[]};window.qaRtap=null;
let main=g=>g.canvas===document.querySelector('canvas');
const rect=(m,k,x,y,w,h)=>[(m.a*x+m.c*y+m.e)*k,(m.b*x+m.d*y+m.f)*k,w*Math.abs(m.a)*k,h*Math.abs(m.d)*k];
p.fillText=function(t,x,y,...a){
 if(main(this)){const m=this.getTransform(),k=360/this.canvas.width,mm=this.measureText(String(t)),q=Math.min(1,(a[0]??Infinity)/(mm.width||1)),sz=+(this.font.match(/([\d.]+)px/)||[])[1],v=rect(m,k,x-mm.actualBoundingBoxLeft*q,y-mm.actualBoundingBoxAscent,(mm.actualBoundingBoxLeft+mm.actualBoundingBoxRight)*q,mm.actualBoundingBoxAscent+mm.actualBoundingBoxDescent),w=mm.width*q* Math.abs(m.a)*k,pt=rect(m,k,x,y,0,0);
 qaR.texts.push({text:String(t),font:sz*Math.abs(m.d)*k,fontSource:sz,ink:v,baseline:pt[1],x:pt[0]+(this.textAlign==='center'?0:['end','right'].includes(this.textAlign)?-w/2:w/2),width:w,cap:a[0]??null,compression:q,fill:this.fillStyle,scope:qaR.scope||null});}
 return ft.call(this,t,x,y,...a);
};
p.drawImage=function(im,...a){if(main(this)&&a.length===8){const [sx,sy,sw,sh,x,y,w,h]=a;if(sw>0&&sh>0)qaR.paints.push({source:[im.naturalWidth||im.width,im.naturalHeight||im.height,sx,sy,sw,sh],dest:rect(this.getTransform(),360/this.canvas.width,x,y,w,h)});}return di.call(this,im,...a)};
window.addEventListener('pointerup',e=>window.qaRpointer={trusted:e.isTrusted,kind:e.pointerType,x:e.clientX,y:e.clientY},true);
})();"""
inst=probe(source);subprocess.run(['node','--check'],input=inst,text=True,capture_output=True,check=True);entry=html.replace(screen,inst,1)
URL='http://teaching-audit.invalid/play.html'
def run(br,w):
 h=568 if w==320 else 844;r={'width':w,'height':h,'samples':[],'touches':[],'errors':[]}
 p=br.new_page(viewport={'width':w,'height':h},device_scale_factor=2,has_touch=True,is_mobile=True)
 p.route('**/*',lambda a:a.fulfill(status=200,content_type='text/html;charset=utf-8',body=entry) if a.request.url==URL else a.abort())
 p.add_init_script("(()=>{let k=654321;Math.random=()=>((k=(Math.imul(1664525,k)+1013904223)>>>0)/4294967296)})();"+HOOK)
 p.on('pageerror',lambda e:r['errors'].append(str(e)))
 try:
  p.goto(URL,wait_until='load');p.wait_for_function("Object.keys(assets).length===36&&Object.values(assets).every(a=>a.naturalWidth)&&qaR.texts.some(a=>a.text==='开始守灶')",timeout=20000)
  origin=datetime(2026,1,1,tzinfo=timezone.utc);p.clock.install(time=origin);p.clock.pause_at(origin+timedelta(seconds=1));p.clock.run_for(100)
  can=p.locator('canvas').bounding_box();sc=can['width']/360;r['canvas']=can;r['scale']=sc
  def q():return p.evaluate('qaR')
  def tap(x,y,name):
   p.evaluate('qaRtap=null');p.touchscreen.tap(can['x']+x*sc,can['y']+y*sc);p.clock.run_for(40);u=q()['ui'];r['touches'].append({'name':name,'pointer':p.evaluate('qaRpointer'),'picked':p.evaluate('qaRtap'),'page':u['page'],'guide':u['guide'],'drawer':u['drawer']})
  def label(t,scope=None):
   vals=[v for v in q()['texts']if v['text']==t and (scope is None or v['scope']==scope)];assert vals,(t,[v['text']for v in q()['texts']])
   a=vals[-1];tap(a['x'],a['baseline']-5,t)
  def sample(tag):
   z=q();u=z['ui'];u['ruleSHA']=sha(u.pop('state'));u['saveSHA']=sha(p.evaluate("localStorage.getItem('kitchen-room-v1')"));z['paintsSHA']=sha(json.dumps(z.pop('paints'),separators=(',',':'),ensure_ascii=False))
   for t in z['texts']:t['cssFont']=t['font']*sc;t['cssInk']=[v*sc for v in t['ink']]
   r['samples'].append(dict(tag=tag,**z));return z
  sample('fresh title');label('开始守灶');sample('prepare');label('选房入座','prepare');a=sample('lobby')
  rr=next(rr for rr in a['rooms'] if not rr['owner'])
  x=(max(0,rr['x'])+min(360,rr['x']+rr['w']))/2;y=(max(54,rr['y'])+min(a['ui']['viewH']-28,rr['y']+rr['h']))/2
  tap(x,y,'actual room center')
  for i in range(20):
   if q()['ui']['page']=='workshop':break
   p.clock.run_for(250)
  a=sample('defense entry');assert a['ui']['page']=='workshop' and a['ui']['guide']=='edge' and any(c['guide']for c in a['cells'])
  wrong=next(c for c in a['cells'] if not c['near'] and not c['guide'] and c['item'] is None)
  tap(wrong['x'],wrong['y'],'wrong unmarked slot');a=sample('wrong list');assert a['ui']['drawer']['slot']==wrong['j'] and a['ui']['guide']=='edge';print(w,'wrong list',a['hint'],[i['text']for i in a['texts']if i['scope']=='drawer'],flush=True)
  # Intentionally preview a real device on the wrong slot, without purchase.
  vals=[v for v in a['texts']if v['scope']=='drawer' and v['text']=='喷水器']
  if vals:
   label('喷水器','drawer');a=sample('wrong quote');print(w,'wrong quote',a['hint'],[i['text']for i in a['texts']if i['scope']=='drawer'],flush=True)
   if any(v['text']=='返回列表' and v['scope']=='drawer' for v in a['texts']):label('返回列表','drawer');sample('wrong quote back')
  label('关闭','drawer');a=sample('wrong closed');assert a['ui']['drawer'] is None and any(c['guide'] for c in a['cells'])
  marked=next(c for c in a['cells'] if c['guide']);tap(marked['x'],marked['y'],'correct gold slot');a=sample('correct list');assert a['ui']['guide']=='build'
  label('关闭','drawer');a=sample('correct closed');assert a['ui']['guide']=='edge'
  # Use real game clock, not a manufactured enemy or HP. Sparse fast-forward
  # calls each execute a real frame <=250ms (the engine's own time clamp).
  first=False;firstDoor=False;lastT=-1;door=a['ui']['door']
  for i in range(270):
   p.clock.fast_forward(250)
   z=p.evaluate('({t:qaR.ui.t,foes:qaR.ui.foes,door:qaR.ui.door,status:qaR.ui.status,hint:qaR.hint})')
   if z['status']!='live':break
   if z['hint'] and z['hint']['urgent'] and not first:
    sample('first urgent forecast');first=True
   if z['foes'] and not firstDoor:
    sample('first own arrival');firstDoor=True
   if z['door']<door:
    a=sample('first door harm');print(w,'first door',a['ui']['t'],a['hint'],a['ui']['door'],flush=True);break
  else:raise AssertionError('No actual first door harm within bounded short test')
  assert a['ui']['door']<door
  # Open a real gold cell after the first threat, inspect feedback priority.
  g=next(c for c in a['cells']if c['guide']);tap(g['x'],g['y'],'gold under threat');a=sample('threat build list')
  if any(v['text']=='喷水器' and v['scope']=='drawer' for v in a['texts']):
   label('喷水器','drawer');a=sample('threat spray quote')
   assert any(v['text']=='建造 27' and v['scope']=='drawer' for v in a['texts'])
   before=a['ui']['food'];label('建造 27','drawer');a=sample('actual first purchase');assert a['ui']['food']==before-27 and a['ui']['guide']=='done' and a['ui']['drawer'] is None and any(c['item']=='spray' for c in a['cells'])
   label('暂停');a=sample('pause after purchase');assert a['ui']['paused']
   label('保存并返回标题');a=sample('saved title');assert a['ui']['page']=='title' and a['ui']['guide']=='done'
   p.reload(wait_until='load')
   for _ in range(30):
    p.clock.run_for(100)
    if p.evaluate("Object.keys(assets).length===36&&Object.values(assets).every(a=>a.naturalWidth)&&qaR.texts.some(a=>a.text==='继续守厨房')"):break
   else:raise AssertionError('Reload failed to become ready')
   a=sample('reloaded title');assert a['ui']['guide']=='done' and a['ui']['food']==before-27
   label('继续守厨房');a=sample('resume after reload');assert a['ui']['page']=='workshop' and a['ui']['guide']=='done' and any(c['item']=='spray' for c in a['cells'])
  r['pass']=not r['errors'] and all(t['pointer']['trusted'] and t['pointer']['kind']=='touch' for t in r['touches'])
 except Exception as e:r.update(error=str(e)[:1600] or 'Assertion failed',trace=traceback.format_exc()[-1700:]);r['pass']=False
 finally:p.close()
 return r
assert A.log.resolve().parent==D/'map-audit'
with A.log.open('x',encoding='utf-8') as f,sync_playwright() as pw:
 f.write(json.dumps({'screenSHA':sha(source),'entrySHA':sha(html.replace(screen,source,1)),'candidate':A.candidate,'probeSHA':sha(inst+HOOK)},ensure_ascii=False)+'\n');f.flush()
 br=pw.chromium.launch(executable_path=str(A.browser.resolve()),args=['--no-sandbox','--disable-dev-shm-usage','--disable-gpu-shader-disk-cache','--disable-cache','--disk-cache-size=1'])
 try:
  for w in (320,390):
   if A.width not in (None,w):continue
   r=run(br,w);f.write(json.dumps(r,ensure_ascii=False,separators=(',',':'))+'\n');f.flush()
   print(w,r['pass'],len(r['samples']),r.get('error','')[:1000],flush=True)
 finally:br.close()
