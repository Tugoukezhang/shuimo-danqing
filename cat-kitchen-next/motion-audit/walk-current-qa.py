"""11gdrpmfr current actual body-pose continuity audit. Numeric Canvas contracts only."""
from pathlib import Path
import argparse,hashlib,json,math,runpy,subprocess,traceback
from playwright.sync_api import sync_playwright
D=Path('stage-rail-restored-00912cf').resolve();ROOT=D.parent;BASE=ROOT/'R50-restored-clean'
P=argparse.ArgumentParser();P.add_argument('--candidate',action='store_true');P.add_argument('--width',type=int,choices=[320,390]);P.add_argument('--log',required=True,type=Path);A=P.parse_args()
html,meta,src=runpy.run_path(str(D/'map-audit/assemble-district-rail.py'))['build_sources'](BASE,D,D/'map-audit')
sha=lambda b:hashlib.sha256(b if isinstance(b,bytes)else b.encode()).hexdigest()
assert meta['entrySHA256']=='9930dd0f062a1379860f3ab181aec8122796b5aef2f5cb795da0e6c43e92bd40' and meta['screenSHA256']=='055544d2c52839855fc424b7337b0401f6e9cd41b1ca2e5ac798b8cc6710f234' and meta['rulesSHA256']=='48c27f661f37c3eb3f772796b6021c55cf27917ca00e0ad2e8265cde96f724ae' and meta['embeddedMediaChecked']==45 and not meta['savedMedia']
rulejs=src['rules'];screen=src['screen']
FIXTURE=r"""
const fs=require('node:fs'),Module=require('node:module'),path=require('node:path'),assert=require('node:assert/strict');
const file=path.resolve(process.argv[1]),m=new Module(file,module);m.filename=file;m.paths=Module._nodeModulePaths(path.dirname(file));m._compile(fs.readFileSync(0,'utf8'),file);const R=m.exports;
const map=9,s=R.create(map,false,{wins:0,rounds:0,muted:true,firstGuide:'done'});
assert(R.trailCalibrate(s,'novice',123456+map));R.trailLobbyInit(s);R.seat(s,0);delete s.foyer;s.workshop=true;s.sceneUIVersion=42;s.rooms.forEach((r,i)=>{r.worldRoom=i;r.worldMap=s.map;r.layoutVersion=s.layoutVersion||1;});
for(let k=0;k<40&&s.status==='live';k++)R.second(s);
const c=s.cats.find(c=>c.kind==='掘地猫'&&c.room===2);
assert(c?.walk===2&&c.treadChecked&&!c.treadHold&&s.status==='live'&&s.t===40);
console.log(JSON.stringify(s));
"""
fixture=json.loads(subprocess.check_output(['node','-e',FIXTURE,str(BASE/'wechat/rules.js')],input=rulejs.encode()))
line="if(!walkingSheet&&walking&&pose===1&&plant)pose=0;"
replacement="// A single authored walk pose remains a walk pose while the cat is actually moving; idle is chosen only by the state presenter."
assert screen.count(line)==1
candidate=screen.replace(line,replacement,1) if A.candidate else screen
subprocess.run(['node','--check'],input=candidate,text=True,capture_output=True,check=True)
def probe(s):
 def once(a,b):
  nonlocal s
  assert s.count(a)==1,(a,s.count(a));s=s.replace(a,b,1)
 mark='function draw(now){';once(mark,mark+'window.qaM={bodies:[],texts:[],frame:now};window.qaMDrawing=null;')
 mark='function body(kind,pose,x,foot,size,face,walking,motion={}){'
 once(mark,mark+"const qm={kind,inputPose:pose,x,foot,size,face,walking,age:motion.age??null,actionAge:motion.actionAge??null,hitAge:motion.hitAge??null,actor:motion.shotActor?s.cats.indexOf(motion.shotActor):-1};qaM.bodies.push(qm);")
 mark=line if not A.candidate else replacement
 once(mark,mark+"\n  qm.drawPose=pose;qm.plant=plant;qm.walkingSheet=walkingSheet;qm.attackSheet=attackSheet;qm.stride=stride;")
 mark='if(walkingSheet)motionCell(sheet,0,walkingFrame,-size/2,-size*.96,size);'
 once(mark,"qm.footTransform=[x+lean,foot-bounce,bodyScaleX,bodyScaleY];window.qaMDrawing=qm;"+mark)
 mark='else catArt(kind,pose,-size/2,-size*catFootOffset50(kind,pose),size);'
 once(mark,mark+'window.qaMDrawing=null;')
 mark='const trail=R.trailActive(s),travelling=R.trailTravelling(s),project=overviewCamera(),z=project.z;'
 once(mark,mark+"qaM.rooms=worlds.map(w=>[project(w),project({x:w.x+w.w,y:w.y+w.h})]);")
 mark='g.restore();env.frame(draw);'
 once(mark,"qaM.ui={page,room,player:s.player,t:s.t,status:s.status,clock,scenePaused,active:defenseClock.now(),view:mapViews.def.mode,sceneTop,sceneBottom,cats:s.cats.map(c=>({kind:c.kind,room:c.room,walk:c.walk,hp:c.hp,dig:c.dig,inside:c.inside,entryStep:c.entryStep,hitAt:c.hitAt,skillAt:c.skillAt})),rooms:s.rooms.map(r=>({hp:r.hp,door:r.door,food:r.food})),state:JSON.stringify(s),receipts:impactLedger.records(s,s.t).map(r=>({actor:s.cats.indexOf(r.actor),kind:r.actor.kind,room:r.room,target:r.actualTarget,damage:r.damage,index:r.index,t:r.t}))};"+mark)
 return s
inst=probe(candidate)
subprocess.run(['node','--check'],input=inst,text=True,capture_output=True,check=True)
entry=html.replace(screen,inst,1)
HOOK=r"""(()=>{
const C=CanvasRenderingContext2D.prototype,ft=C.fillText,di=C.drawImage;
window.qaM={bodies:[],texts:[]};window.qaMDrawing=null;window.qaTouch=null;
const main=g=>g.canvas===document.querySelector('canvas');
C.fillText=function(t,x,y,...a){
 if(main(this)){const m=this.getTransform(),k=360/this.canvas.width,q=this.measureText(String(t)),w=Math.min(q.width,a[0]??Infinity)*Math.abs(m.a)*k;qaM.texts.push({text:String(t),x:(m.a*x+m.c*y+m.e)*k+(this.textAlign==='center'?0:['end','right'].includes(this.textAlign)?-w/2:w/2),y:(m.b*x+m.d*y+m.f)*k})}
 return ft.call(this,t,x,y,...a);
};
C.drawImage=function(im,...a){
 if(main(this)&&window.qaMDrawing&&a.length===8){const m=this.getTransform(),k=360/this.canvas.width;qaMDrawing.crop={source:[im.naturalWidth||im.width,im.naturalHeight||im.height,...a.slice(0,4)],dst:a.slice(4),matrix:[m.a*k,m.b*k,m.c*k,m.d*k,m.e*k,m.f*k]};}
 return di.call(this,im,...a);
};
window.addEventListener('pointerup',e=>window.qaTouch={trusted:e.isTrusted,kind:e.pointerType,x:e.clientX,y:e.clientY},true);
})();"""
URL='http://motion-audit.invalid/play.html'
def run(br,w):
 h=568 if w==320 else 844
 r={'width':w,'height':h,'candidate':A.candidate,'samples':[],'touches':[],'errors':[]}
 p=br.new_page(viewport={'width':w,'height':h},device_scale_factor=2,has_touch=True,is_mobile=True)
 p.route('**/*',lambda a:a.fulfill(status=200,content_type='text/html;charset=utf-8',body=entry) if a.request.url==URL else a.abort())
 start="if(localStorage.getItem('kitchen-room-v1')===null)localStorage.setItem('kitchen-room-v1',"+json.dumps(json.dumps(fixture,ensure_ascii=False,separators=(',',':')))+");"+HOOK
 p.add_init_script(start);p.on('pageerror',lambda e:r['errors'].append(str(e)))
 try:
  p.goto(URL,wait_until='load');p.wait_for_function("Object.keys(assets).length===36&&Object.values(assets).every(a=>a.naturalWidth)&&qaM.texts.some(a=>a.text==='继续守厨房')",timeout=20000)
  from datetime import datetime,timezone,timedelta
  origin=datetime(2026,1,1,tzinfo=timezone.utc);p.clock.install(time=origin);p.clock.pause_at(origin+timedelta(seconds=1));p.clock.run_for(100)
  can=p.locator('canvas').bounding_box();sc=can['width']/360;r['canvas']=can
  def q():return p.evaluate('qaM')
  def tap(x,y,name):
   p.touchscreen.tap(can['x']+x*sc,can['y']+y*sc);p.clock.run_for(32);r['touches'].append({'name':name,'trusted':p.evaluate('qaTouch'),'page':q()['ui']['page'],'room':q()['ui']['room']})
  def label(txt):
   vals=[v for v in q()['texts']if v['text']==txt];assert vals,(txt,[v['text']for v in q()['texts']])
   v=vals[-1];tap(v['x'],v['y']-5,txt)
  def snap(tag):
   z=q();u=z['ui'];state=u.pop('state');u['ruleSH']=sha(state);raw=p.evaluate("localStorage.getItem('kitchen-room-v1')");u['saveSH']=sha(raw);u['saveT']=json.loads(raw)['t']
   z['bodies']=[b for b in z['bodies']if b['kind']=='掘地猫'and b['actor']>=0]
   z['texts']=[];r['samples'].append(dict(tag=tag,**z));return z
  def enter():
   label('继续守厨房');assert q()['ui']['page']=='workshop'
   label('总图');assert q()['ui']['page']=='district'
   if q()['ui']['view']!='fit': label('全览')
   x,y=q()['rooms'][2];tap((x['x']+y['x'])/2,(x['y']+y['y'])/2,'actual room2')
   assert q()['ui']['page']=='workshop' and q()['ui']['room']==2
  enter();snap('initial')
  for k in range(10):p.clock.run_for(50);snap('walk')
  label('暂停');a=snap('paused');assert a['ui']['scenePaused']
  p.clock.run_for(400);b=snap('pause held');assert b['ui']['clock']==a['ui']['clock'] and b['ui']['ruleSH']==a['ui']['ruleSH'] and b['bodies']==a['bodies']
  label('继续守厨房');snap('resumed')
  while q()['ui']['t']<41:p.clock.run_for(50);snap('walk until save')
  a=snap('pre reload');assert a['ui']['saveT']==41
  p.reload(wait_until='load')
  for attempt in range(30):
   p.clock.run_for(100)
   if p.evaluate("typeof assets!=='undefined'&&Object.keys(assets).length===36&&Object.values(assets).every(a=>a.naturalWidth)&&qaM.texts.some(a=>a.text==='继续守厨房')"):break
   p.wait_for_timeout(50)
  else:raise AssertionError('reload title/decoded assets not ready under virtual clock')
  assert q()['ui']['t']==41
  enter();snap('reloaded')
  for k in range(120):
   if q()['ui']['status']!='live':break
   p.clock.run_for(50 if q()['ui']['t']<42 else 150);snap('natural follow')
  end=snap('end');assert end['ui']['status']!='live' and end['ui']['page']=='ending'
  p.clock.run_for(900);snap('terminal held')
  r['pass']=not r['errors'] and all(a['trusted']['trusted'] and a['trusted']['kind']=='touch' for a in r['touches'])
 except Exception as e:r.update(error=str(e)[:1400],trace=traceback.format_exc()[-2200:],pass_=False);r['pass']=False
 finally:p.close()
 return r
assert A.log.resolve().parent==D/'map-audit'
with A.log.open('x',encoding='utf-8') as f,sync_playwright() as pw:
 f.write(json.dumps({'screenSHA':sha(candidate),'entrySHA':sha(html.replace(screen,candidate,1)),'probeSHA':sha(inst+HOOK),'fixtureSHA':sha(json.dumps(fixture,sort_keys=True)),'candidate':A.candidate},ensure_ascii=False)+'\n');f.flush()
 br=pw.chromium.launch(executable_path=str(ROOT/'R49-browser-test/chrome-headless-shell-linux64/chrome-headless-shell'),args=['--no-sandbox','--disable-dev-shm-usage','--disable-cache','--disable-gpu-shader-disk-cache','--disk-cache-size=1'])
 try:
  for w in (320,390):
   if A.width not in (None,w):continue
   r=run(br,w);f.write(json.dumps(r,ensure_ascii=False,separators=(',',':'))+'\n');f.flush()
   a=[b for s in r['samples']for b in s['bodies']if b['walking'] and b['inputPose']==1 and b.get('crop')]
   print(w,r['pass'],len(r['samples']),len(a),sum(b['drawPose']==0 for b in a),r.get('error','')[:240],flush=True)
 finally:br.close()
