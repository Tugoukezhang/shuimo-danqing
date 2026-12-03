"""Stage8 actual Chromium numeric Canvas text + map camera audit; no raster reads/writes.
Legal fixture via real Rules, rendered H5 served only in process memory.
CDP inset overrides are explicitly emulation, not a real iPhone notch/device test.
"""
from pathlib import Path
import argparse,hashlib,json,re,runpy,subprocess,traceback,math
from playwright.sync_api import sync_playwright
D=Path(__file__).resolve().parent; N=D.parents[1]; ROOT=N.parent; BASE=ROOT/'R50-restored-clean'
P=argparse.ArgumentParser();P.add_argument('--log',required=True,type=Path);P.add_argument('--map',type=int,choices=[0,9,18]);P.add_argument('--width',type=int,choices=[320,390]);P.add_argument('--safe',choices=['none','extreme']);P.add_argument('--candidate',action='store_true');A=P.parse_args()
S=N/'restore-git-causal-dfcf8d3'
html,meta,src=runpy.run_path(str(S/'assemble-causal-vfx.py'))['build_sources'](BASE,N/'restore-git-ui-8f2ad82',S,game=N/'restore-git-game-22c99c9',release=N/'restore-git-release-fbe67f5',ground=N/'restore-git-ground-d1f15f9')
sha=lambda x:hashlib.sha256(x.encode() if isinstance(x,str) else x).hexdigest()
LOCK={'screenSHA256':'cac63b638232446a222f5ea40df67808646115359d0267b98820f961fe5ff03b','rulesSHA256':'8e91bde3ddbf76029493b14f2ae2b2e43501c01295b762400313e3a6fe25a941','entrySHA256':'888ecc169f4caa4a406e2321e9e57fb0ddebd382870059af20c6b839eae4bf88','hostSHA256':'4fce83a029913d0f824338d9fc5f769b606e49121b5670a50560d56d1aea41b2','nativeSHA256':'ed54f25576af07ec35a46275db41c72c14101bba7efe4b987411aaa5c14e7fa9'}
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
 mark='function mapLabel44(x,y,w,h,name,status){';edit(mark,mark+"qaR.mapArgs.push({x,y,w,h,name,status});")
 mark="function chefMotion(pose,x,foot,size,preview=s.record.outfit||0,mode='idle',age=0,face=1,moving=false){";edit(mark,mark+"qaR.roles.push({kind:'chef',x,foot,size,pose,mode});")
 mark='function body(kind,pose,x,foot,size,face,walking,motion={}){';edit(mark,mark+"qaR.roles.push({kind:'cat',x,foot,size,pose});")
 mark='function draw(now){';edit(mark,mark+"qaR={texts:[],roles:[],mapArgs:[],paints:[]};")
 mark='g.restore();env.frame(draw);';edit(mark,"qaR.ui={page,viewH,room,player:s.player,t:s.t,status:s.status,drawer:sceneDrawer,paused:scenePaused,travel:s.trail?.travel?{to:s.trail.travel.to,hp:s.trail.travel.hp,elapsed:s.trail.travel.elapsed}:null,occupancy:s.trail?.occupancy,movesUsed:s.trail?.movesUsed||0,rooms:s.rooms.map(r=>({food:r.food,hp:r.hp,door:r.door})),cats:s.cats.filter(c=>!c.delay&&c.hp>0).map(c=>({room:c.room,hp:c.hp,kind:c.kind})),view:{mode:mapViews.def.mode,z:mapViews.def.z},buttons:buttons.map(b=>({x:b.x,y:b.y,w:b.w,h:b.h}))};"+mark)
 mark='const b=inputGuardStage3.pick(buttons,x,y,!!panInfo44(x,y));if(b){';edit(mark,mark+"qaRtap={x,y,rect:[b.x,b.y,b.w,b.h]};")
 return s
HOOK=r"""(()=>{
const p=CanvasRenderingContext2D.prototype,ft=p.fillText,di=p.drawImage;
window.qaR={texts:[],roles:[],mapArgs:[],paints:[]};window.qaRtap=null;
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
source=screen
if A.candidate:
 source=runpy.run_path(str(D/'map-status-adapter.py'))['adapt_screen'](screen,(D/'map-status.json').read_text())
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
     if not (g['kind']=='district' and 203<=px<=354 and bot-45<=py<=bot-3):pv+=1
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
  p.clock.install();p.clock.pause_at(p.evaluate('Date.now()/1000')+.12);p.clock.run_for(55)
  def q():return p.evaluate('qaR')
  can=p.locator('canvas').bounding_box();sc=can['width']/360
  o['canvas']=can;o['scale']=sc;o['backing']=p.evaluate("(()=>{const c=document.querySelector('canvas'),s=getComputedStyle(document.body);return {w:c.width,h:c.height,dpr:devicePixelRatio,safe:[s.paddingTop,s.paddingRight,s.paddingBottom,s.paddingLeft].map(parseFloat)}})()")
  def sample(tag):
   x=q();geo=x.get('geom');ui=x['ui'];ts=x['texts']
   # only real visible text metadata. Record CSS ink extents, including compression,
   # not screenshots, atlas pixels, or fake visual glyph-height claims.
   for t in ts:t['cssFont']=round(t['font']*sc,3);t['cssInk']=[round(a*sc,3) for a in t['ink']]
   x['roles']=[dict(v,cssBox=round(v['size']*sc,3)) for v in x['roles']]
   x['paintsCount']=len(x.pop('paints'))
   if geo:
    x['coverage']=area(geo)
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
  label('全览');x=sample('fit');assert x['ui']['view']['mode']=='fit'
  label('回己灶');x=q();assert x['ui']['page']=='workshop' and x['ui']['room']==x['ui']['player']==0
  r=x['geom']['rooms'][0];tap(r['chef']['x'],r['chef']['y']-84*.46,'实际主厨');assert q()['ui']['drawer']['kind']=='chef'
  label('撤离厨房');x=sample('retreat quote');assert x['ui']['drawer']['kind']=='retreat'
  food=x['ui']['rooms'][0]['food'];label('确认撤离');x=sample('retreat focus');assert x['ui']['page']=='district' and x['ui']['travel'] and x['ui']['movesUsed']==1 and x['ui']['rooms'][0]['food']==food-ss['quote']['cost']
  label('找空灶');x=sample('retreat fit');assert x['ui']['view']['mode']=='fit'
  dest=ss['quote']['destinations'][0];a,b=x['geom']['rooms'][dest]['a'],x['geom']['rooms'][dest]['b'];tap((a['x']+b['x'])/2,(a['y']+b['y'])/2,'实际备用灶'+str(dest));assert q()['ui']['travel']['to']==dest;sample('retreat destination')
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
    for safe in ('none','extreme'):
     if A.safe not in (None,safe):continue
     o=run(br,mapid,w,safe);f.write(json.dumps(o,ensure_ascii=False,separators=(',',':'))+'\n');f.flush()
     print(mapid,w,safe,o['pass'],o.get('canvas'),[(v['tag'],v['coverage']['stageUnion'])for v in o['samples'] if 'coverage'in v],o.get('error','')[:240],flush=True)
 finally:br.close()
