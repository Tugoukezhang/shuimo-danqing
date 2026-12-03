"""Native H5 C2 causal freeze, exact Stage7 source; numeric Canvas only.
No media output, image readback, gameplay injection after initial fixtures."""
from pathlib import Path
from datetime import datetime,timedelta,timezone
import argparse,hashlib,json,re,runpy,subprocess,traceback,math
from playwright.sync_api import sync_playwright
D=Path(__file__).resolve().parent;ROOT=D.parents[2];BASE=ROOT/'R50-restored-clean';N=D.parents[1]
CK=N/'restore-git-ui-8f2ad82';GAME=N/'restore-git-game-22c99c9';RELEASE=N/'restore-git-release-fbe67f5';STAGE=N/'restore-git-ground-d1f15f9'
EXPECTED={'screenSHA256':'4c11269643c2c7ba2cf5cefc762f72925160bed9f7f5a9c681f8c265cc5e2173','rulesSHA256':'7537a8f6e987cffa7710d91b419e00c2a67ee67d83ffef019a06b5672eff7de9','entrySHA256':'167d0184ae4f6a294ee1b3a1ed7c3de0b789c425e65bf2f07766f5006907d519','hostSHA256':'4fce83a029913d0f824338d9fc5f769b606e49121b5670a50560d56d1aea41b2','nativeSHA256':'ed54f25576af07ec35a46275db41c72c14101bba7efe4b987411aaa5c14e7fa9'}
sha=lambda s:hashlib.sha256(s.encode()).hexdigest()
hash_state=lambda s:sha(json.dumps(s,sort_keys=True,ensure_ascii=False,separators=(',',':')))
p=argparse.ArgumentParser();p.add_argument('--after',action='store_true');p.add_argument('--width',type=int,choices=(320,390));p.add_argument('--density',type=int,choices=(6,12));p.add_argument('--output',type=Path,required=True);opt=p.parse_args()
entry,meta,src=runpy.run_path(str(STAGE/'assemble-ground-effects.py'))['build_sources'](BASE,CK,STAGE,game=GAME,release=RELEASE)
assert all(meta[k]==v for k,v in EXPECTED.items())and meta['embeddedMediaChecked']==45 and not meta['savedMedia']
parts=re.findall(r'<script(?:\s[^>]*)?>(.*?)</script>',entry,re.S);assert len(parts)==4
s=src['screen']
if opt.after:
 new=runpy.run_path(str(D/'frost-state-adapter.py'))['adapt_screen'](s,(D/'frost-state.js').read_text());entry=entry.replace(s,new,1);s=new;meta=dict(meta,screenSHA256=sha(s),entrySHA256=sha(entry))
exact=s
js=(D/'frost-fixtures.js').read_text();code="const v=JSON.parse(require('fs').readFileSync(0,'utf8')),vm=require('vm');process.stdout.write(vm.runInNewContext(v.trail+'\\n'+v.rules+'\\n'+v.fixture+'\\nJSON.stringify(frostFixtures(Rules))',{}));"
fixtures=json.loads(subprocess.check_output(['node','-e',code],input=json.dumps(dict(trail=parts[0],rules=src['rules'],fixture=js)),text=True))
def rep(a,b):
 global s
 assert s.count(a)==1,('probe anchor',a[:80],s.count(a));s=s.replace(a,b,1)
# Actual screen probe records only numeric/identity state; no gameplay changes.
rep('phase=now;if(!defenseClock.bound(s))clearDefenseEffects();syncLayout();',
    'phase=now;qaFrost.frame={clock,now:defenseClock.now(),bodies:[],marks:[],labels:[],active:[]};s.cats.forEach(qaFrost.id);if(!defenseClock.bound(s))clearDefenseEffects();syncLayout();')
rep('terminalShotResults.push({actor,detail});};',
    "terminalShotResults.push({actor,detail});qaFrost.receipts.push({id:qaFrost.id(actor),kind:actor.kind,detail,now:defenseClock.now(),contacts:flights.filter(f=>f.actor===actor&&f.shotEvent===event&&f.receipt===detail&&f.ice&&!f.miss&&f.actualSource!==false).map(f=>f.at+f.duration)});};")
rep('const pose=combatPose(c,c.walk?0:2,attack,ordinaryMarker);',
    'const pose=combatPose(c,c.walk?0:2,attack,ordinaryMarker);qaFrost.frame.bodies.push({id:qaFrost.id(c),root:{x:pos.x,y:pos.y},size,pose});')
rep('g.restore();env.frame(draw);',
    "qaFrost.frame.clock=clock;qaFrost.frame.now=defenseClock.now();qaFrost.frame.page=page;qaFrost.frame.paused=scenePaused;qaFrost.frame.bounds=[sceneTop,sceneBottom];qaFrost.frame.actors=s.cats.map(c=>({id:qaFrost.id(c),kind:c.kind,stun:c.stun||0,immune:c.immune||0,hp:c.hp,walk:c.walk||0,delay:c.delay||0}));qaFrost.state=JSON.stringify(s);g.restore();env.frame(draw);")
if opt.after:
 rep('  for(const cue of KitchenFrostState8.layout(frostEntries,sceneTop,sceneBottom))KitchenFrostState8.paint(g,cue);',
     """  qaFrost.frame.active=frostEntries.map(q=>({id:qaFrost.id(q.actor),x:q.x,y:q.y,size:q.size,source:q.source}));
  for(const cue of KitchenFrostState8.layout(frostEntries,sceneTop,sceneBottom)){qaFrost.current={id:qaFrost.id(cue.actor),source:cue.source,rect:cue.rect,root:cue.root,segments:cue.segments,stroke:cue.stroke,alpha:cue.alpha,bodiesAlreadyDrawn:qaFrost.frame.bodies.length};KitchenFrostState8.paint(g,cue);qaFrost.current=null;}""")
entry=entry.replace(exact,s,1);PROBE_SHA=sha(s)
HOOK=r"""(()=>{
 const proto=CanvasRenderingContext2D.prototype,T=proto.fillText,B=proto.beginPath,M=proto.moveTo,L=proto.lineTo,S=proto.stroke;
 let next=0,ids=new WeakMap(),path=[];
 window.qaFrost={frame:{labels:[]},receipts:[],touches:[],current:null,state:null,id(c){if(!ids.has(c))ids.set(c,next++);return ids.get(c)}};
 document.addEventListener('touchend',e=>qaFrost.touches.push({trusted:e.isTrusted}),true);
 const main=c=>c.canvas===document.querySelector('canvas');
 proto.fillText=function(t,x,y,w){if(main(this)){const m=this.getTransform(),b=this.canvas.getBoundingClientRect(),q=this.measureText(String(t)),z=Math.min(1,w===undefined?1:w/(q.width||1)),kx=b.width/this.canvas.width,ky=b.height/this.canvas.height,
 cx=x+(q.actualBoundingBoxRight-q.actualBoundingBoxLeft)*z/2,cy=y+(q.actualBoundingBoxDescent-q.actualBoundingBoxAscent)/2;
 qaFrost.frame.labels.push({text:String(t),x:b.x+(m.a*cx+m.c*cy+m.e)*kx,y:b.y+(m.b*cx+m.d*cy+m.f)*ky});}return T.apply(this,arguments)};
 proto.beginPath=function(){if(main(this)&&qaFrost.current)path=[];return B.apply(this,arguments)};
 proto.moveTo=function(x,y){if(main(this)&&qaFrost.current)path.push(['M',x,y]);return M.apply(this,arguments)};
 proto.lineTo=function(x,y){if(main(this)&&qaFrost.current)path.push(['L',x,y]);return L.apply(this,arguments)};
 proto.stroke=function(){if(main(this)&&qaFrost.current){const m=this.getTransform();qaFrost.frame.marks.push({...qaFrost.current,actualPath:path.slice(),actualStroke:this.lineWidth,actualAlpha:this.globalAlpha,actualColor:String(this.strokeStyle),transform:[m.a,m.b,m.c,m.d,m.e,m.f]});}return S.apply(this,arguments)};
})()"""
class Audit:
 def __init__(self,b,W,seed):
  self.p=b.new_page(viewport={'width':W,'height':568 if W==320 else 844},device_scale_factor=2,has_touch=True);self.errors=[];self.taps=[]
  self.p.on('pageerror',lambda e:self.errors.append(str(e)))
  self.p.route('**/*',lambda r:r.fulfill(status=200,content_type='text/html;charset=utf-8',body=entry)if r.request.url=='http://frost.invalid/play.html' else r.abort())
  self.p.add_init_script(HOOK);self.p.add_init_script("localStorage.setItem('kitchen-room-v1',"+json.dumps(json.dumps(seed,ensure_ascii=False))+")")
  self.p.goto('http://frost.invalid/play.html',wait_until='load');self.p.wait_for_function("Object.keys(assets).length===36&&Object.values(assets).every(a=>a.naturalWidth)",timeout=20000)
  origin=datetime(2026,1,1,tzinfo=timezone.utc);self.p.clock.install(time=origin);self.p.clock.pause_at(origin+timedelta(seconds=3));self.tick()
 def tick(self,ms=50):
  self.p.clock.fast_forward(ms);self.frame=self.p.evaluate('qaFrost.frame');self.state=json.loads(self.p.evaluate('qaFrost.state'))
 def tap(self,label,prefix=False):
  v=next((q for q in reversed(self.frame['labels'])if (q['text'].startswith(label)if prefix else q['text']==label)),None)
  assert v,(label,[q['text']for q in self.frame['labels']]);self.p.touchscreen.tap(v['x'],v['y']);self.taps.append(v['text']);self.tick(40)
 def has(self,label):return any(q['text']==label for q in self.frame['labels'])
 def until(self,t):
  for _ in range(30):
   if self.state['t']==t:return
   self.tick(80)
  assert False,('failed t',t,self.state['t'],self.frame['page'])
 def record(self,tag):
  f=self.frame;ms=f['marks'];actors={q['id']:q for q in f['actors']};bodies={q['id']:q for q in f['bodies']}
  for m in ms:
   a=actors[m['id']];q=bodies[m['id']];assert a['stun']>0 and a['hp']>0 and not(a['walk']or a['delay']or a['immune'])
   assert math.hypot(m['root']['x']-q['root']['x'],m['root']['y']-q['root']['y'])<1e-6
   assert m['bodiesAlreadyDrawn']==0 and m['actualColor']=='#d0edf2'
   assert abs(m['actualAlpha']-.86)<1e-6 and abs(m['actualStroke']-m['stroke'])<1e-6
   expect=[['M'if i==0 else'L',*pt]for seg in m['segments']for i,pt in enumerate(seg)]
   assert m['actualPath']==expect and len(expect)==6
   x,y,w,h=m['rect'];assert 3<=x and x+w<=357 and f['bounds'][0]+1<=y and y+h<=f['bounds'][1]-1 and w<=21.35+1e-6 and h<=4.55+1e-6
   for n in ms:
    if n is m:continue
    X,Y,W,H=n['rect'];assert x+w<=X or X+W<=x or y+h<=Y or Y+H<=y
  assert len({m['id']for m in ms})==len(ms)
  return {'tag':tag,'t':self.state['t'],'clock':f['clock'],'defenseNow':f['now'],'stateSHA':hash_state(self.state),'paused':f['paused'],'page':f['page'],'actorStates':f['actors'],'bodies':f['bodies'],'knownMatured':f['active'],'marks':ms}
 def close(self):
  self.p.close()
 def trust(self):
  e=self.p.evaluate('qaFrost.touches');assert all(v['trusted']for v in e)and len(e)==len(self.taps) and not self.errors
  return len(e)
def ids(sample):return {q['id']for q in sample['marks']}
def run(b,W,F):
 a=Audit(b,W,F['initial']);samples=[]
 try:
  a.tap('继续守厨房');assert a.frame['page']=='workshop';samples.append(a.record('loaded preexisting generic net stun'));assert not samples[-1]['marks']
  a.until(32);commit=a.record('actual freeze commit before presentation');samples.append(commit)
  assert hash_state(a.state)==hash_state(F['after'])
  receipts=a.p.evaluate('qaFrost.receipts')
  assert [{k:v for k,v in q.items()if k in ('id','kind','detail')}for q in receipts]==F['shots']
  real=next(q for q in receipts if q['detail']['freezeApplied']);assert real['contacts']
  start=min(real['contacts']);assert commit['defenseNow']<start and not commit['marks']
  for _ in range(24):
   if a.frame['now']>=start:break
   a.tick(25)
  assert a.state['t']==32 and a.frame['now']>=start
  active=a.record('after bound ice flight contact');samples.append(active)
  if opt.after:assert ids(active)=={real['id']},active
  else:assert not active['marks']
  a.tap('暂停');paused=a.record('pause actual state cue');samples.append(paused);assert paused['paused']
  a.tick(1400);held=a.record('pause after 1.4 simulated wall seconds');samples.append(held)
  assert paused['t']==held['t']==32 and paused['defenseNow']==held['defenseNow'] and paused['marks']==held['marks']
  a.tap('继续守厨房');samples.append(a.record('resume actual cue'));assert a.state['t']==32
  a.tap('65/65');a.tap('霜息',True);guard=a.record('actual newly accepted guardian chill');samples.append(guard)
  assert hash_state(a.state)==hash_state(F['guardian']),(a.state['t'],a.state['guardian'],F['guardian']['guardian'])
  want=set(F['eligible'])|{real['id']}
  if opt.after:
   assert {q['id']for q in guard['knownMatured']}==want
   assert ids(guard)<=want and ids(guard)&set(F['eligible'])
   assert F['netId']not in ids(guard) and 1 not in ids(guard)
  else:assert not guard['marks']
  if a.has('关闭'):a.tap('关闭')
  # Same-session return discards cosmetic flight but preserves proven state.
  a.tap('暂停');a.tap('保存并返回标题');assert a.state['t']==32;a.tap('继续守厨房')
  resumed=a.record('saved title and same-session resume');samples.append(resumed)
  assert hash_state(a.state)==hash_state(F['guardian'])
  if opt.after:assert {q['id']for q in resumed['knownMatured']}==want and ids(resumed)==ids(guard)
  loaded_seed=json.loads(json.dumps(a.state))
  for t,expected in zip((33,34,35),F['expiry']):
   a.until(t);v=a.record('expiry beat '+str(t));samples.append(v)
   assert hash_state(a.state)==hash_state(expected)
   if opt.after:
    expectedIds=set(F['eligible'])if t<35 else set()
    assert {q['id']for q in v['knownMatured']}==expectedIds
    assert ids(v)<=expectedIds and real['id']not in ids(v)
  reloaded=None
  if opt.after:
   # Genuine earlier native saved state re-opened in a fresh app/controller.
   # No persistent attribution can be invented from the old save's stun.
   b2=Audit(b,W,loaded_seed)
   try:
    b2.tap('继续守厨房');reloaded=b2.record('new controller loads actual earlier frozen save')
    assert hash_state(b2.state)==hash_state(F['guardian']) and not reloaded['knownMatured'] and not reloaded['marks']
    b2.trust()
   finally:b2.close()
  return {'width':W,'density':F['n'],'receipts':receipts,'eligible':F['eligible'],'netId':F['netId'],'samples':samples,'reloaded':reloaded,'nativeTouches':a.trust(),'taps':a.taps,'pageErrors':a.errors}
 finally:a.close()
assert opt.output.resolve().parent==D and opt.output.suffix=='.jsonl'
with opt.output.open('x',encoding='utf-8')as f,sync_playwright()as pw:
 b=pw.chromium.launch(executable_path=str(ROOT/'R49-browser-test/chrome-headless-shell-linux64/chrome-headless-shell'),args=['--no-sandbox','--disable-dev-shm-usage','--disable-gpu-shader-disk-cache','--disable-cache','--disk-cache-size=1','--media-cache-size=1'])
 try:
  ok=True
  for W in ([opt.width]if opt.width else [320,390]):
   for F in fixtures:
    if opt.density and opt.density!=F['n']:continue
    out={'manifest':meta,'probeSHA':PROBE_SHA,'after':opt.after,'width':W,'density':F['n'],'pass':False}
    try:out.update(run(b,W,F));out['pass']=True
    except Exception as e:out.update(error=str(e)[:1500],traceback=traceback.format_exc()[-2000:]);ok=False
    f.write(json.dumps(out,ensure_ascii=False)+'\n');f.flush();print(W,F['n'],out['pass'],[(v['tag'],v['t'],len(v['knownMatured']),len(v['marks']))for v in out.get('samples',[])],out.get('error',''),flush=True)
  assert ok,'One or more actual C2 tests failed'
 finally:b.close()
