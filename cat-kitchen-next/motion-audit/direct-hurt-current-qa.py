"""11gdrpmfrw actual single projectile hurt / contact audit. Numeric Canvas contracts only."""
from pathlib import Path
import argparse,hashlib,json,math,runpy,subprocess,traceback
from playwright.sync_api import sync_playwright
D=Path('stage-rail-restored-00912cf').resolve();ROOT=D.parent;BASE=ROOT/'R50-restored-clean'
P=argparse.ArgumentParser();P.add_argument('--candidate',action='store_true');P.add_argument('--width',type=int,choices=[320,390]);P.add_argument('--log',required=True,type=Path);A=P.parse_args()
html,meta,src=runpy.run_path(str(D/'motion-audit/assemble-walk-state.py'))['build_sources'](BASE,D,D/'motion-audit')
sha=lambda b:hashlib.sha256(b if isinstance(b,bytes)else b.encode()).hexdigest()
assert meta['entrySHA256']=='08a7f2526b22b80e1147dfbea648d55f90354926f7eef178a2d4bc8d7d12e815' and meta['screenSHA256']=='56448ab527fa663bb540b8d5bd7963e0ce90c7dfaf519506c9590fc5bde6d01e' and meta['rulesSHA256']=='48c27f661f37c3eb3f772796b6021c55cf27917ca00e0ad2e8265cde96f724ae' and meta['embeddedMediaChecked']==45 and not meta['savedMedia']
rulejs=src['rules'];screen=src['screen']
FIXTURE=r"""
const fs=require('node:fs'),Module=require('node:module'),path=require('node:path'),assert=require('node:assert/strict');
const file=path.resolve(process.argv[1]),m=new Module(file,module);m.filename=file;m.paths=Module._nodeModulePaths(path.dirname(file));m._compile(fs.readFileSync(0,'utf8'),file);const R=m.exports;
const map=0,s=R.create(map,false,{wins:0,rounds:0,muted:true,firstGuide:'done'});
assert(R.trailCalibrate(s,'novice',123456));R.trailLobbyInit(s);R.seat(s,0);delete s.foyer;s.workshop=true;s.sceneUIVersion=42;s.rooms.forEach((r,i)=>{r.worldRoom=i;r.worldMap=s.map;r.layoutVersion=s.layoutVersion||1;});
for(let k=0;k<20;k++)R.second(s);
assert(R.build(s,0,0,'spray'));
for(let k=20;k<32;k++)R.second(s);
const c=s.cats.find(c=>c.kind==='橘猫'&&c.room===0);
assert(c?.walk===0&&c.hp===25&&s.t===32&&s.status==='live'&&s.rooms[0].door===90);
console.log(JSON.stringify(s));
"""
fixture=json.loads(subprocess.check_output(['node','-e',FIXTURE,str(BASE/'wechat/rules.js')],input=rulejs.encode()))
line="// A single authored walk pose remains a walk pose while the cat is actually moving; idle is chosen only by the state presenter."
assert screen.count(line)==1
def adapt(s):
 for a,b in [["const bodies=new Map(),guns=new Map();\n  function beginFrame()","const bodies=new Map(),guns=new Map();let directHurt=new WeakMap();\n  function beginFrame()"],["if(!detail||!actor||!event)return;\n   for(const f of flights){","if(!detail||!actor||!event)return;\n   let single=null,count=0;\n   for(const f of flights){"],["f.receipt=detail;f.miss=!!detail.miss;f.frozen=!!detail.freezeApplied;\n   }\n  }\n  // A projectile","f.receipt=detail;f.miss=!!detail.miss;f.frozen=!!detail.freezeApplied;\n    if(f.actualSource===true){single=f;count++;}\n   }\n   // Only a uniquely allocated, non-passive, living, committed direct hit\n   // can identify which visual contact owns the hurt pose. All unknown/mixed\n   // receipt cases retain existing fallback timing.\n   if(count===1&&detail.actualFireSlots?.length===1&&detail.committedProjectileDamage>0&&detail.passiveDamage===0&&!detail.miss&&!detail.revived&&!detail.actorDeadAfterRevive&&Number.isFinite(single.at+single.duration))directHurt.set(actor,{t:detail.t,at:single.at+single.duration});\n  }\n  function hurtAge(actor,t,now){const hit=directHurt.get(actor);return hit&&hit.t===t&&Number.isFinite(now)?now-hit.at:null;}\n  function clearHurt(){directHurt=new WeakMap();}\n  // A projectile"],["return {beginFrame,body,gun,target,source,bind,effect};","return {beginFrame,body,gun,target,source,bind,effect,hurtAge,clearHurt};"],["guardianFlash=null;manualControl11.clear();repairFeedback.clear();","guardianFlash=null;shotContact.clearHurt();manualControl11.clear();repairFeedback.clear();"],["function combatPose(c,legacy,attack=false,ignoreOrdinaryMarker=false,ignoreManualHit=false){","function combatPose(c,legacy,attack=false,ignoreOrdinaryMarker=false,ignoreManualHit=false,directHurtAge=null){"],["if(!ignoreManualHit&&c.hitAt===s.t&&clock>=280&&clock<720&&!c.walk)return 3;","if(!ignoreManualHit&&c.hitAt===s.t&&!c.walk&&(directHurtAge===null?clock>=280&&clock<720:directHurtAge>=0&&directHurtAge<440))return 3;"],["const manualHurt=manualControl11.active(s,c,defenseClock.now());\n  const pose=manualHurt?.active?3:combatPose(c,c.walk?0:2,attack,ordinaryMarker,!!manualHurt?.sameBeat);","const manualHurt=manualControl11.active(s,c,defenseClock.now());\n  const directHurtAge=c.hitAt===s.t&&!c.walk&&!manualHurt?.sameBeat?shotContact.hurtAge(c,s.t,defenseClock.now()):null;\n  const pose=manualHurt?.active?3:combatPose(c,c.walk?0:2,attack,ordinaryMarker,!!manualHurt?.sameBeat,directHurtAge);"],["hitAge:manualHurt?.active?manualHurt.age:c.hitAt===s.t&&!manualHurt?.sameBeat?Math.max(0,clock-280):undefined,","hitAge:manualHurt?.active?manualHurt.age:c.hitAt===s.t&&!manualHurt?.sameBeat?Math.max(0,directHurtAge??(clock-280)):undefined,"]]:
  assert s.count(a)==1,a[:100]
  s=s.replace(a,b,1)
 return s
candidate=adapt(screen) if A.candidate else screen
subprocess.run(['node','--check'],input=candidate,text=True,capture_output=True,check=True)
def probe(s):
 def once(a,b):
  nonlocal s
  assert s.count(a)==1,(a,s.count(a));s=s.replace(a,b,1)
 mark='function draw(now){';once(mark,mark+'window.qaM={bodies:[],texts:[],flightDraws:[],frame:now};window.qaMDrawing=null;')
 mark='function body(kind,pose,x,foot,size,face,walking,motion={}){'
 once(mark,mark+"const qm={kind,inputPose:pose,x,foot,size,face,walking,age:motion.age??null,actionAge:motion.actionAge??null,hitAge:motion.hitAge??null,actor:motion.shotActor?s.cats.indexOf(motion.shotActor):-1};qaM.bodies.push(qm);")
 mark=line
 once(mark,mark+"\n  qm.drawPose=pose;qm.plant=plant;qm.walkingSheet=walkingSheet;qm.attackSheet=attackSheet;qm.stride=stride;")
 mark='if(walkingSheet)motionCell(sheet,0,walkingFrame,-size/2,-size*.96,size);'
 once(mark,"qm.footTransform=[x+lean,foot-bounce,bodyScaleX,bodyScaleY];window.qaMDrawing=qm;"+mark)
 mark='else catArt(kind,pose,-size/2,-size*catFootOffset50(kind,pose),size);'
 once(mark,mark+'window.qaMDrawing=null;')
 mark='const trail=R.trailActive(s),travelling=R.trailTravelling(s),project=overviewCamera(),z=project.z;'
 once(mark,mark+"qaM.rooms=worlds.map(w=>[project(w),project({x:w.x+w.w,y:w.y+w.h})]);")
 mark='if(t<=1)projectile(start.x+(b.x-start.x)*t,start.y+(b.y-start.y)*t,b.x-start.x,b.y-start.y,f.ice,scale);'
 once(mark,"qaM.flightDraws.push({room:f.room,actor:s.cats.indexOf(f.actor),kind:f.actor?.kind,t:f.receipt.t,slot:f.slot,arrive:f.at+f.duration,now:defenseClock.now(),elapsed,progress:t,mode:t<=1?'flight':shotContact.effect(f)?'impact':'none',start,b,damage:f.receipt.committedProjectileDamage,miss:f.miss});"+mark)
 mark='g.restore();env.frame(draw);'
 once(mark,"qaM.ui={page,room,player:s.player,t:s.t,status:s.status,clock,scenePaused,active:defenseClock.now(),view:mapViews.def.mode,sceneTop,sceneBottom,cats:s.cats.map(c=>({kind:c.kind,room:c.room,walk:c.walk,hp:c.hp,dig:c.dig,inside:c.inside,entryStep:c.entryStep,hitAt:c.hitAt,skillAt:c.skillAt})),rooms:s.rooms.map(r=>({hp:r.hp,door:r.door,food:r.food})),state:JSON.stringify(s),shotResults:terminalShotResults.map(v=>({kind:v.actor.kind,actor:s.cats.indexOf(v.actor),t:v.detail.t,room:v.detail.room,damage:v.detail.committedProjectileDamage,passive:v.detail.passiveDamage,miss:v.detail.miss,revived:v.detail.revived,dead:v.detail.actorDeadAfterRevive,slots:v.detail.actualFireSlots})),flights:flights.filter(v=>v.receipt&&v.actualSource!==false).map(v=>({kind:v.actor?.kind,t:v.receipt.t,room:v.room,slot:v.slot,at:v.at,duration:v.duration,arrive:v.at+v.duration,damage:v.receipt.committedProjectileDamage,miss:v.miss})),receipts:impactLedger.records(s,s.t).map(r=>({actor:s.cats.indexOf(r.actor),kind:r.actor.kind,room:r.room,target:r.actualTarget,damage:r.damage,index:r.index,t:r.t}))};"+mark)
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
  def label(txt):
   vals=[v for v in q()['texts']if v['text']==txt];assert vals,(txt,[v['text']for v in q()['texts']])
   v=vals[-1];p.touchscreen.tap(can['x']+v['x']*sc,can['y']+(v['y']-5)*sc);p.clock.run_for(32);r['touches'].append({'name':txt,'trusted':p.evaluate('qaTouch'),'page':q()['ui']['page'],'room':q()['ui']['room']})
  def snap(tag):
   z=q();u=z['ui'];state=u.pop('state');u['ruleSH']=sha(state);raw=p.evaluate("localStorage.getItem('kitchen-room-v1')");u['saveSH']=sha(raw);u['saveT']=json.loads(raw)['t']
   z['bodies']=[b for b in z['bodies']if b['kind']=='橘猫'];z['texts']=[];r['samples'].append(dict(tag=tag,**z));return z
  def advance(dt,tag):
   p.clock.run_for(dt);return snap(tag)
  label('继续守厨房');assert q()['ui']['page']=='workshop' and q()['ui']['room']==0
  snap('entered')
  for k in range(80):
   if q()['ui']['t']>=33:break
   advance(32,'before first shot')
  assert q()['ui']['t']==33
  a=snap('committed first');assert len(a['ui']['shotResults'])==1 and a['ui']['shotResults'][0]['damage']==5
  for k in range(40):
   if q()['ui']['clock']>=304:break
   advance(16,'first contact')
  label('暂停');a=snap('paused pre-contact');assert a['ui']['scenePaused']
  b=advance(400,'pause held');assert (b['ui']['clock'],b['ui']['active'],b['bodies'],b['flightDraws'],b['ui']['ruleSH'])==(a['ui']['clock'],a['ui']['active'],a['bodies'],a['flightDraws'],a['ui']['ruleSH'])
  label('继续守厨房');snap('resumed')
  for k in range(90):
   if q()['ui']['t']>=34:break
   advance(16,'first contact continued')
  a=snap('before reload');assert a['ui']['t']==a['ui']['saveT']==34
  p.reload(wait_until='load')
  for attempt in range(30):
   p.clock.run_for(100)
   if p.evaluate("typeof assets!=='undefined'&&Object.keys(assets).length===36&&Object.values(assets).every(a=>a.naturalWidth)&&qaM.texts.some(a=>a.text==='继续守厨房')"):break
   p.wait_for_timeout(50)
  else:raise AssertionError('reload title/decoded assets not ready under virtual clock')
  assert q()['ui']['t']==34
  label('继续守厨房');a=snap('reloaded')
  assert a['ui']['t']==34 and not a['ui']['flights'] and not a['ui']['shotResults']
  for k in range(240):
   if q()['ui']['t']>=38:break
   advance(32,'after reload')
  end=snap('after target defeated');assert end['ui']['t']==38 and not any(c['kind']=='橘猫' and c['room']==0 for c in end['ui']['cats']) and not end['bodies']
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
   a=[b for v in r['samples']for b in v['bodies']if b.get('crop') and b['drawPose']==3]
   print(w,r['pass'],len(r['samples']),len(a),r.get('error','')[:240],flush=True)
 finally:br.close()
