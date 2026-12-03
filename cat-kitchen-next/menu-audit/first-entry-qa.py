"""First-entry H5 menu audit; numeric geometry only, no raster export."""
from pathlib import Path
import argparse,hashlib,json,runpy,subprocess,traceback
from datetime import datetime,timezone,timedelta
from playwright.sync_api import sync_playwright
P=argparse.ArgumentParser();P.add_argument('--log',required=True,type=Path);P.add_argument('--width',type=int,choices=[320,390]);P.add_argument('--candidate',action='store_true');P.add_argument('--stage-root',type=Path,default=Path('stage-rail-restored-00912cf'));P.add_argument('--base',type=Path,default=Path('R50-restored-clean'));P.add_argument('--browser',type=Path,default=Path('R49-browser-test/chrome-headless-shell-linux64/chrome-headless-shell'));A=P.parse_args()
D=A.stage_root.resolve();BASE=A.base.resolve();ROOT=D.parent
html,meta,src=runpy.run_path(str(D/'hud-audit/assemble-header-title.py'))['build_sources'](BASE,D,D/'hud-audit')
sha=lambda x:hashlib.sha256(x if isinstance(x,bytes)else (x or '').encode()).hexdigest()
assert meta['screenSHA256']=='040a31be471072d01a1f9dcc219e417b03af4de0e0a606f996e8f5d2cde4834f' and meta['entrySHA256']=='e8b3863971510e76240fc4c8281fd68e364b17773140c3381200b3103186637a' and meta['rulesSHA256']=='48c27f661f37c3eb3f772796b6021c55cf27917ca00e0ad2e8265cde96f724ae' and meta['embeddedMediaChecked']==45 and not meta['savedMedia']
screen=src['screen'];source=screen
anchor="function mapStatusY44(y,b,t){if(page==='district'&&mapViews.def.mode==='focus'){";replacement="function mapStatusY44(y,b,t){if(page==='mapSelect'||page==='district'&&mapViews.def.mode==='focus'){"
assert source.count(anchor)==1
if A.candidate: source=source.replace(anchor,replacement,1)
def probe(s):
 def edit(a,b):
  nonlocal s
  assert s.count(a)==1,(a[:100],s.count(a));s=s.replace(a,b,1)
 mark='function draw(now){';edit(mark,mark+"qaR={texts:[],paints:[],roles:[],rooms:[],scope:null};")
 for fn,scope in [('menu','title'),('prepareOverlay46','prepare'),('chapterBook','chapter'),('mapSelect','lobby'),('lobbyOverlay','lobbyMenu')]:
  mark='function '+fn+'(){';edit(mark,mark+"qaR.scope='"+scope+"';")
 mark='const {x,y,w,h}=roomOnCamera(i,project);wall(i,project,z,true);'
 edit(mark,"const {x,y,w,h}=roomOnCamera(i,project);qaR.rooms.push({i,x,y,w,h,owner:f.owners[i]});wall(i,project,z,true);")
 mark='g.restore();env.frame(draw);';edit(mark,"qaR.ui={page,viewH,status:s.status,room,player:s.player,t:s.t,map:s.map,foyer:s.foyer?{time:s.foyer.time,owners:s.foyer.owners,goal:s.foyer.player.goal}:null,lobbyMenu,prepare:page==='prepare'?prepare46:null,chapterPage,chapter:s.chapterRun?.id??null,state:JSON.stringify(s),buttons:buttons.map(b=>({x:b.x,y:b.y,w:b.w,h:b.h}))};"+mark)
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
URL='http://menu-audit.invalid/play.html'
def run(br,w,route):
 h=568 if w==320 else 844;r={'width':w,'height':h,'route':route,'samples':[],'touches':[],'errors':[]}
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
   p.evaluate('qaRtap=null');p.touchscreen.tap(can['x']+x*sc,can['y']+y*sc);p.clock.run_for(40);u=q()['ui'];r['touches'].append({'name':name,'pointer':p.evaluate('qaRpointer'),'picked':p.evaluate('qaRtap'),'page':u['page'],'status':u['status']})
  def label(t,scope=None):
   vals=[v for v in q()['texts']if v['text']==t and (scope is None or v['scope']==scope)];assert vals,(t,[v['text']for v in q()['texts']])
   a=vals[-1];tap(a['x'],a['baseline']-5,t)
  def sample(tag):
   z=q();u=z['ui'];u['ruleSHA']=sha(u.pop('state'));u['saveSHA']=sha(p.evaluate("localStorage.getItem('kitchen-room-v1')"));z['paintsSHA']=sha(json.dumps(z.pop('paints'),separators=(',',':'),ensure_ascii=False))
   for t in z['texts']:t['cssFont']=t['font']*sc;t['cssInk']=[v*sc for v in t['ink']]
   r['samples'].append(dict(tag=tag,**z));return z
  def goto_lobby_resume():
   label('菜单');a=sample('lobby menu');assert a['ui']['lobbyMenu']
   label('返回标题','lobbyMenu');a=sample('title return');assert a['ui']['page']=='title'
   label('继续选房');a=sample('lobby resume');assert a['ui']['page']=='mapSelect'
  a=sample('fresh title');assert a['ui']['page']=='title'
  if route=='chapter':
   label('章节手记');a=sample('chapter first');assert a['ui']['page']=='campaign'
   label('下一页');a=sample('chapter page 2');assert a['ui']['chapterPage']==1
   label('下一页');a=sample('chapter page 3');assert a['ui']['chapterPage']==2
   label('下一页');a=sample('chapter last');assert a['ui']['chapterPage']==3
   label('返回标题');sample('chapter back')
   label('章节手记');a=sample('chapter reopen');assert a['ui']['chapterPage']==0
   label('未解锁 · 先过前章');a=sample('chapter locked');assert a['ui']['page']=='campaign'
   label('当前章 · 开始挑战');a=sample('chapter lobby');assert a['ui']['page']=='mapSelect' and a['ui']['chapter']==0
   goto_lobby_resume()
  else:
   label('开始守灶');a=sample('prepare default');assert a['ui']['page']=='prepare'
   label('经典守房','prepare');sample('prepare classic')
   label('护送伙伴','prepare');sample('prepare escort')
   label('追香巡灶','prepare');a=sample('prepare trail')
   for t in ('进阶','新手'):
    if any(v['text']==t and v['scope']=='prepare' for v in a['texts']):label(t,'prepare');a=sample('difficulty '+t)
   label('›','prepare');sample('map next');label('‹','prepare');sample('map previous')
   label('返回','prepare');a=sample('prepare cancel');assert a['ui']['page']=='title'
   label('开始守灶');sample('prepare reopen');label('选房入座','prepare');a=sample('lobby start');assert a['ui']['page']=='mapSelect'
   goto_lobby_resume()
  a=sample('lobby now');label('全览','lobby');sample('lobby fit');label('聚焦','lobby');a=sample('lobby focus');rr=next(rr for rr in a['rooms'] if not rr['owner'])
  x=(max(0,rr['x'])+min(360,rr['x']+rr['w']))/2;y=(max(54,rr['y'])+min(a['ui']['viewH']-28,rr['y']+rr['h']))/2
  tap(x,y,'actual room center');a=sample('room aim');assert a['ui']['page']=='workshop' or (a['ui']['page']=='mapSelect' and a['ui']['foyer']['goal']==rr['i']+3)
  for i in range(20):
   if q()['ui']['page']=='workshop':break
   p.clock.run_for(250)
  a=sample('defense entry');assert a['ui']['page']=='workshop' and a['ui']['status']=='live'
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
   for route in ('prepare','chapter'):
    r=run(br,w,route);f.write(json.dumps(r,ensure_ascii=False,separators=(',',':'))+'\n');f.flush()
    print(w,route,r['pass'],len(r['samples']),r.get('error','')[:1000],flush=True)
 finally:br.close()
