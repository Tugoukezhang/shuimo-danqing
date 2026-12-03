"""Chapter result and single reward actual H5 audit; numeric only."""
from pathlib import Path
import argparse,hashlib,json,runpy,subprocess,traceback
from datetime import datetime,timezone,timedelta
from playwright.sync_api import sync_playwright
P=argparse.ArgumentParser();P.add_argument('--log',required=True,type=Path);P.add_argument('--width',type=int,choices=[320,390]);P.add_argument('--candidate',action='store_true');P.add_argument('--route',choices=['won','lost']);P.add_argument('--stage-root',type=Path,default=Path('stage-rail-restored-00912cf'));P.add_argument('--base',type=Path,default=Path('R50-restored-clean'));P.add_argument('--browser',type=Path,default=Path('R49-browser-test/chrome-headless-shell-linux64/chrome-headless-shell'));A=P.parse_args()
D=A.stage_root.resolve();BASE=A.base.resolve();ROOT=D.parent
html,meta,src=runpy.run_path(str(D/'splash-audit/assemble-water-splash.py'))['build_sources'](BASE,D,D/'splash-audit')
sha=lambda x:hashlib.sha256(x if isinstance(x,bytes)else (x or '').encode()).hexdigest()
assert meta['screenSHA256']=='0935799450215d18af70a21cfbf01096dd9f8e3791e998b81ddb97b1e895a8e7' and meta['entrySHA256']=='c1a06081f47721acae18eeb63c87c989a6598e8868c45eafaf1ee0e9c61192df' and meta['rulesSHA256']=='48c27f661f37c3eb3f772796b6021c55cf27917ca00e0ad2e8265cde96f724ae' and meta['embeddedMediaChecked']==45 and not meta['savedMedia']
screen=src['screen'];source=screen
anchor="  if(chapterResult)centerLabel(19,y+268,322,chapterResult.summary,14,won?'#53694c':'#914b35');";replacement="  if(chapterResult){\n   // Rules settles the chapter reward once, before the card is drawn.\n   // Confirm the actual credited point in the existing summary row; don't add a claim action.\n   const rewarded=won&&s.credited===true&&Number.isInteger(s.pantry?.points)&&s.pantry.points>0;\n   const line=rewarded?R.campaign[s.chapterRun.id].name+' · 研习点+1 已到账':chapterResult.summary;\n   centerLabel(19,y+268,322,line,14,won?'#53694c':'#914b35');\n  }"
assert source.count(anchor)==1
if A.candidate:source=source.replace(anchor,replacement,1)

def probe(s):
 def edit(a,b):
  nonlocal s
  assert s.count(a)==1,(a[:100],s.count(a));s=s.replace(a,b,1)
 mark='function draw(now){';edit(mark,mark+"qaR={texts:[],paints:[],roles:[],rooms:[],cells:[],artRooms:[],gates:[],rolePaints:[],activeRole:null,guns:[],plan:null,hint:null,scope:null};")
 for fn,scope in [('menu','title'),('prepareOverlay46','prepare'),('mapSelect','lobby'),('lobbyOverlay','lobbyMenu'),('sceneHint','hint'),('drawSceneDrawer','drawer'),('chapterBook','chapter'),('pantryPage','pantry'),('resultCard46','result')]:
  import re
  z=re.search(r'function '+fn+r'\([^)]*\)\{',s)
  mark=z.group(0); edit(mark,mark+"qaR.scope='"+scope+"';")
 mark='const {x,y,w,h}=roomOnCamera(i,project);wall(i,project,z,true);'
 edit(mark,"const {x,y,w,h}=roomOnCamera(i,project);qaR.rooms.push({i,x,y,w,h,owner:f.owners[i]});wall(i,project,z,true);")
 mark='floorMount48(x,y,cellW,cellH,selected,guide,true,!!item);'
 edit(mark,mark+"qaR.cells.push({j,x,y,selected,guide,item:item?.type??null,level:item?.level??null,near:R.nearDoor(r,j)});")
 mark="fitText(35,top+19,hint,showSkip?251:315,13,'#fff2d4',650);"
 edit(mark,mark+"qaR.hint={text:hint,urgent,showSkip,teaching,top};qaR.scope=null;")
 # Probe actual arguments and drawImage transform, not pixels.
 def role_scope(anchor,expression):
  nonlocal s
  assert s.count(anchor)==1
  i=s.index(anchor);j=s.index('\n }',i+len(anchor))
  s=s[:j]+"\n  }finally{qaR.activeRole=qaPreviousRole;}"+s[j:]
  edit(anchor,anchor+"const qaPreviousRole=qaR.activeRole;qaR.activeRole="+expression+";qaR.roles.push(qaR.activeRole);try{")
 role_scope("function body(kind,pose,x,foot,size,face,walking,motion={}){","{type:'cat',kind,pose,x,foot,size,face,walking,age:motion.age,actionAge:motion.actionAge,hitAge:motion.hitAge,contactLead:motion.contactLead}")
 role_scope("function chefMotion(pose,x,foot,size,preview=s.record.outfit||0,mode='idle',age=0,face=1,moving=false){","{type:'chef',pose,x,foot,size,preview,mode,age,face,moving}")
 mark='function roomPainting(i,x,y,w,h,map=s.map,portrait=false){';edit(mark,mark+"if(map===0)qaR.artRooms.push({i,x,y,w,h,map,portrait});")
 mark='function gateArt(cell,x,y,w,h){';edit(mark,mark+"qaR.gates.push({cell,x,y,w,h});")
 mark='function gunArt(type,x,y,size,key,aimX,aimY,preview=0){';edit(mark,mark+"qaR.guns.push({type,x,y,size,key,aimX,aimY});")
 mark='function drawPurchasePlan(rect,actions){';edit(mark,mark+"qaR.plan={spec:rect.purchasePlan.spec,rect:{x:rect.x,y:rect.y,w:rect.w,h:rect.h},rows:rect.purchasePlan.rows};")
 mark='g.restore();env.frame(draw);';edit(mark,"qaR.ui={page,viewH,status:s.status,room,player:s.player,t:s.t,map:s.map,guide:s.record.firstGuide,chapterId:s.chapterRun?.id??null,chapterWins:s.chapterWins||[],points:s.pantry?.points||0,credits:s.credited,rounds:s.record.rounds,wins:s.record.wins,clock,contacts:(s.contacts||[]).map(c=>({room:c.room,target:c.target,kind:c.kind})),available:page==='workshop'?firstBuildGuide.recommended(s,room):[],door:s.rooms[s.player]?.door??null,food:s.rooms[s.player]?.food??null,debt:s.debt,energy:s.player>=0?R.energy(s.rooms[s.player]):null,shots:(s.shots||[]).map(v=>({room:v.room,miss:v.miss,ice:v.ice,water:v.water,slots:v.slots})),foes:s.cats.filter(c=>c.room===s.player&&c.hp>0).map(c=>({kind:c.kind,walk:c.walk,delay:c.delay,inside:c.inside})),drawer:sceneDrawer?{...sceneDrawer}:null,groups:showGroups,groupName,feedback,foyer:s.foyer?{time:s.foyer.time,owners:s.foyer.owners,goal:s.foyer.player.goal}:null,lobbyMenu,paused:scenePaused,state:JSON.stringify(s),buttons:buttons.map(b=>({x:b.x,y:b.y,w:b.w,h:b.h}))};"+mark)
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
p.drawImage=function(im,...a){if(main(this)&&a.length===8){const [sx,sy,sw,sh,x,y,w,h]=a;if(sw>0&&sh>0){const m=this.getTransform(),k=360/this.canvas.width,q={source:[im.naturalWidth||im.width,im.naturalHeight||im.height,sx,sy,sw,sh],dest:rect(m,k,x,y,w,h)};qaR.paints.push(q);if(qaR.activeRole)qaR.rolePaints.push({role:qaR.activeRole,...q,local:[x,y,w,h],matrix:[m.a*k,m.b*k,m.c*k,m.d*k,m.e*k,m.f*k]});}}return di.call(this,im,...a)};
window.addEventListener('pointerup',e=>window.qaRpointer={trusted:e.isTrusted,kind:e.pointerType,x:e.clientX,y:e.clientY},true);
})();"""
inst=probe(source);subprocess.run(['node','--check'],input=inst,text=True,capture_output=True,check=True);entry=html.replace(screen,inst,1)
URL='http://teaching-audit.invalid/play.html'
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
   p.evaluate('qaRtap=null');p.touchscreen.tap(can['x']+x*sc,can['y']+y*sc);p.clock.run_for(40);u=q()['ui'];r['touches'].append({'name':name,'pointer':p.evaluate('qaRpointer'),'picked':p.evaluate('qaRtap'),'page':u['page'],'guide':u['guide'],'drawer':u['drawer']})
  def label(t,scope=None):
   vals=[v for v in q()['texts']if v['text']==t and (scope is None or v['scope']==scope)];assert vals,(t,[v['text']for v in q()['texts']])
   a=vals[-1];tap(a['x'],a['baseline']-5,t)
  def sample(tag):
   z=q();u=z['ui'];u['ruleSHA']=sha(u.pop('state'));u['saveSHA']=sha(p.evaluate("localStorage.getItem('kitchen-room-v1')"));z['paintsSHA']=sha(json.dumps(z['paints'],separators=(',',':'),ensure_ascii=False));z['roomAtlasPaints']=[a for a in z.pop('paints')if a['source'][0:2]==[1152,1152]]
   for t in z['texts']:t['cssFont']=t['font']*sc;t['cssInk']=[v*sc for v in t['ink']]
   r['samples'].append(dict(tag=tag,**z));return z
  a=sample('fresh title');assert a['ui']['points']==0 and a['ui']['rounds']==0
  label('章节手记','title');a=sample('chapter book');assert a['ui']['page']=='campaign'
  label('当前章 · 开始挑战','chapter');a=sample('chapter select lobby');assert a['ui']['page']=='mapSelect' and a['ui']['chapterId']==0
  rr=next(rr for rr in a['rooms']if rr['i']==0 and not rr['owner'])
  x=(max(0,rr['x'])+min(360,rr['x']+rr['w']))/2;y=(max(54,rr['y'])+min(a['ui']['viewH']-28,rr['y']+rr['h']))/2
  tap(x,y,'actual room0 entrance')
  for i in range(24):
   if q()['ui']['page']=='workshop':break
   p.clock.run_for(250)
  a=sample('chapter defense entry');assert a['ui']['page']=='workshop' and a['ui']['chapterId']==0 and a['ui']['points']==0 and not a['ui']['credits']
  def tick_until(predicate,limit=310):
   for _ in range(limit):
    z=p.evaluate('({t:qaR.ui.t,door:qaR.ui.door,status:qaR.ui.status,food:qaR.ui.food,points:qaR.ui.points,credits:qaR.ui.credits})')
    if predicate(z):return z
    assert z['status']=='live',z
    p.clock.fast_forward(250)
   raise AssertionError('Bounded actual rule terminal not reached')
  def slot(c,name):tap(c['x'],c['y'],name)
  if route=='won':
   c=next(c for c in a['cells']if c['near'] and c['item'] is None)
   slot(c,'actual gold slot');sample('spray list')
   label('喷水器','drawer');sample('spray quote')
   label('建造 27','drawer');a=sample('spray built');assert a['cells'][c['j']]['item']=='spray'
   tick_until(lambda z:z['food']>=54)
   a=sample('upgrade money');slot(a['cells'][c['j']],'spray upgrade')
   a=sample('upgrade drawer')
   label('升级 54','drawer');a=sample('spray level2');assert a['cells'][c['j']]['level']==2
  end=tick_until(lambda z:z['status']!='live')
  a=sample('actual terminal transition');print(w,route,'terminal',end,'state',a['ui']['status'],a['ui']['points'],flush=True)
  assert end['status']==route and end['credits']
  for _ in range(6):p.clock.fast_forward(250)
  a=sample('settled result');assert a['ui']['page']=='ending' and a['ui']['rounds']==1 and a['ui']['wins']==(1 if route=='won' else 0) and a['ui']['points']==(1 if route=='won' else 0)
  print(w,route,'result texts',[(v['text'],v['scope'])for v in a['texts']if v['scope']=='result'],flush=True)
  p.clock.fast_forward(1200);b=sample('result hold');assert b['ui']['ruleSHA']==a['ui']['ruleSHA'] and b['ui']['saveSHA']==a['ui']['saveSHA'] and b['ui']['points']==a['ui']['points']
  if route=='won':
   label('返回章节手记','result');a=sample('chapter return');assert a['ui']['page']=='campaign' and a['ui']['chapterWins']==[60] and a['ui']['points']==1
   label('厨房备战','chapter');a=sample('pantry balance');assert a['ui']['page']=='pantry' and any(t['text']=='研习点  1' for t in a['texts'])
   label('返回章节','pantry');sample('chapter again')
   label('返回标题','chapter');a=sample('title after chapter')
  else:
   label('返回标题','result');a=sample('title after loss')
  assert a['ui']['page']=='title'
  p.reload(wait_until='load')
  for _ in range(30):
   p.clock.run_for(100)
   if p.evaluate("Object.keys(assets).length===36&&Object.values(assets).every(a=>a.naturalWidth)&&qaR.texts.some(a=>a.text==='章节手记')"):break
  else:raise AssertionError('Refresh ready timeout')
  a=sample('reloaded title');assert a['ui']['rounds']==1 and a['ui']['wins']==(1 if route=='won' else 0) and a['ui']['points']==(1 if route=='won' else 0)
  label('章节手记','title');a=sample('reloaded chapter book')
  print(w,route,'next labels',[(v['text'],round(v['baseline'],1)) for v in a['texts']if v['scope']=='chapter' and ('当前章' in v['text'] or '已通过' in v['text'] or '未解锁' in v['text'])],flush=True)
  label('当前章 · 开始挑战','chapter');a=sample('actual next or retry')
  assert a['ui']['page']=='mapSelect' and a['ui']['chapterId']==(1 if route=='won' else 0) and a['ui']['rounds']==1 and a['ui']['points']==(1 if route=='won' else 0)
  r['pass']=not r['errors'] and all(t['pointer']['trusted'] and t['pointer']['kind']=='touch' for t in r['touches'])
 except Exception as e:r.update(error=str(e)[:1600] or 'Assertion failed',trace=traceback.format_exc()[-1700:]);r['pass']=False
 finally:p.close()
 return r
assert A.log.resolve().parent==D/'map-audit'
with A.log.open('x',encoding='utf-8') as f,sync_playwright() as pw:
 f.write(json.dumps({'screenSHA':sha(source),'entrySHA':sha(html.replace(screen,source,1)),'probeSHA':sha(inst+HOOK)},ensure_ascii=False)+'\n');f.flush()
 br=pw.chromium.launch(executable_path=str(A.browser.resolve()),args=['--no-sandbox','--disable-dev-shm-usage','--disable-gpu-shader-disk-cache','--disable-cache','--disk-cache-size=1'])
 try:
  for w in (320,390):
   if A.width not in (None,w):continue
   for route in ('won','lost'):
    if A.route not in (None,route):continue
    r=run(br,w,route);f.write(json.dumps(r,ensure_ascii=False,separators=(',',':'))+'\n');f.flush()
    print(w,route,r['pass'],len(r['samples']),r.get('error','')[:1000],flush=True)
 finally:br.close()
