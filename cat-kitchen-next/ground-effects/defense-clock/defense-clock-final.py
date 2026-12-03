"""Stage7 defense clock actual browser, lawful rule-history pre-beat fixture.
No gameplay state injection beyond restoring the isolated legal fixture; all
pause, continue, guardian and exit actions use actual trusted touchscreen.
Observation added only to in-memory screen source, never media or screenshots."""
import argparse,hashlib,json,re,runpy,subprocess,traceback
from pathlib import Path
from playwright.sync_api import sync_playwright
P=argparse.ArgumentParser();P.add_argument('--log',required=True,type=Path);P.add_argument('--width',type=int,choices=[320,390],default=390)
P.add_argument('--stage',required=True,type=Path);P.add_argument('--checkout',required=True,type=Path);P.add_argument('--game',required=True,type=Path);P.add_argument('--release',required=True,type=Path)
for k in ('entry','screen','rules','host','native'):P.add_argument('--'+k+'-sha',required=True)
A=P.parse_args()
here=Path(__file__).resolve().parent;root=here.parents[2];d=root/'kitchen-next-20261203';stage=A.stage.resolve()
html,meta,parts=runpy.run_path(str(stage/'assemble-ground-effects.py'))['build_sources'](root/'R50-restored-clean',A.checkout.resolve(),stage,game=A.game.resolve(),release=A.release.resolve())
sha=lambda v:hashlib.sha256(v if isinstance(v,bytes) else v.encode()).hexdigest()
for k in ('entry','screen','rules','host','native'):
 expected=getattr(A,k+'_sha');assert sha(html if k=='entry' else parts[k])==expected==meta[k+'SHA256'],(k,expected,meta[k+'SHA256'])
assert meta.get('embeddedMediaChecked')==45 and meta.get('savedMedia') is False
# Produce legal save at t33, exact Rule actions/expenses and native second() only.
FIXTURE=r"""
const vm=require('vm'),fs=require('fs'),ctx=vm.createContext({console});vm.runInContext(fs.readFileSync(0,'utf8')+';globalThis.R=Rules',ctx);const R=ctx.R;
const room=3,s=R.create(0,false,{wins:0,rounds:0,firstGuide:'done'});R.seat(s,room);s.workshop=true;s.sceneUIVersion=42;s.rooms.forEach((r,j)=>r.worldRoom=j);const r=s.rooms[room],history=[];
let queue=['spray','power','ice'];const order=r.floor.map((_,j)=>j).sort((a,b)=>Number(R.nearDoor(r,b))-Number(R.nearDoor(r,a)));
while(s.t<33&&s.status==='live'){if(queue.length){const type=queue[0],j=order[3-queue.length];if(R.build(s,room,j,type)){history.push({t:s.t,type,j,food:r.food});queue.shift();}}R.second(s);}
if(s.t!==33||s.status!=='live'||queue.length||!R.guardianReady(s,room,'mend'))throw Error('invalid pre-beat');
const pre=JSON.parse(JSON.stringify(s)),events=[];const cb=e=>events.push({room:e.room,ice:e.ice,kind:e.actor?.kind,miss:e.miss});cb.actorMeta=true;R.second(s,cb);
if(!events.some(e=>e.room===room&&e.ice&&!e.miss))throw Error('no fixture shot');
const post=JSON.parse(JSON.stringify(s)),ok=R.invokeGuardian(s,room,'mend');if(!ok)throw Error('guardian expected');
console.log(JSON.stringify({pre,post,guarded:s,events,history}));
"""
trail=re.findall(r'<script(?:\s[^>]*)?>(.*?)</script>',html,re.S)[0]
fix=json.loads(subprocess.run(['node','-e',FIXTURE],input=trail+'\n'+parts['rules'],text=True,capture_output=True,check=True).stdout)
# Probe adds no state mutations: actual function invocations and geometry used in main render.
s=parts['screen']
def insert(old,new):
 global s
 assert s.count(old)==1,(old,s.count(old));s=s.replace(old,new,1)
insert("phase=now;","phase=now;window.defQA.calls=[];")
insert("function projectile(x,y,dx,dy,ice,scale=1){","function projectile(x,y,dx,dy,ice,scale=1){window.defQA.calls.push(['projectile',x,y,dx,dy,ice,scale]);")
insert("function spriteFX(cell,x,y,size,age){","function spriteFX(cell,x,y,size,age){window.defQA.calls.push(['spriteFX',cell,x,y,size,age]);")
insert("const v=beat*size*.24;return {x:-k.dx*v,y:-k.dy*v,beat};","const v=beat*size*.24;window.defQA.calls.push(['kick',key,-k.dx*v,-k.dy*v,beat]);return {x:-k.dx*v,y:-k.dy*v,beat};")
insert("const size=39*scale,alpha=Math.min(1,t*7)*(1-Math.pow(t,3));","const size=39*scale,alpha=Math.min(1,t*7)*(1-Math.pow(t,3));window.defQA.calls.push(['guardian',roomId,t,p.x,p.y,alpha]);")
insert("if(!sceneDrawer&&!scenePaused){target(Math.max(0,gate.x-34),gate.y-35,68,65,()=>openSceneDrawer('door'));","window.defQA.gate={x:gate.x,y:gate.y};if(!sceneDrawer&&!scenePaused){target(Math.max(0,gate.x-34),gate.y-35,68,65,()=>openSceneDrawer('door'));")
insert("g.restore();env.frame(draw);\n }","window.defQA.finish({phase,clock,page,scenePaused,t:s.t,status:s.status,room,flights:flights.map(f=>({room:f.room,ice:f.ice,slot:f.slot,at:f.at,duration:f.duration})),effects:effects.map(e=>({cell:e.cell,roomId:e.roomId,at:e.at})),guardianFlash,defenseNow:typeof defenseClock!=='undefined'?defenseClock.now():null});g.restore();env.frame(draw);\n }")
html=html.replace(parts['screen'],s,1).encode();meta['qaEntrySHA256']=sha(html)
URL='http://defense-clock-final.invalid/play.html';chrome=root/'R49-browser-test/chrome-headless-shell-linux64/chrome-headless-shell'
HOOK=(d/'qa-natural/recovered-natural.py').read_text().split('HOOK=r"""',1)[1].split('"""',1)[0]
OBS=r"""window.defQA={calls:[],gate:null,frames:[],finish(v){this.current=JSON.parse(JSON.stringify({...v,calls:this.calls,gate:this.gate}));this.frames.push(this.current);if(this.frames.length>500)this.frames.shift()},take(){return this.frames.splice(0,this.frames.length)},last(){return this.current}};"""
def run(br,w,h):
 ctx=br.new_context(viewport={'width':w,'height':h},device_scale_factor=2,has_touch=True)
 ctx.add_init_script(HOOK+';'+OBS+';if(localStorage.getItem("kitchen-room-v1")===null)localStorage.setItem("kitchen-room-v1",'+json.dumps(json.dumps(fix['pre'],ensure_ascii=False))+');')
 ctx.route('**/*',lambda r:r.fulfill(status=200,content_type='text/html;charset=utf-8',body=html) if r.request.url==URL else r.abort())
 p=ctx.new_page();errors=[];p.on('pageerror',lambda e:errors.append(str(e)));o={'viewport':[w,h],'steps':[],'touches':0,'controlledLegalHistory':True}
 try:
  def raw():return p.evaluate("localStorage.getItem('kitchen-room-v1')")
  def state():return json.loads(raw())
  def frame():return p.evaluate('({labels:naturalFrame.labels,targets:naturalFrame.targets})')
  def labels():return [x['t'] for x in frame()['labels']]
  def last():return p.evaluate('defQA.last()')
  def runfor(ms):p.clock.run_for(ms)
  def take(tag):
   v=p.evaluate('defQA.take()');o['steps'].append({'tag':tag,'frames':v,'rawSHA':sha(raw()),'state':state(),'labels':labels()});return v
  def center(q,ms=20):
   p.touchscreen.tap(q['x']+q['w']/2,q['y']+q['h']/2);o['touches']+=1
   if ms:runfor(ms)
  def click(label,ms=20,prefix=False):
   fr=frame();matches=[v for v in fr['labels'] if v['t'].startswith(label) if prefix] if prefix else [v for v in fr['labels'] if v['t']==label]
   assert matches,(label,labels())
   q=matches[-1];x=q['x']+q['w']/2;y=q['y']-q['h']*.35;ts=[t for t in fr['targets'] if t['x']<=x<t['x']+t['w'] and t['y']<=y<t['y']+t['h']];assert ts,(label,q)
   center(min(ts,key=lambda t:t['w']*t['h']),ms)
  p.goto(URL,wait_until='domcontentloaded');p.wait_for_function('Object.values(assets).every(v=>v.naturalWidth)',timeout=25000)
  p.clock.install();p.clock.pause_at(p.evaluate('Date.now()/1000')+.2);runfor(80)
  click('继续守厨房')
  for _ in range(95):
   if state()['t']==34:break
   runfor(16)
  assert state()['t']==34 and state()['status']=='live'
  assert state()==fix['post'],('rule divergence',state()['t'])
  # Wait until both real shots are in flight and recoil nonzero (75/130ms offsets).
  for _ in range(25):
   q=last();local=[v for v in q['calls'] if v[0]=='projectile'];k=[v for v in q['calls'] if v[0]=='kick' and v[1].startswith('def3/') and abs(v[4])>.01]
   if any(v[5] for v in local) and any(not v[5] for v in local) and k:break
   runfor(16)
  assert q['clock']<300 and any(v[5] for v in local) and any(not v[5] for v in local) and k,(q['clock'],local,k)
  take('before flight pause')
  click('暂停');assert '厨房暂歇' in labels()
  pausedSHA=sha(raw());p0=last();assert p0['scenePaused']
  runfor(720);p1=last();assert sha(raw())==pausedSHA and p1['clock']==p0['clock']
  paused=take('flight paused 720ms')
  def paint(q):return [v for v in q['calls'] if v[0] in ('projectile','kick','spriteFX','guardian')]
  o['flightPausedPaintSame']=paint(p0)==paint(p1);o['flightPauseFrameCount']=len(paused);o['flightPauseStart']=paint(p0);o['flightPauseEnd']=paint(p1)
  o['flightLedgerSame']=all(f['flights']==p0['flights'] and f['effects']==p0['effects'] for f in paused if f['scenePaused'])
  o['flightFullPauseStable']=all(paint(f)==paint(p0) for f in paused if f['scenePaused'])
  click('继续守厨房');runfor(190);take('flight resumed')
  assert state()['t']==34
  # Match exact gate target by transformed logical center from actual workshop paint.
  q=last();g=q['gate'];sc=w/360;x=g['x']*sc;y=g['y']*sc
  fr=frame();ts=[t for t in fr['targets'] if not t['custom'] and t['x']<=x<t['x']+t['w'] and t['y']<=y<t['y']+t['h'] and 45<t['w']<80]
  assert ts,(g,fr['targets']);center(min(ts,key=lambda z:z['w']*z['h']))
  click('补门 · ',prefix=True);assert state()==fix['guarded'],('guardian rule divergence',state()['t'],state()['guardian'])
  # Allow actual guardian/def emit to become visible. If drawer persists close it.
  runfor(90);take('before guardian pause')
  click('暂停');assert '厨房暂歇' in labels()
  g0=last();guardedSHA=sha(raw());assert any(v[0]=='guardian' for v in g0['calls']),g0['calls']
  runfor(1120);g1=last();assert sha(raw())==guardedSHA and g0['clock']==g1['clock']
  gp=take('guardian paused 1120ms')
  o['guardianPausedPaintSame']=paint(g0)==paint(g1);o['guardianFullPauseStable']=all(paint(f)==paint(g0) for f in gp if f['scenePaused'])
  o['guardianLedgerSame']=all(f['flights']==g0['flights'] and f['effects']==g0['effects'] and f['guardianFlash']==g0['guardianFlash'] for f in gp if f['scenePaused'])
  o['guardianPauseFrameCount']=len(gp);o['guardianPauseStart']=paint(g0);o['guardianPauseEnd']=paint(g1)
  click('继续守厨房');runfor(100);lastG=last();take('guardian resumed')
  o['guardianResumeVisible']=any(v[0]=='guardian' for v in lastG['calls'])
  # Exit while flash active; title and reentry must not replay presentation, state stays real.
  click('暂停');exitSHA=sha(raw());click('保存并返回标题');assert sha(raw())==exitSHA;take('exit to title')
  click('继续守厨房');runfor(30);z=last();assert sha(raw())==exitSHA;take('resume same save fresh presentation')
  o['exitTransientClear']=not z['flights'] and not z['effects'] and not z['guardianFlash']
  o['exitNoTransientPaint']=not any(v[0] in ('projectile','guardian') for v in z['calls'])
  o['sameRuleHashes']=True
  touchesBeforeReload=p.evaluate('naturalTouches.filter(v=>v.trusted&&v.type==="touch").length')
  p.reload(wait_until='domcontentloaded');p.wait_for_function('Object.values(assets).every(v=>v.naturalWidth)',timeout=25000)
  p.clock.install();p.clock.pause_at(p.evaluate('Date.now()/1000')+.2);runfor(80)
  assert sha(raw())==exitSHA
  click('继续守厨房');runfor(30);v=last();assert sha(raw())==exitSHA;take('actual reload saved state, fresh presentation')
  o['reloadNoTransient']=not v['flights'] and not v['effects'] and not v['guardianFlash'] and not any(x[0] in ('projectile','guardian') for x in v['calls'])
  o['trustedTouches']=touchesBeforeReload+p.evaluate('naturalTouches.filter(v=>v.trusted&&v.type==="touch").length')
  assert o['trustedTouches']==o['touches'] and not errors
  o['allActionsCompleted']=True
  o['passed']=all(o[k] for k in ('flightPausedPaintSame','flightFullPauseStable','guardianPausedPaintSame','guardianFullPauseStable','guardianResumeVisible','exitTransientClear','exitNoTransientPaint','flightLedgerSame','guardianLedgerSame','reloadNoTransient'))
  assert o['passed']
 except Exception as e:o.update(passed=False,error=str(e)[:1200],traceback=traceback.format_exc()[-2200:])
 try:o['lastFrame']=last();o['lastState']=state();o['lastLabels']=labels()
 except:pass
 finally:o['pageErrors']=errors;ctx.close()
 return o
with A.log.open('x',encoding='utf8') as f:
 def emit(v):f.write(json.dumps(v,ensure_ascii=False)+'\n');f.flush();print(json.dumps({k:x for k,x in v.items() if k not in ('steps','fixture','lastFrame','lastState','traceback','flightPauseStart','flightPauseEnd','guardianPauseStart','guardianPauseEnd')},ensure_ascii=False)[:2000],flush=True)
 emit({'kind':'meta','assembly':meta,'fixture':fix,'method':'Legal fixture R.create/R.seat/R.build/R.second history; restore only in isolated browser; native actual touches and every frame paint invocation captured via read-only in-memory observer. Virtual clock, no performance claim.'})
 with sync_playwright() as pw:
  br=pw.chromium.launch(executable_path=str(chrome),args=['--no-sandbox','--disable-gpu-shader-disk-cache','--disable-cache','--disk-cache-size=1','--media-cache-size=1'])
  try:
   for w,h in [(320,568),(390,844)]:
    if A.width and w!=A.width:continue
    emit(run(br,w,h))
  finally:br.close()
