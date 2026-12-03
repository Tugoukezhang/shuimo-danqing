"""11gdrpmfrwh expired hurt explicit save / refresh audit. Numeric Canvas contracts only."""
from pathlib import Path
import argparse,hashlib,json,math,runpy,subprocess,traceback
from playwright.sync_api import sync_playwright
D=Path('stage-rail-restored-00912cf').resolve();ROOT=D.parent;BASE=ROOT/'R50-restored-clean'
P=argparse.ArgumentParser();P.add_argument('--candidate',action='store_true');P.add_argument('--width',type=int,choices=[320,390]);P.add_argument('--log',required=True,type=Path);A=P.parse_args()
html,meta,src=runpy.run_path(str(D/'motion-audit/assemble-direct-hurt.py'))['build_sources'](BASE,D,D/'motion-audit')
sha=lambda b:hashlib.sha256(b if isinstance(b,bytes)else b.encode()).hexdigest()
assert meta['entrySHA256']=='b4b6df0a39b70a006fac24a696ed76fd205a28da77da79b93bad8d4f33b0c93d' and meta['screenSHA256']=='782341805dc7b8ff42041a619a7e0f93990492db4ec03a4a87d39ae6fdd06a92' and meta['rulesSHA256']=='48c27f661f37c3eb3f772796b6021c55cf27917ca00e0ad2e8265cde96f724ae' and meta['embeddedMediaChecked']==45 and not meta['savedMedia']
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
def adapt(s,edits,prefix):
 for a,b in edits:
  assert s.count(a)==1,a[:100]
  s=s.replace(a,b,1)
 return prefix+'\n'+s
candidate=adapt(screen,[["if(s.workshop)s.rooms.forEach((r,i)=>r.worldRoom=i);","if(s.workshop)s.rooms.forEach((r,i)=>r.worldRoom=i);\n const expiredHurtProof=KitchenHurtExpiryProof.create();expiredHurtProof.restore(s,env.loadExpired?.(saved));\n function captureExpiredHurt(){if(s.status==='live'&&['workshop','district','live'].includes(page))expiredHurtProof.capture(s,c=>{const r=terminalShotResults.find(v=>v.actor===c&&v.detail.t===s.t);return r&&r.detail.hpAfterRevive===c.hp?shotContact.hurtAge(c,s.t,defenseClock.now()):null;},c=>manualControl11.active(s,c,defenseClock.now()));}\n function savePresentationState(){const proof=expiredHurtProof.exportProof(s);return env.save(s,proof);}"],["const pose=manualHurt?.active?3:combatPose(c,c.walk?0:2,attack,ordinaryMarker,!!manualHurt?.sameBeat,directHurtAge);","const staleHurt=directHurtAge===null&&!manualHurt?.sameBeat&&!manualHurt?.active&&c.hitAt===s.t&&expiredHurtProof.has(s,c);\n  const pose=manualHurt?.active?3:combatPose(c,c.walk?0:2,attack,ordinaryMarker,!!manualHurt?.sameBeat||staleHurt,directHurtAge);"],["hitAge:manualHurt?.active?manualHurt.age:c.hitAt===s.t&&!manualHurt?.sameBeat?Math.max(0,directHurtAge??(clock-280)):undefined,","hitAge:manualHurt?.active?manualHurt.age:c.hitAt===s.t&&!manualHurt?.sameBeat&&!staleHurt?Math.max(0,directHurtAge??(clock-280)):undefined,"],["'保存并返回标题',()=>{scenePaused=false;go('title');},false);","'保存并返回标题',()=>{captureExpiredHurt();scenePaused=false;go('title');},false);"],["env.save(s);}}\n function panInfo44","savePresentationState();}}\n function panInfo44"],["hide(){gesture=null;stopAudio();terminalTail.clear();clearDefenseEffects();","hide(){gesture=null;captureExpiredHurt();stopAudio();terminalTail.clear();clearDefenseEffects();"],["if(page==='live')go('room');last=null;env.save(s);}};","if(page==='live')go('room');last=null;savePresentationState();}};"]],"// Presentation-only witnesses of an already finished uniquely attributed hurt.\n// No gameplay state field is modified; unknown/unexpired events never qualify.\nconst KitchenHurtExpiryProof=(()=>{\n 'use strict';\n const keys=['kind','room','hp','hitAt','walk','inside','entryStep','revived','delay'];\n function eligible(s,c){return s?.status==='live'&&c&&c.hp>0&&!c.walk&&!c.delay&&c.hitAt===s.t;}\n function match(s,c,p){return eligible(s,c)&&p?.t===s.t&&keys.every(k=>p[k]===c[k]);}\n function create(){\n  let owner=null,tick=-1,marks=new Map();\n  function bind(s){if(s!==owner||s.t!==tick){owner=s;tick=s.t;marks.clear();}}\n  function restore(s,proof){bind(s);if(!Array.isArray(s.cats)||!Array.isArray(proof)||proof.length>64)return;for(const p of proof){const c=Number.isInteger(p?.index)?s.cats[p.index]:null;if(match(s,c,p))marks.set(c,p);}}\n  function capture(s,age,manual){\n   bind(s);\n   for(const c of s.cats){\n    if(!eligible(s,c)||manual(c)?.sameBeat)continue;\n    const a=age(c);if(!Number.isFinite(a)||a<440)continue;\n    const p={t:s.t};for(const k of keys)p[k]=c[k];marks.set(c,p);\n   }\n  }\n  function has(s,c){bind(s);return match(s,c,marks.get(c));}\n  function exportProof(s){bind(s);const out=[];for(const [c,p] of marks){const index=s.cats.indexOf(c);if(index>=0&&match(s,c,p))out.push({...p,index});}return out;}\n  return {restore,capture,has,exportProof};\n }\n return Object.freeze({create});\n})();\n") if A.candidate else screen
host=adapt(src['host'],[["const game=kitchenScreen(board,{","const expiredHurtStorage=KitchenHurtExpiryStorage.create(saveGuardV1,()=>localStorage.getItem(key+'-expired-hurt-v1'),v=>localStorage.setItem(key+'-expired-hurt-v1',v),()=>localStorage.removeItem(key+'-expired-hurt-v1'));\nconst game=kitchenScreen(board,{"],["save:saveGuardV1.save,load:saveGuardV1.load,","save:expiredHurtStorage.save,load:saveGuardV1.load,loadExpired:expiredHurtStorage.loadExpired,"]],"// A separate, optional local presentation checkpoint tied to the exact existing\n// gameplay snapshot. No change to the gameplay save key/schema or its guard.\n// The exact string prevents stale proof from attaching to an imported snapshot.\nconst KitchenHurtExpiryStorage=(()=>{\n 'use strict';\n function create(guard,read,write,remove){\n  let cached=null;\n  function erase(){if(cached!==null){try{remove();cached=null;}catch{}}}\n  function loadExpired(saved){\n   try{\n    const raw=read();if(typeof raw!=='string'||!raw)return [];\n    cached=raw;const m=JSON.parse(raw);\n    if(saved!=null&&m.v===1&&m.snapshot===JSON.stringify(saved)&&Array.isArray(m.proof)&&m.proof.length<=64)return m.proof;\n    erase();\n   }catch{erase();}\n   return [];\n  }\n  function save(s,proof){\n   let encoded=null;\n   if(Array.isArray(proof)&&proof.length>0&&proof.length<=64){\n    try{const snapshot=JSON.stringify(s);if(snapshot.length<=65536)encoded=JSON.stringify({v:1,snapshot,proof});}catch{}\n   }\n   if(cached!==encoded)erase();\n   const ok=guard.save(s);\n   if(ok&&encoded!==null&&cached!==encoded){try{write(encoded);cached=encoded;}catch{}}\n   return ok;\n  }\n  return {save,loadExpired};\n }\n return Object.freeze({create});\n})();\n") if A.candidate else src['host']
native=adapt(src['native'],[["const app=screen(c,{","const expiredHurtStorage=KitchenHurtExpiryStorage.create(saveGuardV1,()=>wx.getStorageSync('room-v1-expired-hurt-v1'),v=>wx.setStorageSync('room-v1-expired-hurt-v1',v),()=>wx.removeStorageSync('room-v1-expired-hurt-v1'));\nconst app=screen(c,{"],["save:saveGuardV1.save,load:saveGuardV1.load,","save:expiredHurtStorage.save,load:saveGuardV1.load,loadExpired:expiredHurtStorage.loadExpired,"]],"// A separate, optional local presentation checkpoint tied to the exact existing\n// gameplay snapshot. No change to the gameplay save key/schema or its guard.\n// The exact string prevents stale proof from attaching to an imported snapshot.\nconst KitchenHurtExpiryStorage=(()=>{\n 'use strict';\n function create(guard,read,write,remove){\n  let cached=null;\n  function erase(){if(cached!==null){try{remove();cached=null;}catch{}}}\n  function loadExpired(saved){\n   try{\n    const raw=read();if(typeof raw!=='string'||!raw)return [];\n    cached=raw;const m=JSON.parse(raw);\n    if(saved!=null&&m.v===1&&m.snapshot===JSON.stringify(saved)&&Array.isArray(m.proof)&&m.proof.length<=64)return m.proof;\n    erase();\n   }catch{erase();}\n   return [];\n  }\n  function save(s,proof){\n   let encoded=null;\n   if(Array.isArray(proof)&&proof.length>0&&proof.length<=64){\n    try{const snapshot=JSON.stringify(s);if(snapshot.length<=65536)encoded=JSON.stringify({v:1,snapshot,proof});}catch{}\n   }\n   if(cached!==encoded)erase();\n   const ok=guard.save(s);\n   if(ok&&encoded!==null&&cached!==encoded){try{write(encoded);cached=encoded;}catch{}}\n   return ok;\n  }\n  return {save,loadExpired};\n }\n return Object.freeze({create});\n})();\n") if A.candidate else src['native']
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
entry=html.replace(screen,inst,1).replace(src['host'],host,1)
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
   z=q();u=z['ui'];state=u.pop('state');u['ruleSH']=sha(state);raw=p.evaluate("localStorage.getItem('kitchen-room-v1')");u['saveSH']=sha(raw);u['saveT']=json.loads(raw)['t'];u['proofMeta']=p.evaluate("(()=>{try{const m=JSON.parse(localStorage.getItem('kitchen-room-v1-expired-hurt-v1'));return m?{count:m.proof.length,exact:m.snapshot===localStorage.getItem('kitchen-room-v1'),size:m.snapshot.length}:null}catch{return null}})()")
   z['bodies']=[b for b in z['bodies']if b['kind']=='橘猫'];z['texts']=[];r['samples'].append(dict(tag=tag,**z));return z
  def advance(dt,tag):
   p.clock.run_for(dt);return snap(tag)
  def wait_to(t,clock,tag,dt=32):
   for k in range(240):
    u=q()['ui']
    if u['t']>t or u['t']==t and u['clock']>=clock:break
    advance(dt,tag)
   assert q()['ui']['t']==t and q()['ui']['clock']>=clock,(tag,q()['ui']['t'],q()['ui']['clock'])
  def pause_exit(tag):
   label('暂停');a=snap(tag+' paused');assert a['ui']['scenePaused']
   b=advance(160,tag+' pause held');assert (b['ui']['clock'],b['ui']['active'],b['bodies'],b['flightDraws'],b['ui']['ruleSH'])==(a['ui']['clock'],a['ui']['active'],a['bodies'],a['flightDraws'],a['ui']['ruleSH'])
   label('保存并返回标题');a=snap(tag+' saved title');assert a['ui']['page']=='title'
   return a
  def reopen():
   label('继续守厨房');a=snap('actual continued');assert a['ui']['page']=='workshop';return a
  def reload_title(t):
   p.reload(wait_until='load')
   for attempt in range(30):
    p.clock.run_for(100)
    if p.evaluate("typeof assets!=='undefined'&&Object.keys(assets).length===36&&Object.values(assets).every(a=>a.naturalWidth)&&qaM.texts.some(a=>a.text==='继续守厨房')"):break
    p.wait_for_timeout(50)
   else:raise AssertionError('reload title/decoded assets not ready under virtual clock')
   assert q()['ui']['t']==t
  reopen();wait_to(33,944,'first natural hit')
  a=snap('expired first');assert a['bodies'] and a['bodies'][0]['drawPose']==0 and a['ui']['shotResults'][0]['damage']==5 and not any(v['t']==33 for v in a['flightDraws'])
  x=pause_exit('expired exit');assert x['ui']['t']==33 and x['ui']['saveT']==33
  a=reopen();assert a['ui']['t']==33 and not a['ui']['flights'] and not a['ui']['shotResults']
  wait_to(33,796,'same-session replay check')
  wait_to(34,944,'second real hit after resume')
  a=snap('expired second');assert a['bodies'] and a['bodies'][0]['drawPose']==0 and a['ui']['shotResults'][0]['damage']==5 and not any(v['t']==34 for v in a['flightDraws'])
  x=pause_exit('expired reload');assert x['ui']['t']==34 and x['ui']['saveT']==34
  reload_title(34);a=reopen();assert a['ui']['t']==34 and not a['ui']['flights'] and not a['ui']['shotResults']
  wait_to(34,796,'expired reload replay check')
  wait_to(35,144,'third live hit before arrival')
  a=snap('unexpired third');assert a['ui']['shotResults'][0]['damage']==5 and any(v['t']==35 and v['mode']=='flight' for v in a['flightDraws'])
  x=pause_exit('unexpired reload');assert x['ui']['t']==35
  reload_title(35);a=reopen();assert a['ui']['t']==35 and not a['ui']['flights'] and not a['ui']['shotResults']
  wait_to(35,796,'unexpired fallback check')
  wait_to(36,944,'new live contact after early reload')
  wait_to(38,48,'natural target defeated',dt=48)
  end=snap('after target defeated');assert end['ui']['t']==38 and not any(c['kind']=='橘猫' and c['room']==0 for c in end['ui']['cats']) and not end['bodies']
  r['pass']=not r['errors'] and all(a['trusted']['trusted'] and a['trusted']['kind']=='touch' for a in r['touches'])
 except Exception as e:r.update(error=str(e)[:1400],trace=traceback.format_exc()[-2200:],pass_=False);r['pass']=False
 finally:p.close()
 return r
assert A.log.resolve().parent==D/'map-audit'
with A.log.open('x',encoding='utf-8') as f,sync_playwright() as pw:
 f.write(json.dumps({'screenSHA':sha(candidate),'entrySHA':sha(html.replace(screen,candidate,1).replace(src['host'],host,1)),'hostSHA':sha(host),'nativeSHA':sha(native),'probeSHA':sha(inst+HOOK),'fixtureSHA':sha(json.dumps(fixture,sort_keys=True)),'candidate':A.candidate},ensure_ascii=False)+'\n');f.flush()
 br=pw.chromium.launch(executable_path=str(ROOT/'R49-browser-test/chrome-headless-shell-linux64/chrome-headless-shell'),args=['--no-sandbox','--disable-dev-shm-usage','--disable-cache','--disable-gpu-shader-disk-cache','--disk-cache-size=1'])
 try:
  for w in (320,390):
   if A.width not in (None,w):continue
   r=run(br,w);f.write(json.dumps(r,ensure_ascii=False,separators=(',',':'))+'\n');f.flush()
   a=[v for v in r['samples']if v['tag'] in ('same-session replay check','expired reload replay check','unexpired fallback check') and any(b['drawPose']==3 for b in v['bodies'])]
   print(w,r['pass'],len(r['samples']),[(tag,sum(v['tag']==tag for v in a))for tag in ('same-session replay check','expired reload replay check','unexpired fallback check')],r.get('error','')[:240],flush=True)
 finally:br.close()
