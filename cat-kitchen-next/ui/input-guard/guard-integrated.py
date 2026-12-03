"""Final narrow two-width guard/commerce integration.
In-memory exact assembler, native touchscreen, numeric Canvas text geometry.
This test never writes images, composed HTML, original source or media."""
from pathlib import Path
from datetime import datetime,timedelta,timezone
import argparse,hashlib,json,re,runpy,subprocess,traceback
from playwright.sync_api import sync_playwright
p=argparse.ArgumentParser()
p.add_argument('--checkout',type=Path,required=True)
p.add_argument('--ui',type=Path,required=True)
p.add_argument('--screen-sha',required=True)
p.add_argument('--entry-sha',required=True)
p.add_argument('--width',type=int,choices=(320,390))
p.add_argument('--output',type=Path,required=True)
opt=p.parse_args()
own=Path(__file__).resolve().parent
root=own.parents[2];base=root/'R50-restored-clean'
sha=lambda s:hashlib.sha256(s.encode()).hexdigest()
entry,manifest,src=runpy.run_path(str(opt.ui/'assemble-ui.py'))['build_sources'](base,opt.checkout,opt.ui)
assert manifest['screenSHA256']==opt.screen_sha and sha(src['screen'])==opt.screen_sha,manifest
assert manifest['entrySHA256']==opt.entry_sha and sha(entry)==opt.entry_sha,manifest
assert manifest['embeddedMediaChecked']==45 and manifest['savedMedia'] is False
parts=re.findall(r'<script(?:\s[^>]*)?>(.*?)</script>',entry,re.S)
assert len(parts)==4 and sha(parts[1])==manifest['rulesSHA256'] and sha(parts[2])==opt.screen_sha
setup="""const v=JSON.parse(require('fs').readFileSync(0,'utf8')),vm=require('vm');const c=vm.createContext({});
process.stdout.write(vm.runInContext(v.trail+'\\n'+v.rules+'\\n'+
'JSON.stringify((()=>{const s=Rules.create(0,false,{wins:0,rounds:0,firstGuide:"done",outfit:0});Rules.trailCalibrate(s,"standard",305419896);Rules.trailLobbyInit(s);Rules.trailLobbyAim(s,3);for(let i=0;i<300&&s.status==="seat";i++)Rules.trailLobbyStep(s,.08);if(s.status!=="live")throw Error("seat failed");s.workshop=true;s.sceneUIVersion=42;s.rooms.forEach((r,i)=>{r.worldRoom=i;r.worldMap=s.map;r.layoutVersion=s.layoutVersion||1});const r=s.rooms[s.player],empty=r.slots.findIndex(x=>!x),price=Rules.constructionCost(r,empty,"spray",1),clone=JSON.parse(JSON.stringify(s));if(!Rules.build(clone,clone.player,empty,"spray"))throw Error("expected legal purchase");return {s,empty,price,refund:Rules.saleValue(clone,clone.player,empty)}})())',c))"""
fixture=json.loads(subprocess.check_output(['node','-e',setup],input=json.dumps({'trail':parts[0],'rules':src['rules']}),text=True))
assert fixture['price']==27 and fixture['refund']==13 and fixture['empty']==0
observe=r"""(()=>{let frame=0,labels=[];window.guardFrame=()=>({frame,labels});window.guardTouch=[];
 document.addEventListener('touchstart',e=>guardTouch.push({kind:'start',trusted:e.isTrusted}),true);
 document.addEventListener('touchend',e=>guardTouch.push({kind:'end',trusted:e.isTrusted}),true);
 const c=CanvasRenderingContext2D.prototype,f=c.fillText,r=c.fillRect;
 const active=q=>q.canvas===document.querySelector('canvas');
 c.fillRect=function(x,y,w,h){if(active(this)&&x===0&&y===0&&w===this.canvas.width&&h===this.canvas.height){frame++;labels=[]}return r.apply(this,arguments)};
 c.fillText=function(t,x,y,w){if(active(this)){const a=this.getTransform(),m=this.measureText(String(t)),z=Math.min(1,w===undefined?1:w/(m.width||1)),b=this.canvas.getBoundingClientRect();
  const midX=x+(m.actualBoundingBoxRight-m.actualBoundingBoxLeft)*z/2, midY=y+(m.actualBoundingBoxDescent-m.actualBoundingBoxAscent)/2;
  labels.push({text:String(t),x:b.x+(a.a*midX+a.c*midY+a.e)*b.width/this.canvas.width,y:b.y+(a.b*midX+a.d*midY+a.f)*b.height/this.canvas.height,mx:b.width/this.canvas.width*Math.abs(a.a),drawY:b.y+(a.b*x+a.d*y+a.f)*b.height/this.canvas.height});}
 return f.apply(this,arguments)};
})()"""
class Audit:
 def __init__(self,b,W):
  self.p=b.new_page(viewport={'width':W,'height':568 if W==320 else 844},device_scale_factor=2,has_touch=True);self.errors=[]
  self.path=[];self.actions=[];self.p.on('pageerror',lambda e:self.errors.append(str(e)))
  self.p.route('**/*',lambda r:r.fulfill(status=200,content_type='text/html;charset=utf-8',body=entry)if r.request.url=='http://guard-final.invalid/play.html' else r.abort())
  self.p.add_init_script(observe)
  self.p.add_init_script("localStorage.setItem('kitchen-room-v1',"+json.dumps(json.dumps(fixture['s'],ensure_ascii=False))+")")
  self.p.goto('http://guard-final.invalid/play.html',wait_until='load');self.p.wait_for_function("Object.values(assets).every(a=>a.naturalWidth)",timeout=20000)
  origin=datetime(2026,1,1,tzinfo=timezone.utc);self.p.clock.install(time=origin);self.p.clock.pause_at(origin+timedelta(seconds=5));self.d=self.p.context.new_cdp_session(self.p);self.tick()
 def tick(self,ms=35):
  self.p.clock.fast_forward(ms);self.frame=self.p.evaluate('guardFrame()')
 def labels(self):return [q['text']for q in self.frame['labels']]
 def find(self,label,prefix=False):
  a=next((q for q in reversed(self.frame['labels'])if q['text'].startswith(label) if prefix),None)if prefix else next((q for q in reversed(self.frame['labels'])if q['text']==label),None)
  assert a,(label,self.labels());return a
 def point(self,a):return {'x':a['x'],'y':a['y'],'id':1}
 def start(self,a):self.d.send('Input.dispatchTouchEvent',{'type':'touchStart','touchPoints':[self.point(a)]})
 def move(self,a):self.d.send('Input.dispatchTouchEvent',{'type':'touchMove','touchPoints':[self.point(a)]})
 def end(self):self.d.send('Input.dispatchTouchEvent',{'type':'touchEnd','touchPoints':[]})
 def raw(self,a):self.actions.append({'action':'native tap','point':a});self.start(a);self.end()
 def tap(self,label,prefix=False):a=self.find(label,prefix);self.raw(a);self.tick();return a
 def require(self,*texts):assert all(t in self.labels()for t in texts),(texts,self.labels())
 def status(self):
  s=self.p.evaluate("JSON.parse(localStorage.getItem('kitchen-room-v1'))");r=s['rooms'][s['player']]
  return {'t':s['t'],'status':s['status'],'food':r['food'],'slots':r['slots'],'player':s['player']}
 def getframe(self):return self.p.evaluate('guardFrame().frame')
 def snapshot(self,tag,**kw):
  out={'tag':tag,'frame':self.getframe(),'status':self.status(),'labels':self.labels(),**kw};self.path.append(out);return out['status']
 def pair(self,tag,first,obsolete):
  before=self.status();f=self.getframe();self.raw(first);self.raw(obsolete);assert self.getframe()==f,('unexpected redraw',tag)
  unchanged=self.status();self.tick();self.snapshot(tag,sameDrawFrame=f,nativeInputs=[first,obsolete])
  assert unchanged==before and self.status()==before,(tag,before,unchanged,self.status())
 def run(self):
  self.tap('继续守厨房');initial=self.snapshot('real resumed legal rule fixture')
  assert initial['status']=='live' and initial['t']==0 and initial['food']==50 and all(q is None for q in initial['slots'])
  slot=self.find('＋')
  # First local plus is painted among empty floor slots; use a native tap, not Rules.build.
  slot=next(q for q in self.frame['labels']if q['text']=='＋')
  self.raw(slot);self.tick();self.require('喷水器')
  self.pair('show groups then obsolete card',self.find('分类 ·',True),self.find('喷水器'));self.require('攻击','生产','维修')
  assert '建造预览' not in self.labels()
  self.tap('攻击');self.require('喷水器')
  self.tap('喷水器');self.require('建造预览','返回列表','建造 '+str(fixture['price']))
  assert self.snapshot('legal uncharged spray preview')==initial
  self.pair('return to list then obsolete confirm',self.find('返回列表'),self.find('建造 '+str(fixture['price'])))
  self.require('喷水器');assert '建造预览' not in self.labels()
  # Card name's text baseline and tray category's baseline identify existing
  # side or bottom layout. Measured start=1.5 logical units above card, end=2
  # units inside it; neither coordinates nor source are changed by test.
  spray=self.find('喷水器');cat=self.find('分类 ·',True)
  side=(spray['drawY']-cat['drawY'])/spray['mx']>52;k=spray['mx'];edge=spray['drawY']-(15 if side else 26)*k
  outside={**spray,'y':edge-1.5*k};inside={**spray,'y':edge+2*k}
  f=self.getframe();self.actions.append({'action':'native 3.5 logical slide','points':[outside,inside]})
  self.start(outside);self.move(inside);self.end();assert self.getframe()==f
  self.tick();assert self.snapshot('short slide outside card then within',sameDrawFrame=f,nativeInputs=[outside,inside],logicalSlide=3.5,side=side)==initial
  self.require('喷水器');assert '建造预览' not in self.labels()
  self.tap('喷水器');self.require('建造预览','建造 '+str(fixture['price']))
  confirm=self.find('建造 '+str(fixture['price']));f=self.getframe();self.raw(confirm);once=self.status();self.raw(confirm)
  assert self.getframe()==f and self.status()==once
  self.tick();paid=self.snapshot('explicit legal confirm twice before redraw',sameDrawFrame=f,nativeInputs=[confirm,confirm])
  assert paid['food']==initial['food']-fixture['price'] and paid['slots'][fixture['empty']]=={'type':'spray','level':1,'paidFood':fixture['price'],'paidLevel':1},paid
  assert sum(x is not None for x in paid['slots'])==1 and paid['t']==0
  self.raw(slot);self.tick();self.tap('回收 +',True);self.require('确认回收','取消')
  self.pair('cancel sell then obsolete confirm',self.find('取消'),self.find('确认回收'));self.require('回收 +'+str(fixture['refund']))
  assert self.status()==paid
  self.tap('回收 +',True);confirm=self.find('确认回收');f=self.getframe();self.raw(confirm);once=self.status();self.raw(confirm)
  assert self.getframe()==f and self.status()==once
  self.tick();sold=self.snapshot('fresh explicit sale once, duplicate old confirm',sameDrawFrame=f,nativeInputs=[confirm,confirm])
  assert sold['food']==paid['food']+fixture['refund'] and all(q is None for q in sold['slots']) and sold['t']==0,sold
  trusted=self.p.evaluate('guardTouch')
  assert all(q['trusted']for q in trusted) and sum(q['kind']=='end'for q in trusted)==len(self.actions),(trusted,self.actions)
  assert not self.errors,self.errors
  return {'trustedTouches':len(self.actions),'touchEvents':trusted,'final':sold}
assert opt.output.resolve().parent==own and opt.output.suffix=='.jsonl'
with opt.output.open('x',encoding='utf-8')as f,sync_playwright()as pw:
 b=pw.chromium.launch(executable_path=str(root/'R49-browser-test/chrome-headless-shell-linux64/chrome-headless-shell'),args=['--no-sandbox','--disable-dev-shm-usage','--disable-gpu-shader-disk-cache','--disable-cache','--disk-cache-size=1','--media-cache-size=1'])
 try:
  passed=True
  for W in ([opt.width]if opt.width else [320,390]):
   a=None;out={'width':W,'manifest':manifest,'fixturePrice':fixture['price'],'fixtureRefund':fixture['refund'],'pass':False}
   try:
    a=Audit(b,W);out.update(a.run());out['pass']=True
   except Exception as e:
    out.update(error=str(e)[:1500],traceback=traceback.format_exc()[-2000:])
   finally:
    if a:
     out.update(path=a.path,actions=a.actions,pageErrors=a.errors,last=a.labels());a.p.close()
    f.write(json.dumps(out,ensure_ascii=False)+'\n');f.flush();print(W,out['pass'],out.get('error',''),flush=True);passed=passed and out['pass']
  assert passed,'One or more widths failed; inspect log'
 finally:b.close()
