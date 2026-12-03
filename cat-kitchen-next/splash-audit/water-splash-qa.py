"""Map0 actual single-water flight and splash; numeric draw/event geometry only."""
from pathlib import Path
import argparse,hashlib,json,runpy,subprocess,traceback
from datetime import datetime,timezone,timedelta
from playwright.sync_api import sync_playwright
P=argparse.ArgumentParser();P.add_argument('--log',required=True,type=Path);P.add_argument('--width',type=int,choices=[320,390]);P.add_argument('--candidate',action='store_true');P.add_argument('--camera',action='store_true');P.add_argument('--stage-root',type=Path,default=Path('stage-rail-restored-00912cf'));P.add_argument('--base',type=Path,default=Path('R50-restored-clean'));P.add_argument('--browser',type=Path,default=Path('R49-browser-test/chrome-headless-shell-linux64/chrome-headless-shell'));A=P.parse_args()
D=A.stage_root.resolve();BASE=A.base.resolve();ROOT=D.parent
html,meta,src=runpy.run_path(str(D/'tutorial-audit/assemble-threat-guide.py'))['build_sources'](BASE,D,D/'tutorial-audit')
sha=lambda x:hashlib.sha256(x if isinstance(x,bytes)else (x or '').encode()).hexdigest()
assert meta['screenSHA256']=='5a1ef5889b596694bb11f08f57d6afd6031d1e0e4abc5c23ffd5dc283d8a9a50' and meta['entrySHA256']=='ce49ac266342f5306ad696d1e4329db9bbfe5133020b827dcd7da3ac043da80b' and meta['rulesSHA256']=='48c27f661f37c3eb3f772796b6021c55cf27917ca00e0ad2e8265cde96f724ae' and meta['embeddedMediaChecked']==45 and not meta['savedMedia']
screen=src['screen'];source=screen
EDIT_OLD="   if(t<=1)projectile(start.x+(b.x-start.x)*t,start.y+(b.y-start.y)*t,b.x-start.x,b.y-start.y,f.ice,scale);\n   else if(shotContact.effect(f))spriteFX(f.ice&&f.frozen&&!f.miss?1:0,b.x,b.y,Math.min(54,34*scale)*(f.miss?.62:1),(elapsed-f.duration)/560);"
EDIT_NEW="   if(t<=1)projectile(start.x+(b.x-start.x)*t,start.y+(b.y-start.y)*t,b.x-start.x,b.y-start.y,f.ice,scale);\n   else if(shotContact.effect(f)){\n    let impact=b;\n    // A direct ordinary water contact is a spatial splash, not a status\n    // attached to later recoil. Keep the first rendered contact in world\n    // coordinates so the remaining authored drift and camera still work.\n    if(!f.ice&&!f.miss&&f.actualSource===true&&f.receipt.actualFireSlots?.length===1&&f.receipt.committedProjectileDamage>0&&f.receipt.passiveDamage===0&&!f.receipt.shotKilled&&!f.receipt.revived){\n     if(!f.waterImpactWorld){\n      const origin=project({x:0,y:0}),unit=project({x:1,y:1}),sx=unit.x-origin.x,sy=unit.y-origin.y;\n      if(Number.isFinite(sx)&&sx>0&&Number.isFinite(sy)&&sy>0){\n       const x=(b.x-origin.x)/sx,y=(b.y-origin.y)/sy;if(Number.isFinite(x)&&Number.isFinite(y))f.waterImpactWorld={x,y};\n      }\n     }\n     if(f.waterImpactWorld)impact=project(f.waterImpactWorld);\n    }\n    spriteFX(f.ice&&f.frozen&&!f.miss?1:0,impact.x,impact.y,Math.min(54,34*scale)*(f.miss?.62:1),(elapsed-f.duration)/560);\n   }"
assert source.count(EDIT_OLD)==1
if A.candidate:source=source.replace(EDIT_OLD,EDIT_NEW,1)

def probe(s):
 def edit(a,b):
  nonlocal s
  assert s.count(a)==1,(a[:100],s.count(a));s=s.replace(a,b,1)
 mark='function draw(now){';edit(mark,mark+"qaR={texts:[],paints:[],roles:[],rooms:[],cells:[],artRooms:[],gates:[],flightDraws:[],rolePaints:[],activeRole:null,guns:[],plan:null,hint:null,scope:null};")
 for fn,scope in [('menu','title'),('prepareOverlay46','prepare'),('mapSelect','lobby'),('lobbyOverlay','lobbyMenu'),('sceneHint','hint'),('drawSceneDrawer','drawer')]:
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
 mark=EDIT_NEW if A.candidate else EDIT_OLD;edit(mark,"   const record={key:f.room+'/'+f.slot+'/'+f.at,room:f.room,slot:f.slot,at:f.at,duration:f.duration,elapsed,t,now:defenseClock.now(),start:{...start},target:{...b},actor:f.actor?{kind:f.actor.kind,hp:f.actor.hp,room:f.actor.room}:null,receipt:{t:f.receipt.t,miss:f.receipt.miss,committedProjectileDamage:f.receipt.committedProjectileDamage,hpAfterPassive:f.receipt.hpAfterPassive,passiveDamage:f.receipt.passiveDamage,shotKilled:f.receipt.shotKilled,actualFireSlots:f.receipt.actualFireSlots,freezeApplied:f.receipt.freezeApplied,revived:f.receipt.revived},ice:f.ice,miss:f.miss,live,actualSource:f.actualSource};\n   if(t<=1){const x=start.x+(b.x-start.x)*t,y=start.y+(b.y-start.y)*t;qaR.flightDraws.push({...record,kind:'projectile',x,y});projectile(x,y,b.x-start.x,b.y-start.y,f.ice,scale);}\n   else if(shotContact.effect(f)){\n    let impact=b;\n    // A direct ordinary water contact is a spatial splash, not a status\n    // attached to later recoil. Keep the first rendered contact in world\n    // coordinates so the remaining authored drift and camera still work.\n    if(!f.ice&&!f.miss&&f.actualSource===true&&f.receipt.actualFireSlots?.length===1&&f.receipt.committedProjectileDamage>0&&f.receipt.passiveDamage===0&&!f.receipt.shotKilled&&!f.receipt.revived){\n     if(!f.waterImpactWorld){\n      const origin=project({x:0,y:0}),unit=project({x:1,y:1}),sx=unit.x-origin.x,sy=unit.y-origin.y;\n      if(Number.isFinite(sx)&&sx>0&&Number.isFinite(sy)&&sy>0){\n       const x=(b.x-origin.x)/sx,y=(b.y-origin.y)/sy;if(Number.isFinite(x)&&Number.isFinite(y))f.waterImpactWorld={x,y};\n      }\n     }\n     if(f.waterImpactWorld)impact=project(f.waterImpactWorld);\n    }\n    const id=record.key,first=window.qaFirstSplash||(window.qaFirstSplash={});\n    if(!first[id])first[id]={x:impact.x,y:impact.y,target:{...b},now:defenseClock.now(),world:f.waterImpactWorld?{...f.waterImpactWorld}:null};\n    qaR.flightDraws.push({...record,kind:'splash',x:impact.x,y:impact.y,age:(elapsed-f.duration)/560,world:f.waterImpactWorld?{...f.waterImpactWorld}:null,first:first[id]});\n    spriteFX(f.ice&&f.frozen&&!f.miss?1:0,impact.x,impact.y,Math.min(54,34*scale)*(f.miss?.62:1),(elapsed-f.duration)/560);\n   }" if A.candidate else "   const record={key:f.room+'/'+f.slot+'/'+f.at,room:f.room,slot:f.slot,at:f.at,duration:f.duration,elapsed,t,now:defenseClock.now(),start:{...start},target:{...b},actor:f.actor?{kind:f.actor.kind,hp:f.actor.hp,room:f.actor.room}:null,receipt:{t:f.receipt.t,miss:f.receipt.miss,committedProjectileDamage:f.receipt.committedProjectileDamage,hpAfterPassive:f.receipt.hpAfterPassive,shotKilled:f.receipt.shotKilled,actualFireSlots:f.receipt.actualFireSlots,freezeApplied:f.receipt.freezeApplied,revived:f.receipt.revived},ice:f.ice,miss:f.miss,live,actualSource:f.actualSource};\n   if(t<=1){const x=start.x+(b.x-start.x)*t,y=start.y+(b.y-start.y)*t;qaR.flightDraws.push({...record,kind:'projectile',x,y});projectile(x,y,b.x-start.x,b.y-start.y,f.ice,scale);}\n   else if(shotContact.effect(f)){qaR.flightDraws.push({...record,kind:'splash',x:b.x,y:b.y,age:(elapsed-f.duration)/560});spriteFX(f.ice&&f.frozen&&!f.miss?1:0,b.x,b.y,Math.min(54,34*scale)*(f.miss?.62:1),(elapsed-f.duration)/560);}")
 mark='function drawPurchasePlan(rect,actions){';edit(mark,mark+"qaR.plan={spec:rect.purchasePlan.spec,rect:{x:rect.x,y:rect.y,w:rect.w,h:rect.h},rows:rect.purchasePlan.rows};")
 mark='g.restore();env.frame(draw);';edit(mark,"qaR.ui={page,viewH,status:s.status,room,player:s.player,t:s.t,map:s.map,guide:s.record.firstGuide,clock,contacts:(s.contacts||[]).map(c=>({room:c.room,target:c.target,kind:c.kind})),available:page==='workshop'?firstBuildGuide.recommended(s,room):[],door:s.rooms[s.player]?.door??null,food:s.rooms[s.player]?.food??null,debt:s.debt,energy:s.player>=0?R.energy(s.rooms[s.player]):null,shots:(s.shots||[]).map(v=>({room:v.room,miss:v.miss,ice:v.ice,water:v.water,slots:v.slots})),foes:s.cats.filter(c=>c.room===s.player&&c.hp>0).map(c=>({kind:c.kind,walk:c.walk,delay:c.delay,inside:c.inside})),drawer:sceneDrawer?{...sceneDrawer}:null,groups:showGroups,groupName,feedback,foyer:s.foyer?{time:s.foyer.time,owners:s.foyer.owners,goal:s.foyer.player.goal}:null,lobbyMenu,paused:scenePaused,state:JSON.stringify(s),buttons:buttons.map(b=>({x:b.x,y:b.y,w:b.w,h:b.h}))};"+mark)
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
   z=q();u=z['ui'];u['ruleSHA']=sha(u.pop('state'));u['saveSHA']=sha(p.evaluate("localStorage.getItem('kitchen-room-v1')"));z['paintsSHA']=sha(json.dumps(z['paints'],separators=(',',':'),ensure_ascii=False));z['roomAtlasPaints']=[a for a in z.pop('paints')if a['source'][0:2]==[1152,1152]]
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
  def tick_until(predicate,limit=270):
   for _ in range(limit):
    z=p.evaluate('({t:qaR.ui.t,foes:qaR.ui.foes,door:qaR.ui.door,status:qaR.ui.status,hint:qaR.hint,food:qaR.ui.food,feedback:qaR.ui.feedback})')
    if predicate(z):return z
    assert z['status']=='live',z
    p.clock.fast_forward(250)
   raise AssertionError('Bounded real-clock sample not reached')
  def slot(c,name):tap(c['x'],c['y'],name)
  tick_until(lambda z:z['t']>=30)
  a=sample('orange approach')
  tick_until(lambda z:z['door']<90)
  a=sample('door attack initial');assert a['ui']['door']==80 and a['ui']['t']==33

  c=next(c for c in q()['cells']if c['guide']);slot(c,'actual gold slot');a=sample('gold build list')
  label('喷水器','drawer');sample('spray quote')
  label('建造 27','drawer');a=sample('spray built')
  tick_until(lambda z:z['t']>=34)
  a=sample('actual defense action')
  def current_flight(z,key=None):
   return next((v for v in z['flightDraws']if v['room']==0 and v['slot']==3 and (key is None or v['key']==key)),None)
  key=None;paused=False
  for i in range(40):
   p.clock.run_for(32)
   z=q();v=current_flight(z,key)
   if v:
    if key is None:key=v['key']
    a=sample('first flight frame '+str(i))
    if v['kind']=='splash' and v.get('age',0)>.12 and not paused:
     label('暂停');a=sample('paused splash')
     p.clock.run_for(330);b=sample('pause held')
     assert a['ui']['ruleSHA']==b['ui']['ruleSHA'] and current_flight(a,key)==current_flight(b,key)
     label('继续守厨房');sample('resume splash');paused=True
     if A.camera:
      label('总图');z=sample('district splash');assert z['ui']['page']=='district' and current_flight(z,key)
      label('回己灶');z=sample('own splash');assert z['ui']['page']=='workshop' and current_flight(z,key)
   elif key and paused:
    a=sample('first splash expired');break
  else:raise AssertionError('Expected first flight lifecycle bounded')
  assert key and paused
  label('暂停');sample('pause before exit')
  label('保存并返回标题');sample('saved title')
  p.reload(wait_until='load')
  for _ in range(30):
   p.clock.run_for(100)
   if p.evaluate("Object.keys(assets).length===36&&Object.values(assets).every(a=>a.naturalWidth)&&qaR.texts.some(a=>a.text==='继续守厨房')"):break
  else:raise AssertionError('Reload failed to become ready')
  a=sample('reloaded title');label('继续守厨房');a=sample('resume saved round');assert a['ui']['page']=='workshop' and not a['flightDraws']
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
   r=run(br,w);f.write(json.dumps(r,ensure_ascii=False,separators=(',',':'))+'\n');f.flush()
   print(w,r['pass'],len(r['samples']),r.get('error','')[:1000],flush=True)
 finally:br.close()
