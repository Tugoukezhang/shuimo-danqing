"""11gdrpmfrwhe actual core HUD typography audit; no raster reads/writes."""
from pathlib import Path
import argparse,hashlib,json,re,runpy,subprocess,traceback
from playwright.sync_api import sync_playwright
D=Path('stage-rail-restored-00912cf').resolve();ROOT=D.parent;BASE=ROOT/'R50-restored-clean'
P=argparse.ArgumentParser();P.add_argument('--log',required=True,type=Path);P.add_argument('--candidate',action='store_true');P.add_argument('--width',type=int,choices=[320,390]);P.add_argument('--safe',choices=['none','extreme']);P.add_argument('--stress',choices=['normal','long']);A=P.parse_args()
html,meta,src=runpy.run_path(str(D/'motion-audit/assemble-expired-hurt.py'))['build_sources'](BASE,D,D/'motion-audit')
sha=lambda x:hashlib.sha256(x if isinstance(x,bytes)else x.encode()).hexdigest()
assert meta['screenSHA256']=='be8c24c6a337ab57dd7e2c4f351d327c5acf174a9decead6ce7d20e993682ef3' and meta['entrySHA256']=='1788b892ae656b0c70455ce4aade557a71bff29b052236ab5529e3f93318b167' and meta['rulesSHA256']=='48c27f661f37c3eb3f772796b6021c55cf27917ca00e0ad2e8265cde96f724ae' and meta['embeddedMediaChecked']==45 and not meta['savedMedia']
screen=src['screen'];rules=src['rules']
FIXTURE=r"""
const fs=require('node:fs'),Module=require('node:module'),path=require('node:path'),assert=require('node:assert/strict');
const file=path.resolve(process.argv[1]),m=new Module(file,module);m.filename=file;m.paths=Module._nodeModulePaths(path.dirname(file));m._compile(fs.readFileSync(0,'utf8'),file);const R=m.exports;
const map=0,s=R.create(map,false,{wins:0,rounds:0,muted:true,firstGuide:'done'});
assert(R.trailCalibrate(s,'novice',123456));R.trailLobbyInit(s);R.seat(s,0);delete s.foyer;s.workshop=true;s.sceneUIVersion=42;s.rooms.forEach((r,i)=>{r.worldRoom=i;r.worldMap=s.map;r.layoutVersion=s.layoutVersion||1;});
for(let k=0;k<38&&s.status==='live';k++)R.second(s);
assert(s.t===38&&s.rooms[0].door===30&&s.status==='live');
console.log(JSON.stringify(s));
"""
normal=json.loads(subprocess.check_output(['node','-e',FIXTURE,str(BASE/'wechat/rules.js')],input=rules.encode()))
a="fitText(h.title.x,18,title,h.title.w,15,'#fff2d5',700);"
b="fitText(h.title.x,14.5,title,h.title.w,15,'#fff2d5',700);"
assert screen.count(a)==1
source=screen.replace(a,b,1) if A.candidate else screen
def probe(s):
 def edit(a,b):
  nonlocal s
  assert s.count(a)==1,(a[:100],s.count(a));s=s.replace(a,b,1)
 mark='function draw(now){';edit(mark,mark+"qaR={texts:[],paints:[],roles:[],statusRects:[],scope:null};")
 mark='function body(kind,pose,x,foot,size,face,walking,motion={}){';edit(mark,mark+"qaR.roles.push({kind,pose,x,foot,size,face,walking});")
 mark='function chefMotion(pose,x,foot,size,preview=s.record.outfit||0,mode=\'idle\',age=0,face=1,moving=false){';edit(mark,mark+"qaR.roles.push({kind:'chef',pose,x,foot,size,face,moving,mode});")
 mark='function hudStatusCommerce(x,y,w,h,icon,value,ratio,warning,fn){';edit(mark,mark+"qaR.statusRects.push({x,y,w,h,icon,value,ratio,warning});qaR.scope={kind:'status',x,y,w,h,icon,value};")
 mark='if(fn)target(x,y,w,h,fn);\n }\n function sceneHeader';edit(mark,"qaR.scope=null;"+mark)
 mark="fitText(35,top+19,hint,showSkip?251:315,13,'#fff2d4',650);";edit(mark,"qaR.scope={kind:'hint',rect:[35,top,showSkip?251:315,base-top],hint,urgent};"+mark+"qaR.scope=null;")
 mark='const trail=R.trailActive(s),travelling=R.trailTravelling(s),project=overviewCamera(),z=project.z;';edit(mark,mark+"qaR.roomTargets=worlds.map(w=>[project(w),project({x:w.x+w.w,y:w.y+w.h})]);")
 mark='g.restore();env.frame(draw);';edit(mark,"qaR.ui={page,viewH,room,player:s.player,t:s.t,status:s.status,clock,sceneTop,sceneBottom,drawer:sceneDrawer?.kind||null,paused:scenePaused,rooms:s.rooms.map(r=>({food:r.food,hp:r.hp,door:r.door})),state:JSON.stringify(s),buttons:buttons.map(b=>({x:b.x,y:b.y,w:b.w,h:b.h}))};"+mark)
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
URL='http://hud-audit.invalid/play.html'
def run(br,w,safe,stress):
 h=568 if w==320 else 844;r={'width':w,'height':h,'safe':safe,'stress':stress,'samples':[],'touches':[],'errors':[]}
 state=json.loads(json.dumps(normal));state['rooms'][0]['food']=12345 if stress=='long' else state['rooms'][0]['food']
 p=br.new_page(viewport={'width':w,'height':h},device_scale_factor=2,has_touch=True,is_mobile=True)
 cd=p.context.new_cdp_session(p)
 if safe=='extreme':cd.send('Emulation.setSafeAreaInsetsOverride',{'insets':{'top':74,'right':12,'bottom':48,'left':12}})
 p.route('**/*',lambda a:a.fulfill(status=200,content_type='text/html;charset=utf-8',body=entry) if a.request.url==URL else a.abort())
 p.add_init_script("localStorage.setItem('kitchen-room-v1',"+json.dumps(json.dumps(state,ensure_ascii=False,separators=(',',':')))+");"+HOOK);p.on('pageerror',lambda e:r['errors'].append(str(e)))
 try:
  p.goto(URL,wait_until='load');p.wait_for_function("Object.keys(assets).length===36&&Object.values(assets).every(a=>a.naturalWidth)&&qaR.texts.some(a=>a.text==='继续守厨房')",timeout=20000)
  from datetime import datetime,timezone,timedelta
  origin=datetime(2026,1,1,tzinfo=timezone.utc);p.clock.install(time=origin);p.clock.pause_at(origin+timedelta(seconds=1));p.clock.run_for(100)
  can=p.locator('canvas').bounding_box();sc=can['width']/360;r['canvas']=can;r['scale']=sc
  def q():return p.evaluate('qaR')
  def tap(x,y,name):
   p.evaluate('qaRtap=null');p.touchscreen.tap(can['x']+x*sc,can['y']+y*sc);p.clock.run_for(40);r['touches'].append({'name':name,'pointer':p.evaluate('qaRpointer'),'picked':p.evaluate('qaRtap'),'page':q()['ui']['page'],'drawer':q()['ui']['drawer']})
  def label(t):
   vals=[v for v in q()['texts']if v['text']==t];assert vals,(t,[v['text']for v in q()['texts']])
   a=vals[-1];tap(a['x'],a['baseline']-5,t)
  def sample(tag):
   z=q();u=z['ui'];u['ruleSHA']=sha(u.pop('state'));u['saveSHA']=sha(p.evaluate("localStorage.getItem('kitchen-room-v1')"));z['paintsSHA']=sha(json.dumps(z.pop('paints'),separators=(',',':'),ensure_ascii=False))
   for t in z['texts']:t['cssFont']=t['font']*sc;t['cssInk']=[v*sc for v in t['ink']]
   r['samples'].append(dict(tag=tag,**z));return z
  label('继续守厨房');a=sample('combat HUD');assert a['ui']['page']=='workshop' and a['ui']['room']==0
  f=next(v for v in a['ui']['buttons']if v=={'x':169,'y':0,'w':64,'h':62});tap(f['x']+f['w']/2,f['y']+f['h']/4,'actual wallet panel');a=sample('finance');assert a['ui']['drawer']=='finance'
  label('总图');a=sample('district HUD');assert a['ui']['page']=='district'
  if any(t['text']=='全览' for t in q()['texts']):label('全览')
  x,y=q()['roomTargets'][2];tap((x['x']+y['x'])/2,(x['y']+y['y'])/2,'actual forest kitchen room2');a=sample('ally HUD');assert a['ui']['page']=='workshop' and a['ui']['room']==2
  label('总图');a=sample('ally district');assert a['ui']['page']=='district'
  label('回己灶');a=sample('return own');assert a['ui']['page']=='workshop'
  label('暂停');a=sample('paused');assert a['ui']['paused']
  label('继续守厨房');a=sample('resumed');assert not a['ui']['paused'] and a['ui']['t']==38
  r['pass']=not r['errors'] and all(t['pointer']['trusted'] and t['pointer']['kind']=='touch' for t in r['touches'])
 except Exception as e:r.update(error=str(e)[:1400],trace=traceback.format_exc()[-1700:],pass_=False);r['pass']=False
 finally:p.close()
 return r
assert A.log.resolve().parent==D/'map-audit'
with A.log.open('x',encoding='utf-8') as f,sync_playwright() as pw:
 f.write(json.dumps({'screenSHA':sha(source),'entrySHA':sha(html.replace(screen,source,1)),'candidate':A.candidate,'probeSHA':sha(inst+HOOK)},ensure_ascii=False)+'\n');f.flush()
 br=pw.chromium.launch(executable_path=str(ROOT/'R49-browser-test/chrome-headless-shell-linux64/chrome-headless-shell'),args=['--no-sandbox','--disable-dev-shm-usage','--disable-gpu-shader-disk-cache','--disable-cache','--disk-cache-size=1'])
 try:
  for w in (320,390):
   if A.width not in (None,w):continue
   for safe in (('extreme',) if w==320 else ('none',)):
    if A.safe not in (None,safe):continue
    for stress in ('long',):
     if A.stress not in (None,stress):continue
     r=run(br,w,safe,stress);f.write(json.dumps(r,ensure_ascii=False,separators=(',',':'))+'\n');f.flush()
     print(w,safe,stress,r['pass'],len(r['samples']),r.get('error','')[:200],flush=True)
 finally:br.close()
