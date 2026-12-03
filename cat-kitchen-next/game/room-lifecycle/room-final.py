"""Stage4 final exact-source two native lifecycle paths, no media output.
320: chapter foyer/title/same-chapter/journal; 390: active journal/real loss,
immediate rematch reload/navigation short-slide. Entry stays in memory.
"""
from pathlib import Path
from datetime import datetime,timedelta,timezone
import argparse,hashlib,json,re,runpy,subprocess,traceback
from playwright.sync_api import sync_playwright
p=argparse.ArgumentParser()
p.add_argument('--checkout',type=Path,required=True)
p.add_argument('--stage4',type=Path,required=True)
for field in ('screen','rules','entry','host','native'):
 p.add_argument('--'+field+'-sha',required=True)
p.add_argument('--output',type=Path,required=True)
p.add_argument('--width',type=int,choices=(320,390))
opt=p.parse_args()
own=Path(__file__).resolve().parent;root=own.parents[2];base=root/'R50-restored-clean'
sha=lambda s:hashlib.sha256(s.encode()).hexdigest()
entry,manifest,src=runpy.run_path(str(opt.stage4/'assemble-game.py'))['build_sources'](base,opt.checkout,opt.stage4)
for field in ('screen','rules','entry','host','native'):
 expected=getattr(opt,field+'_sha')
 assert manifest[field+'SHA256']==expected and sha(entry if field=='entry' else src[field])==expected,(field,manifest[field+'SHA256'],expected)
assert manifest['embeddedMediaChecked']==45 and manifest['savedMedia'] is False
parts=re.findall(r'<script(?:\s[^>]*)?>(.*?)</script>',entry,re.S)
assert len(parts)==4 and sha(parts[1])==opt.rules_sha and sha(parts[2])==opt.screen_sha and sha(parts[3])==opt.host_sha
# Real fresh Rules and actual natural no-action simulation to one real tick
# before terminal. Only workshop view metadata mirrors the existing seat UI.
setup="""const v=JSON.parse(require('fs').readFileSync(0,'utf8')),vm=require('vm');const c=vm.createContext({});
process.stdout.write(vm.runInContext(v.trail+'\\n'+v.rules+'\\n'+
'JSON.stringify((()=>{const s=Rules.create(0,false,{wins:0,rounds:0,firstGuide:"done",outfit:0});Rules.trailCalibrate(s,"standard",305419896);Rules.seat(s,0);s.workshop=true;s.sceneUIVersion=42;s.rooms.forEach((r,i)=>{r.worldRoom=i;r.worldMap=s.map;r.layoutVersion=s.layoutVersion||1});let prev;for(let i=0;i<130&&s.status==="live";i++){prev=JSON.parse(JSON.stringify(s));Rules.second(s)}if(s.status==="live")throw Error("terminal fixture failed");return {pre:prev,result:{status:s.status,t:s.t,rounds:s.record.rounds},chapter:Rules.campaign[0].name}})())',c))"""
fixture=json.loads(subprocess.check_output(['node','-e',setup],input=json.dumps({'trail':parts[0],'rules':parts[1]}),text=True))
observe=r"""(()=>{let frame=0,labels=[];window.roomFrame=()=>({frame,labels});window.roomTouch=[];
 document.addEventListener('touchend',e=>roomTouch.push({trusted:e.isTrusted}),true);
 const c=CanvasRenderingContext2D.prototype,f=c.fillText,r=c.fillRect;
 const active=q=>q.canvas===document.querySelector('canvas');
 c.fillRect=function(x,y,w,h){if(active(this)&&x===0&&y===0&&w===this.canvas.width&&h===this.canvas.height){frame++;labels=[]}return r.apply(this,arguments)};
 c.fillText=function(t,x,y,w){if(active(this)){const a=this.getTransform(),m=this.measureText(String(t)),z=Math.min(1,w===undefined?1:w/(m.width||1)),b=this.canvas.getBoundingClientRect();
  const midX=x+(m.actualBoundingBoxRight-m.actualBoundingBoxLeft)*z/2,midY=y+(m.actualBoundingBoxDescent-m.actualBoundingBoxAscent)/2;
  labels.push({text:String(t),x:b.x+(a.a*midX+a.c*midY+a.e)*b.width/this.canvas.width,y:b.y+(a.b*midX+a.d*midY+a.f)*b.height/this.canvas.height,mx:b.width/this.canvas.width*Math.abs(a.a),drawY:b.y+(a.b*x+a.d*y+a.f)*b.height/this.canvas.height});}return f.apply(this,arguments)};
})()"""
def summary(s):
 if not s:return None
 return {'status':s.get('status'),'map':s.get('map'),'t':s.get('t'),'player':s.get('player'),'chapterRun':s.get('chapterRun'),'foyer':s.get('foyer'),'rounds':s.get('record',{}).get('rounds'),'wins':s.get('record',{}).get('wins'),'chapterWins':s.get('chapterWins'),'journal':s.get('kitchenJournal'),'pantry':s.get('pantry'),'trailCal':s.get('trail',{}).get('cal'),'rooms':[{k:r.get(k)for k in ('food','door','hp','slots')}for r in s.get('rooms',[])]}
class Audit:
 def __init__(self,b,W,seed=None):
  self.p=b.new_page(viewport={'width':W,'height':568 if W==320 else 844},device_scale_factor=2,has_touch=True);self.errors=[];self.actions=[]
  self.p.on('pageerror',lambda e:self.errors.append(str(e)))
  self.p.route('**/*',lambda r:r.fulfill(status=200,content_type='text/html;charset=utf-8',body=entry)if r.request.url=='http://lifecycle.invalid/play.html' else r.abort())
  self.p.add_init_script(observe)
  if seed is not None:self.p.add_init_script("if(localStorage.getItem('kitchen-room-v1')===null)localStorage.setItem('kitchen-room-v1',"+json.dumps(json.dumps(seed,ensure_ascii=False))+")")
  self.p.goto('http://lifecycle.invalid/play.html',wait_until='load');self.p.wait_for_function("Object.values(assets).every(a=>a.naturalWidth)",timeout=20000)
  self.clock();self.d=self.p.context.new_cdp_session(self.p);self.tick()
 def clock(self):
  origin=datetime(2026,1,1,tzinfo=timezone.utc);self.p.clock.install(time=origin);self.p.clock.pause_at(origin+timedelta(seconds=5))
 def tick(self,ms=50):
  self.p.clock.fast_forward(ms);self.frame=self.p.evaluate('roomFrame()')
 def labels(self):return [q['text']for q in self.frame['labels']]
 def find(self,label,prefix=False):
  q=next((q for q in reversed(self.frame['labels'])if q['text'].startswith(label)),None)if prefix else next((q for q in reversed(self.frame['labels'])if q['text']==label),None)
  assert q,(label,self.labels());return q
 def point(self,a):return {'x':a['x'],'y':a['y'],'id':1}
 def raw(self,q):
  self.d.send('Input.dispatchTouchEvent',{'type':'touchStart','touchPoints':[self.point(q)]});self.d.send('Input.dispatchTouchEvent',{'type':'touchEnd','touchPoints':[]});self.actions.append({'tap':q})
 def tap(self,label):self.raw(self.find(label));self.tick()
 def rawstate(self):return self.p.evaluate("JSON.parse(localStorage.getItem('kitchen-room-v1'))")
 def status(self):return summary(self.rawstate())
 def require(self,*labels):assert all(t in self.labels()for t in labels),(labels,self.labels())
 def chapter(self):
  self.tap('章节手记');self.require('地图印记',fixture['chapter'])
 def journal(self):
  self.chapter();self.tap('地图印记');self.require('02','返回标题')
 def enterChapter(self):
  self.chapter();self.tap(fixture['chapter']);self.require('选择厨房','菜单')
 def snap(self):return {'state':self.status(),'labels':self.labels(),'frame':self.frame['frame']}
 def trusted(self):
  z=self.p.evaluate('roomTouch');assert all(q['trusted']for q in z) and len(z)==len(self.actions),(z,self.actions);return len(z)
 def slide(self,a,b):
  self.actions.append({'slide':[a,b]});self.d.send('Input.dispatchTouchEvent',{'type':'touchStart','touchPoints':[self.point(a)]});self.d.send('Input.dispatchTouchEvent',{'type':'touchMove','touchPoints':[self.point(b)]});self.d.send('Input.dispatchTouchEvent',{'type':'touchEnd','touchPoints':[]})

def pending_route(b,W):
 a=Audit(b,W)
 try:
  a.enterChapter()
  for i in range(27):a.tick(95)
  a.tap('菜单');a.require('继续选房','返回标题')
  seed=a.rawstate();opened=a.snap()
  assert seed['status']=='seat' and seed['chapterRun']['id']==0 and seed['foyer']['time']>1.5 and any(r['progress']>0 or r['at']!=0 for r in seed['foyer']['mates']),opened
  a.tap('返回标题');title=a.snap();a.require('继续选房')
  assert a.rawstate()==seed,('return title altered confirmed selection',title)
  a.chapter();sameChapterMenu=a.snap();a.require('待入座 · 继续选房')
  previous=a.rawstate();a.raw(a.find(fixture['chapter']));immediate=a.rawstate();a.tick();sameChapter=a.snap()
  assert immediate==previous and immediate['foyer']==seed['foyer'] and immediate['chapterRun']==seed['chapterRun']
  a.require('选择厨房','菜单')
  a.tap('菜单');justBeforeExit=a.rawstate();a.tap('返回标题');assert a.rawstate()==justBeforeExit
  a.journal();beforeJournal=a.rawstate();journalView=a.snap()
  a.tap('02');afterJournal=a.snap();assert a.rawstate()==beforeJournal
  a.require('选房进行中 · 印记仅供浏览','返回标题')
  a.tap('返回标题');a.require('继续选房')
  assert a.rawstate()==beforeJournal
  assert not a.errors,a.errors
  return {'lobbyBeforeExit':opened,'title':title,'sameChapterBook':sameChapterMenu,
          'sameChapterImmediate':summary(immediate),'sameChapter':sameChapter,
          'journalBefore':journalView,'journalAfter':afterJournal,'final':a.snap(),
          'trustedTouches':a.trusted(),'actions':a.actions,'pageErrors':a.errors}
 finally:a.p.close()

def terminal_route(b,W):
 a=Audit(b,W,fixture['pre'])
 try:
  a.require('继续守厨房');a.journal();liveBefore=a.rawstate();a.tap('02');liveAfter=a.rawstate()
  assert liveBefore==liveAfter;a.require('对局进行中 · 当前仅供浏览','返回标题')
  a.tap('返回标题');a.tap('继续守厨房')
  for i in range(30):
   if '重新选房'in a.labels():break
   a.tick(200)
  a.require('重新选房')
  assert a.status()['status']==fixture['result']['status'] and a.status()['t']==fixture['result']['t']
  a.tick(950);before=a.snap();frame=a.p.evaluate('roomFrame().frame')
  a.raw(a.find('重新选房'));assert a.p.evaluate('roomFrame().frame')==frame
  saved=a.rawstate();trustedBefore=a.trusted();nBefore=len(a.actions)
  assert saved['status']=='seat' and saved.get('foyer') and saved['record']['rounds']==fixture['result']['rounds']
  a.p.reload(wait_until='load');a.p.wait_for_function("Object.values(assets).every(x=>x.naturalWidth)",timeout=20000)
  a.clock();a.tick();afterReload=a.snap();a.require('继续选房')
  assert a.rawstate()==saved
  a.tap('继续选房');a.require('选择厨房');resumed=a.snap()
  assert resumed['state']['status']=='seat' and resumed['state']['map']==saved['map']
  label='全览'if '全览'in a.labels()else '聚焦';a.tap(label)
  opposite='聚焦'if label=='全览'else '全览';a.require(opposite)
  navBefore=a.snap();q=a.find(opposite);k=q['mx']
  top=q['drawY']-24*k;start={**q,'y':top-3.5*k};end={**q,'y':top+k}
  navFrame=a.p.evaluate('roomFrame().frame');a.slide(start,end)
  assert a.p.evaluate('roomFrame().frame')==navFrame
  a.tick();navAfter=a.snap();a.require(opposite);assert label not in a.labels()
  a.tap(opposite);a.require(label)
  post=a.p.evaluate('roomTouch')
  assert all(e['trusted']for e in post) and len(post)==len(a.actions)-nBefore,(post,a.actions)
  assert not a.errors,a.errors
  return {'liveJournalReadOnly':liveBefore==liveAfter,'beforeResult':before,
          'immediateSave':summary(saved),'beforeRedrawFrame':frame,
          'afterReload':afterReload,'resumed':resumed,
          'navBefore':navBefore,'navAfter':navAfter,'sameDrawFrame':navFrame,
          'slideLogical':4.5,'navTouchPoints':[start,end],'normalNavClickWorks':True,
          'trustedBeforeReload':trustedBefore,'trustedAfterReload':len(post),
          'actions':a.actions,'pageErrors':a.errors}
 finally:a.p.close()

assert opt.output.resolve().parent==own and opt.output.suffix=='.jsonl'
with opt.output.open('x',encoding='utf-8')as f,sync_playwright()as pw:
 b=pw.chromium.launch(executable_path=str(root/'R49-browser-test/chrome-headless-shell-linux64/chrome-headless-shell'),args=['--no-sandbox','--disable-dev-shm-usage','--disable-gpu-shader-disk-cache','--disable-cache','--disk-cache-size=1','--media-cache-size=1'])
 try:
  passed=True
  for W in ([opt.width]if opt.width else [320,390]):
   name='chapter continuity and journal'if W==320 else 'true loss rematch reload plus rail'
   out={'width':W,'case':name,'manifest':manifest,'pass':False}
   try:
    out['result']=pending_route(b,W)if W==320 else terminal_route(b,W);out['pass']=True
   except Exception as e:out.update(error=str(e)[:1700],traceback=traceback.format_exc()[-2500:]);passed=False
   f.write(json.dumps(out,ensure_ascii=False)+'\n');f.flush();print(W,name,out['pass'],out.get('error',''),flush=True)
  assert passed,'One or more final integrated checks failed; inspect evidence'
 finally:b.close()
