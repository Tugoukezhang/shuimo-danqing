"""Current Stage11gdrpmf small-screen rail touch audit numeric Canvas text + map camera audit; no raster reads/writes.
Legal fixture via real Rules, rendered H5 served only in process memory.
CDP inset overrides are explicitly emulation, not a real iPhone notch/device test.
"""
from pathlib import Path
import argparse,hashlib,json,re,runpy,subprocess,traceback,math
from playwright.sync_api import sync_playwright
N=Path('stage11-regression-check').resolve();D=N/'map-audit';ROOT=N.parent;BASE=ROOT/'R50-restored-clean'
P=argparse.ArgumentParser();P.add_argument('--log',required=True,type=Path);P.add_argument('--map',type=int,choices=[0,9,18]);P.add_argument('--width',type=int,choices=[320,390]);P.add_argument('--safe',choices=['none','extreme']);P.add_argument('--candidate',action='store_true');A=P.parse_args()
S=N/'map-audit'
html,meta,src=runpy.run_path(str(S/'assemble-focus-status.py'))['build_sources'](BASE,N,S)
sha=lambda x:hashlib.sha256(x.encode() if isinstance(x,str) else x).hexdigest()
LOCK={'screenSHA256':'b0064dc86ec53b50a5264ff61399884912573a7aa0c2fa374081fdc609d37f00','rulesSHA256':'48c27f661f37c3eb3f772796b6021c55cf27917ca00e0ad2e8265cde96f724ae','entrySHA256':'67376c521f7c95c7cb188d93f347f961770e8345c3669f47d662dd769164c851','hostSHA256':'4fce83a029913d0f824338d9fc5f769b606e49121b5670a50560d56d1aea41b2','nativeSHA256':'ed54f25576af07ec35a46275db41c72c14101bba7efe4b987411aaa5c14e7fa9'}
assert all(meta[k]==v for k,v in LOCK.items()) and sha(html)==LOCK['entrySHA256'] and meta['embeddedMediaChecked']==45 and not meta['savedMedia']
screen=src['screen'];rules=src['rules'];assert sha(screen)==LOCK['screenSHA256'] and sha(rules)==LOCK['rulesSHA256']
FIXTURE=r"""
const fs=require('node:fs'),Module=require('node:module'),path=require('node:path'),assert=require('node:assert/strict');
const file=path.resolve(process.argv[1]),map=+process.argv[2],m=new Module(file,module);m.filename=file;m.paths=Module._nodeModulePaths(path.dirname(file));m._compile(fs.readFileSync(0,'utf8'),file);const R=m.exports;
const s=R.create(map,false,{wins:0,rounds:0,muted:true,firstGuide:'done'});
assert(R.trailCalibrate(s,'novice',123456+map));R.trailLobbyInit(s);R.seat(s,0);delete s.foyer;s.workshop=true;s.sceneUIVersion=42;s.rooms.forEach((r,i)=>{r.worldRoom=i;r.worldMap=s.map;r.layoutVersion=s.layoutVersion||1;});
const pre=JSON.parse(JSON.stringify(s)),r=s.rooms[0];let samples=[];
for(let i=0;i<90&&s.status==='live';i++){R.second(s);samples.push([s.t,r.food,r.door,r.hp,R.retreatQuote(s,0).allowed]);if(r.door<=30&&r.hp>18&&R.retreatQuote(s,0).allowed)break;}
const danger=r.door<=30&&r.hp>18&&s.status==='live'&&R.retreatQuote(s,0).allowed;
const state=danger?s:pre;
console.log(JSON.stringify({state,quote:R.retreatQuote(state,0),danger,history:samples}));
"""
fixtures={m:json.loads(subprocess.check_output(['node','-e',FIXTURE,str(BASE/'wechat/rules.js'),str(m)],input=rules.encode())) for m in (0,9,18) if A.map in (None,m)}
def probe(s):
 def edit(a,b):
  nonlocal s
  assert s.count(a)==1,a[:140]
  s=s.replace(a,b,1)
 mark=' function camera(i){return worldCamera(i);}'
 edit(mark,mark+"""
 function qaReadProject(p,kind){
  const {bounds}=mapGeometry44(),orig=p({x:0,y:0});
  const edges=[];activeLayout.links.forEach((ns,i)=>ns.forEach(j=>{if(i<j&&(i<7||i>=11)&&(j<7||j>=11))edges.push([i,j]);}));
  qaR.geom={kind,z:p.z,zy:p.zy||p.z,top:sceneTop,bottom:sceneBottom,origin:orig,bounds,rooms:worlds.map((w,i)=>({id:i,raw:[w.x,w.y,w.w,w.h],a:p(w),b:p({x:w.x+w.w,y:w.y+w.h}),gate:p(w.gate),chef:p(w.chef),cells:s.rooms[i].floor.map(n=>p(w.cell(n)))})),nodes:activeLayout.nodes,edges};
 }
 """)
 mark='const r=s.rooms[room],world=worlds[room],project=camera(room);';edit(mark,mark+"qaReadProject(project,'workshop');")
 mark='const trail=R.trailActive(s),travelling=R.trailTravelling(s),project=overviewCamera(),z=project.z;';edit(mark,mark+"qaReadProject(project,'district');")
 mark='function mapLabel44(x,y,w,h,name,status,protectedStatus=false){';edit(mark,mark+"qaR.mapArgs.push({x,y,w,h,name,status,protectedStatus});")
 mark="const ww=Math.min(width,119);panel(l,t,ww,17,'rgba(35,56,42,.9)',4);";edit(mark,"const ww=Math.min(width,119);qaR.mapPlates.push({role:'name',name,status,rect:[l,t,ww,17],protectedStatus});panel(l,t,ww,17,'rgba(35,56,42,.9)',4);")
 sy='sy'
 mark="panel(x2,"+sy+",w2,15,'rgba(35,56,42,.82)',3);";edit(mark,"qaR.mapPlates.push({role:'status',name,status,rect:[x2,"+sy+",w2,15],protectedStatus});"+mark)
 mark='const obstacles=combatLabelObstacles(cats,project,local);';edit(mark,mark+"qaR.obstacles=obstacles.map(o=>({id:o.id,rect:o.rect.slice()}));")
 mark='function paintCombatLabel(label,rect){';edit(mark,mark+"qaR.combatPlates.push({id:label.id,role:label.role,rect:rect.slice(),rank:label.rank,count:label.count,hp:label.hp});")
 mark="panel(203,y-2,151,42"+("+lift" if A.candidate else "")+",'rgba(33,49,39,.84)',9);";edit(mark,mark+"if(qaR.geom)qaR.geom.rail={paint:[203,y-2,151,"+("42+lift" if A.candidate else "42")+"],hit:[203,y-2,151,bottom-1-(y-2)]};")
 mark="if(v){KitchenProtectionState.paint(g,v,panel);occupied.push(v.rect);}";edit(mark,"if(v){qaR.protect.push({room:i,rect:v.rect.slice()});KitchenProtectionState.paint(g,v,panel);occupied.push(v.rect);}")
 mark="if(fallback.length){KitchenProtectionState.paintInline(g,fallback);occupied.push(...fallback.map(v=>v.rect));}";edit(mark,"if(fallback.length){qaR.protect.push(...fallback.map(v=>({room:i,rect:v.rect.slice(),inline:true})));KitchenProtectionState.paintInline(g,fallback);occupied.push(...fallback.map(v=>v.rect));}")
 mark="function chefMotion(pose,x,foot,size,preview=s.record.outfit||0,mode='idle',age=0,face=1,moving=false){";edit(mark,mark+"qaR.roles.push({kind:'chef',x,foot,size,pose,mode});")
 mark='function body(kind,pose,x,foot,size,face,walking,motion={}){';edit(mark,mark+"qaR.roles.push({kind:'cat',x,foot,size,pose});")
 mark='function draw(now){';edit(mark,mark+"qaR={texts:[],roles:[],mapArgs:[],paints:[],mapPlates:[],combatPlates:[],obstacles:[],protect:[]};")
 mark='g.restore();env.frame(draw);';edit(mark,"qaR.ui={page,viewH,room,player:s.player,t:s.t,status:s.status,drawer:sceneDrawer,paused:scenePaused,travel:s.trail?.travel?{to:s.trail.travel.to,hp:s.trail.travel.hp,elapsed:s.trail.travel.elapsed}:null,occupancy:s.trail?.occupancy,movesUsed:s.trail?.movesUsed||0,rooms:s.rooms.map(r=>({food:r.food,hp:r.hp,door:r.door})),cats:s.cats.filter(c=>!c.delay&&c.hp>0).map(c=>({room:c.room,hp:c.hp,kind:c.kind})),active:defenseClock.now(),view:{mode:mapViews.def.mode,z:mapViews.def.z,cx:mapViews.def.cx,cy:mapViews.def.cy,manual:!!mapViews.def.manual},buttons:buttons.map(b=>({x:b.x,y:b.y,w:b.w,h:b.h}))};"+mark)
 mark='const b=inputGuardStage3.pick(buttons,x,y,!!panInfo44(x,y));if(b){';edit(mark,mark+"qaRtap={x,y,rect:[b.x,b.y,b.w,b.h]};")
 return s
HOOK=r"""(()=>{
const p=CanvasRenderingContext2D.prototype,ft=p.fillText,di=p.drawImage;
window.qaR={texts:[],roles:[],mapArgs:[],paints:[],mapPlates:[],combatPlates:[],obstacles:[],protect:[]};window.qaRtap=null;
let main=g=>g.canvas===document.querySelector('canvas');
const rect=(m,k,x,y,w,h)=>[(m.a*x+m.c*y+m.e)*k,(m.b*x+m.d*y+m.f)*k,w*Math.abs(m.a)*k,h*Math.abs(m.d)*k];
p.fillText=function(t,x,y,...a){
 if(main(this)){const m=this.getTransform(),k=360/this.canvas.width,mm=this.measureText(String(t)),q=Math.min(1,(a[0]??Infinity)/(mm.width||1)),sz=+(this.font.match(/([\d.]+)px/)||[])[1],v=rect(m,k,x-mm.actualBoundingBoxLeft*q,y-mm.actualBoundingBoxAscent,(mm.actualBoundingBoxLeft+mm.actualBoundingBoxRight)*q,mm.actualBoundingBoxAscent+mm.actualBoundingBoxDescent),w=mm.width*q* Math.abs(m.a)*k,pt=rect(m,k,x,y,0,0);
 qaR.texts.push({text:String(t),font:sz*Math.abs(m.d)*k,fontSource:sz,ink:v,baseline:pt[1],x:pt[0]+(this.textAlign==='center'?0:['end','right'].includes(this.textAlign)?-w/2:w/2),width:w,cap:a[0]??null,compression:q,fill:this.fillStyle});}
 return ft.call(this,t,x,y,...a);
};
p.drawImage=function(im,...a){if(main(this)&&a.length===8){const [sx,sy,sw,sh,x,y,w,h]=a;if(sw>0&&sh>0)qaR.paints.push({source:[im.naturalWidth||im.width,im.naturalHeight||im.height,sx,sy,sw,sh],dest:rect(this.getTransform(),360/this.canvas.width,x,y,w,h)});}return di.call(this,im,...a)};
window.addEventListener('pointerup',e=>window.qaRpointer={trusted:e.isTrusted,kind:e.pointerType,x:e.clientX,y:e.clientY},true);
})();"""
def adapt(s):
 for a,b in [["const view=mapViews[viewKey(kind)];overviewCamera(top,bottom,kind);const fit=mapGeometry44().bounds,low=Math.min(360/(fit.r-fit.l),(exitMapBottom(kind,bottom)-top)/(fit.b-fit.t));\n  const y=bottom-43,start=buttons.length;panel(203,y-2,151,42,'rgba(33,49,39,.84)',9);","const view=mapViews[viewKey(kind)],project=overviewCamera(top,bottom,kind);const fit=mapGeometry44().bounds,low=Math.min(360/(fit.r-fit.l),(exitMapBottom(kind,bottom)-top)/(fit.b-fit.t));\n  const district=page==='district',lift=district&&view.mode==='fit'&&project({x:fit.l,y:fit.b}).y<=bottom-53?6:0;\n  const y=bottom-43-lift,start=buttons.length;panel(203,y-2,151,42+lift,'rgba(33,49,39,.84)',9);"],["sceneControl(207,y,41,38,'−'","sceneControl(207,y,district?45:41,38+lift,'−'"],["sceneControl(251,y,56,38,view.mode","sceneControl(district?255:251,y,district?47:56,38+lift,view.mode"],["sceneControl(310,y,41,38,'＋'","sceneControl(district?305:310,y,district?46:41,38+lift,'＋'"],["if(y<top||y>=bottom||x>=203&&y>=bottom-45)return null;","const railTop=page==='district'&&mapViews.def.mode==='fit'&&buttons[0]?.x===203&&buttons[0].y===bottom-51?bottom-51:bottom-45;\n  if(y<top||y>=bottom||x>=203&&y>=railTop)return null;"]]:
  assert s.count(a)==1,a[:100]
  s=s.replace(a,b,1)
 return s
source=adapt(screen) if A.candidate else screen
inst=probe(source);assert html.count(screen)==1
entry=html.replace(screen,inst,1);url='http://stage9-readability.invalid/play.html'
def area(g):
 # Same 2-world-point centered union mask as the camera, intersected with exact
 # visible logical stage (a geometry measure, not sampled image/pixel data).
 z,zy=g['z'],g['zy'];o=g['origin'];b=g['bounds'];top,bot=g['top'],g['bottom'];rooms=[r['raw'] for r in g['rooms']]
 edges=[(g['nodes'][i],g['nodes'][j]) for i,j in g['edges']]
 def xy(p):return p['x'],p['y']
 def d2(x,y,a,b):
  ax,ay=xy(a);bx,by=xy(b);dx,dy=bx-ax,by-ay;f=max(0,min(1,((x-ax)*dx+(y-ay)*dy)/(dx*dx+dy*dy or 1)));return (x-ax-f*dx)**2+(y-ay-f*dy)**2
 def inside(x,y):return any(a<=x<=a+w and c<=y<=c+h for a,c,w,h in rooms) or any(d2(x,y,a,b)<=121 for a,b in edges)
 pw=0;pv=0;points=0;total=0
 for j in range(math.ceil((b['b']-b['t'])/2)):
  y=b['t']+2*j+1
  for i in range(math.ceil((b['r']-b['l'])/2)):
   x=b['l']+2*i+1
   if inside(x,y):
    total+=1
    px=o['x']+x*z;py=o['y']+y*zy
    if 0<=px<=360 and top<=py<=bot:
     points+=1
     if not (g['kind']=='district' and 'rail' in g and g['rail']['paint'][0]<=px<=g['rail']['paint'][0]+g['rail']['paint'][2] and g['rail']['paint'][1]<=py<=g['rail']['paint'][1]+g['rail']['paint'][3]):pv+=1
 x0=o['x']+b['l']*z;x1=o['x']+b['r']*z;y0=o['y']+b['t']*zy;y1=o['y']+b['b']*zy;H=bot-top
 return dict(stageUnion=round(points*4*z*zy/(360*H),5),uncoveredUnion=round(pv*4*z*zy/(360*H),5),worldUnionVisible=round(points/total,5),boundsVisible=round(max(0,min(360,x1)-max(0,x0))*max(0,min(bot,y1)-max(top,y0))/(360*H),5),boundRect=[x0,y0,x1-x0,y1-y0],bands=[max(0,y0-top),max(0,bot-y1)],nodesIn=sum(0<=o['x']+n['x']*z<=360 and top<=o['y']+n['y']*zy<=bot for n in g['nodes']),nodesCount=len(g['nodes']))
def run(br,mapid,w,safe):
 h=568 if w==320 else 844;ss=fixtures[mapid];o={'map':mapid,'viewport':[w,h],'safe':safe,'quote':ss['quote'],'dangerFixture':ss['danger'],'fixtureSHA':sha(json.dumps(ss['state'],sort_keys=True)),'historyLast':ss['history'][-1],'samples':[],'touches':[],'errors':[]}
 p=br.new_page(viewport={'width':w,'height':h},device_scale_factor=2,has_touch=True,is_mobile=True);sess=p.context.new_cdp_session(p)
 try:
  if safe=='extreme':sess.send('Emulation.setSafeAreaInsetsOverride',{'insets':{'top':74,'right':12,'bottom':48,'left':12}})
  p.route('**/*',lambda r:r.fulfill(status=200,content_type='text/html;charset=utf-8',body=entry) if r.request.url==url else r.abort())
  p.add_init_script("localStorage.setItem('kitchen-room-v1',"+json.dumps(json.dumps(ss['state'],ensure_ascii=False,separators=(',',':')))+");"+HOOK)
  p.on('pageerror',lambda e:o['errors'].append(str(e)))
  p.goto(url,wait_until='load');p.wait_for_function("Object.keys(assets).length===36&&Object.values(assets).every(a=>a.naturalWidth)&&qaR.texts.some(a=>a.text==='继续守厨房')",timeout=20000)
  from datetime import datetime,timezone,timedelta
  origin=datetime(2026,1,1,tzinfo=timezone.utc);p.clock.install(time=origin);p.clock.pause_at(origin+timedelta(seconds=1));p.clock.run_for(100)
  def q():return p.evaluate('qaR')
  def raw():return p.evaluate("localStorage.getItem('kitchen-room-v1')")
  can=p.locator('canvas').bounding_box();sc=can['width']/360
  o['canvas']=can;o['scale']=sc;o['backing']=p.evaluate("(()=>{const c=document.querySelector('canvas'),s=getComputedStyle(document.body);return {w:c.width,h:c.height,dpr:devicePixelRatio,safe:[s.paddingTop,s.paddingRight,s.paddingBottom,s.paddingLeft].map(parseFloat)}})()")
  def sample(tag):
   x=q();geo=x.get('geom');ui=x['ui'];ts=x['texts']
   # only real visible text metadata. Record CSS ink extents, including compression,
   # not screenshots, atlas pixels, or fake visual glyph-height claims.
   for t in ts:t['cssFont']=round(t['font']*sc,3);t['cssInk']=[round(a*sc,3) for a in t['ink']]
   x['roles']=[dict(v,cssBox=round(v['size']*sc,3)) for v in x['roles']]
   x['paintsCount']=len(x['paints']);x['paintsSHA']=sha(json.dumps(x.pop('paints'),ensure_ascii=False,separators=(',',':')));x['rawSHA']=sha(raw())
   if geo:
    if tag in ('live','focus','drag focus','fit','fit again','return own'):x['coverage']=area(geo)
    if geo['kind']=='district':
     rr=geo['rail'];rx,ry,rw,rh=rr['hit'];actual=ui['buttons'][:3]
     assert len(actual)==3 and all(abs(v['y']-ry)<1e-7 and abs(v['h']-rh)<1e-7 for v in actual)
     assert actual[0]['x']==rx and abs(actual[-1]['x']+actual[-1]['w']-rx-rw)<1e-7
     assert all(abs(v['x']+v['w']-u['x'])<1e-7 for v,u in zip(actual,actual[1:]))
     x['actualRail']={'hit':actual,'cssSizes':[[v['w']*sc,v['h']*sc] for v in actual],'paint':rr['paint']}
     if ui['view']['mode']=='fit' and 'coverage' in x:
      c=x['coverage'];assert c['worldUnionVisible']==1 and c['nodesIn']==c['nodesCount'] and c['stageUnion']==c['uncoveredUnion'] and abs(geo['z']-geo['zy'])<1e-8
    # Conservative rectangle intersections, not pixel alpha coverage.
    def overlap(a,b):return max(0,min(a[0]+a[2],b[0]+b[2])-max(a[0],b[0]))*max(0,min(a[1]+a[3],b[1]+b[3])-max(a[1],b[1]))
    x['intersections']=[]
    for plate in x['mapPlates']:
     pt=plate['rect']
     for obs in x['obstacles']:
      if not (obs['id'].startswith('body:') or obs['id'].startswith('chef:') or obs['id'].startswith('gate:')):continue
      ar=overlap(pt,obs['rect'])
      if ar>0:x['intersections'].append({'role':plate['role'],'name':plate['name'],'status':plate['status'],'id':obs['id'],'area':ar,'rect':pt,'other':obs['rect']})
     if 'rail' in geo:
      ar=overlap(pt,geo['rail']['paint'])
      if ar>0:x['intersections'].append({'role':plate['role'],'name':plate['name'],'status':plate['status'],'id':'rail','area':ar,'rect':pt,'other':geo['rail']['paint']})
    x['selectedLandmarksVisible']=all(0<=r['x']<=360 and geo['top']<=r['y']<=geo['bottom'] for r in [geo['rooms'][ui['room']]['gate'],geo['rooms'][ui['room']]['chef'],*geo['rooms'][ui['room']]['cells']])
   o['samples'].append(dict(tag=tag,**x));return x
  def label(prefix):
   ts=q()['texts'];vs=[t for t in ts if t['text']==prefix] or [t for t in ts if t['text'].startswith(prefix)]
   assert vs,(prefix,q()['ui']['page'],[v['text'] for v in ts])
   t=vs[-1];tap(t['x'],t['baseline']-5,prefix)
  def tap(x,y,name):
   p.evaluate('qaRtap=null');p.touchscreen.tap(can['x']+x*sc,can['y']+y*sc);p.clock.run_for(40)
   o['touches'].append({'name':name,'logical':[x,y],'hit':p.evaluate('qaRtap'),'pointer':p.evaluate('qaRpointer'),'after':q()['ui']['page']})
  label('继续守厨房');x=sample('live');assert x['ui']['page']=='workshop' and x['selectedLandmarksVisible']
  label('总图');x=sample('focus');assert x['ui']['page']=='district' and x['ui']['view']['mode']=='focus'
  gx,gy=144,(x['geom']['top']+x['geom']['bottom'])/2;tx,ty=(gx-56 if mapid==0 and w==390 else gx+56),gy-40
  pp=lambda xx,yy:{'x':can['x']+xx*sc,'y':can['y']+yy*sc}
  before=x['geom']['origin'];sess.send('Input.dispatchTouchEvent',{'type':'touchStart','touchPoints':[pp(gx,gy)]})
  for u in (.25,.5,.75,1):
   sess.send('Input.dispatchTouchEvent',{'type':'touchMove','touchPoints':[pp(gx+(tx-gx)*u,gy+(ty-gy)*u)]});p.clock.run_for(16)
   sample('drag phase '+str(u))
  sess.send('Input.dispatchTouchEvent',{'type':'touchEnd','touchPoints':[]});p.clock.run_for(40)
  x=sample('drag focus');o['touches'].append({'name':'native map drag','pointer':p.evaluate('qaRpointer'),'after':x['ui']['page'],'originBefore':before,'originAfter':x['geom']['origin']})
  assert x['ui']['page']=='district' and x['ui']['view']['manual'] and before!=x['geom']['origin'],(before,x['geom']['origin'])
  rails=x['actualRail']['hit'];r=rails[0];z=x['ui']['view']['z']
  tap(r['x']+1.5,r['y']+2,'rail padded left minus');hit=o['touches'][-1]['hit'];assert hit and hit['rect']==[r[k] for k in ('x','y','w','h')] and q()['ui']['view']['z']<z
  sample('rail minus')
  r=rails[2];z=q()['ui']['view']['z'];tap(r['x']+r['w']-1.5,r['y']+r['h']-2,'rail padded right plus');hit=o['touches'][-1]['hit'];assert hit and hit['rect']==[r[k] for k in ('x','y','w','h')] and q()['ui']['view']['z']>z
  x=sample('rail plus')
  r=rails[1];tap(r['x']+r['w']-1.5,r['y']+r['h']/2,'rail visual gap fit');hit=o['touches'][-1]['hit'];assert hit and hit['rect']==[r[k] for k in ('x','y','w','h')]
  x=sample('fit');assert x['ui']['view']['mode']=='fit'
  r=x['actualRail']['hit'][1];tap(r['x']+1.5,r['y']+1.5,'fit middle top left edge');hit=o['touches'][-1]['hit'];assert hit and hit['rect']==[r[k] for k in ('x','y','w','h')] and q()['ui']['view']['mode']=='focus'
  x=sample('refocus from fit edge')
  r=x['actualRail']['hit'][1];tap(r['x']+r['w']-1.5,r['y']+r['h']/2,'focus middle right edge');hit=o['touches'][-1]['hit'];assert hit and hit['rect']==[r[k] for k in ('x','y','w','h')] and q()['ui']['view']['mode']=='fit'
  x=sample('fit restored')
  dest=2;pl=x['mapPlates'][dest*2+1]['rect'];tap(pl[0]+pl[2]/2,pl[1]+pl[3]/2,'actual room2 status plaque')
  x=sample('neighbor');assert x['ui']['page']=='workshop' and x['ui']['room']==dest
  label('总图');
  if q()['ui']['view']['mode']!='fit':label('全览')
  x=sample('fit again');assert x['ui']['view']['mode']=='fit'
  label('回己灶');x=sample('return own');assert x['ui']['page']=='workshop' and x['ui']['room']==x['ui']['player']==0
  o['pass']=not o['errors'] and all(v['pointer']['trusted'] and v['pointer']['kind']=='touch' for v in o['touches'])
 except Exception as e:o.update(pass_=False,error=str(e)[:1200],trace=traceback.format_exc()[-1800:]);o['pass']=False
 finally:p.close()
 return o
assert A.log.resolve().parent==D
with A.log.open('x',encoding='utf-8') as f,sync_playwright() as pw:
 f.write(json.dumps({'kind':'source','lock':LOCK,'candidate':A.candidate,'screenSHA':sha(source),'entrySHA':sha(html.replace(screen,source,1)),'probeSHA':sha(inst+HOOK),'fixtures':{m:{'danger':v['danger'],'quote':v['quote'],'t':v['state']['t'],'hp':v['state']['rooms'][0]['hp'],'door':v['state']['rooms'][0]['door']}for m,v in fixtures.items()}},ensure_ascii=False)+'\n');f.flush()
 br=pw.chromium.launch(executable_path=str(ROOT/'R49-browser-test/chrome-headless-shell-linux64/chrome-headless-shell'),args=['--no-sandbox','--disable-dev-shm-usage','--disable-gpu-shader-disk-cache','--disable-cache','--disk-cache-size=1'])
 try:
  for mapid in fixtures:
   for w in (320,390):
    if A.width not in (None,w):continue
    for safe in (('none','extreme') if w==320 else ('none',)):
     if A.safe not in (None,safe):continue
     o=run(br,mapid,w,safe);f.write(json.dumps(o,ensure_ascii=False,separators=(',',':'))+'\n');f.flush()
     print(mapid,w,safe,o['pass'],o.get('canvas'),[(v['tag'],v['coverage']['stageUnion'])for v in o['samples'] if 'coverage'in v],o.get('error','')[:240],flush=True)
 finally:br.close()
