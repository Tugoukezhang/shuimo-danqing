"""Real native touch screen actions against exact in-memory stage2 entry.
Only numeric canvas text geometry and state/action trace; no raster outputs."""
from pathlib import Path
import argparse,hashlib,json,re,runpy,subprocess
from playwright.sync_api import sync_playwright
p=argparse.ArgumentParser();p.add_argument('--after',action='store_true');p.add_argument('--width',type=int,choices=[320,390]);p.add_argument('--case',action='append',choices=['staleCategory','staleSell','slide','held','longDrag']);p.add_argument('--output',type=Path,required=True);opt=p.parse_args()
own=Path(__file__).resolve().parent;root=own.parents[2];base=root/'R50-restored-clean';checkout=own.parents[1]/'restore-git-combat-6a07'
sha=lambda s:hashlib.sha256(s.encode()).hexdigest()
entry,manifest=runpy.run_path(str(checkout/'combat/assemble-combat.py'))['build'](base,checkout,checkout/'combat')
assert manifest['screenSHA256']=='864898d9a67344ad5076b1e00cccc057f96ee8ab43857efb9d82c8ac572d68d7'
assert manifest['entrySHA256']=='e96770c19638a7d6ee7db4ce0133747be3a6ef41747c672c18b5e53a3c3441a0'
parts=re.findall(r'<script(?:\s[^>]*)?>(.*?)</script>',entry,re.S)
rules=next(s for s in parts if sha(s)==manifest['rulesSHA256']);screen=next(s for s in parts if sha(s)==manifest['screenSHA256'])
if opt.after:
 mod=(own/'input-guard.js').read_text();new=runpy.run_path(str(own/'input-guard-adapter.py'))['adapt_screen'](screen,mod)
 assert entry.count(screen)==1
 entry=entry.replace(screen,new,1);manifest.update(screenSHA256=sha(new),entrySHA256=sha(entry))
 subprocess.run(['node','--check'],input=new,text=True,capture_output=True,check=True)
setup="""const v=JSON.parse(require('fs').readFileSync(0,'utf8')),vm=require('vm');
const c=vm.createContext({});process.stdout.write(vm.runInContext(v.trail+'\\n'+v.rules+'\\n'+
'JSON.stringify((()=>{const s=Rules.create(0,false,{wins:0,rounds:0,firstGuide:"done",outfit:0});Rules.trailCalibrate(s,"standard",305419896);Rules.trailLobbyInit(s);Rules.trailLobbyAim(s,3);for(let i=0;i<300&&s.status==="seat";i++)Rules.trailLobbyStep(s,.08);if(s.status!=="live")throw Error("seat failed");s.workshop=true;s.sceneUIVersion=42;s.rooms.forEach((r,i)=>{r.worldRoom=i;r.worldMap=s.map;r.layoutVersion=s.layoutVersion||1});const r=s.rooms[s.player],empty=r.slots.findIndex(x=>!x);return {s,empty,price:Rules.constructionCost(r,empty,"spray",1),gardenPrice:Rules.constructionCost(r,empty,"garden",1),groups:Rules.categories,devices:Rules.devices}})())',c))"""
fixture=json.loads(subprocess.check_output(['node','-e',setup],input=json.dumps({'trail':parts[0],'rules':rules}),text=True))
observe=r"""(()=>{let frame=0,labels=[];window.guardFrame=()=>({frame,labels});const c=CanvasRenderingContext2D.prototype,f=c.fillText,r=c.fillRect;
 const active=q=>q.canvas===document.querySelector('canvas');
 c.fillRect=function(x,y,w,h){if(active(this)&&x===0&&y===0&&w===this.canvas.width&&h===this.canvas.height){frame++;labels=[]}return r.apply(this,arguments)};
 c.fillText=function(t,x,y,w){if(active(this)){const a=this.getTransform(),m=this.measureText(String(t)),z=Math.min(1,w===undefined?1:w/(m.width||1)),b=this.canvas.getBoundingClientRect();
  const midX=x+(m.actualBoundingBoxRight-m.actualBoundingBoxLeft)*z/2, midY=y+(m.actualBoundingBoxDescent-m.actualBoundingBoxAscent)/2;
  labels.push({text:String(t),x:b.x+(a.a*midX+a.c*midY+a.e)*b.width/this.canvas.width,y:b.y+(a.b*midX+a.d*midY+a.f)*b.height/this.canvas.height,mx:b.width/this.canvas.width*Math.abs(a.a),drawY:b.y+(a.b*x+a.d*y+a.f)*b.height/this.canvas.height});}
 return f.apply(this,arguments)};
})()"""
class Audit:
 def __init__(self,b,W):
  self.p=b.new_page(viewport={'width':W,'height':568 if W==320 else 844},device_scale_factor=2,has_touch=True)
  self.errors=[];self.p.on('pageerror',lambda e:self.errors.append(str(e)))
  self.p.route('**/*',lambda r:r.fulfill(status=200,content_type='text/html;charset=utf-8',body=entry)if r.request.url=='http://kitchen.invalid/play.html' else r.abort())
  self.p.add_init_script(observe)
  self.p.add_init_script("localStorage.setItem('kitchen-room-v1',"+json.dumps(json.dumps(fixture['s'],ensure_ascii=False))+")")
  self.p.goto('http://kitchen.invalid/play.html',wait_until='load');self.p.wait_for_function("Object.values(assets).every(a=>a.naturalWidth)")
  self.p.clock.install();self.p.clock.pause_at(self.p.evaluate('Date.now()/1000')+2);self.d=self.p.context.new_cdp_session(self.p);self.tick()
 def tick(self,ms=50):
  self.p.clock.fast_forward(ms);self.frame=self.p.evaluate('guardFrame()')
 def labels(self):return self.frame['labels']
 def find(self,label,prefix=False):
  a=next((q for q in reversed(self.labels())if q['text'].startswith(label) if prefix),None)if prefix else next((q for q in reversed(self.labels())if q['text']==label),None)
  assert a,(label,[q['text']for q in self.labels()]);return a
 def raw(self,a):
  self.start(a);self.end()
 def point(self,a):return {'x':a['x'],'y':a['y'],'id':1}
 def start(self,a):self.d.send('Input.dispatchTouchEvent',{'type':'touchStart','touchPoints':[self.point(a)]})
 def move(self,a):self.d.send('Input.dispatchTouchEvent',{'type':'touchMove','touchPoints':[self.point(a)]})
 def end(self):self.d.send('Input.dispatchTouchEvent',{'type':'touchEnd','touchPoints':[]})
 def tap(self,label,prefix=False):a=self.find(label,prefix);self.raw(a);self.tick();return a
 def status(self):
  s=self.p.evaluate("JSON.parse(localStorage.getItem('kitchen-room-v1'))");r=s['rooms'][s['player']]
  return {'t':s['t'],'status':s['status'],'food':r['food'],'slots':r['slots'],'player':s['player']}
 def getframe(self):return self.p.evaluate('guardFrame().frame')
 def open(self):
  self.tap('继续守厨房')
  assert self.status()['status']=='live'
 def slot(self):
  # Real plus already painted in live room; use first actual local empty plus.
  a=next((q for q in self.labels()if q['text']=='＋'),None);assert a, [q['text']for q in self.labels()];self.raw(a);self.tick()
  assert any(q['text'].startswith('空地')for q in self.labels()),self.labels()
  return a
 def add(self):
  c=self.find('喷水器')
  self.raw(c);self.tick()
  return self.status()
 def staleCategory(self):
  self.open();a=self.slot();before=self.status();cat=self.find('分类 ·',True);spray=self.find('喷水器');paint=self.getframe();self.raw(cat);self.raw(spray)
  assert self.getframe()==paint,('unexpected frame between category and stale card')
  after=self.status();self.tick();labels=[q['text']for q in self.labels()];valid=None
  if '生产' in labels:
   self.tap('生产');categoryLabels=[q['text']for q in self.labels()]
   self.tap(fixture['devices']['garden']['name']);valid={'status':self.status(),'categoryLabels':categoryLabels,'expectedPrice':fixture['gardenPrice']}
  return {'before':before,'after':after,'nativeInputs':[cat,spray],'frame':paint,'labels':labels,'validCategory':valid}
 def staleSell(self):
  self.open();a=self.slot();build=self.add();self.raw(a);self.tick()
  self.tap('回收 +',True);before=self.status();cancel=self.find('取消');confirm=self.find('确认回收');paint=self.getframe()
  self.raw(cancel);self.raw(confirm);assert self.getframe()==paint,('unexpected frame between cancel and stale confirm')
  after=self.status();self.tick();labels=[q['text']for q in self.labels()]
  valid=None
  if any(q.startswith('回收 +')for q in labels):
   self.tap('回收 +',True);self.tap('确认回收');valid=self.status()
  return {'before':before,'after':after,'build':build,'nativeInputs':[cancel,confirm],'frame':paint,'labels':labels,'validSell':valid}
 def slide(self):
  self.open();self.slot();before=self.status();cat=self.find('分类 ·',True)
  spray=self.find('喷水器')
  # Locate exact painted spray rectangle by source: side card name text x==inner+40
  # and baseline y==yy+15; wide card name text x==x+45, baseline y==yy+26.
  side=(spray['drawY']-cat['drawY'])/spray['mx']>52
  k=spray['mx'];edge=spray['drawY']-(15 if side else 26)*k
  out={**spray,'y':edge-1.5*k};inside={**spray,'y':edge+2*k}
  paint=self.getframe();self.start(out);self.move(inside);self.end();assert self.getframe()==paint
  after=self.status();self.tick()
  return {'before':before,'after':after,'slideLogical':3.5,'nativeInputs':[out,inside],'frame':paint,'side':side,'labels':[q['text']for q in self.labels()]}
 def longDrag(self):
  self.open();self.slot();before=self.status();a=self.find('喷水器');m={**a,'x':a['x']-20*a['mx']};self.start(a);self.move(m);self.move(a);self.tick(90);self.end();after=self.status();self.tick()
  return {'before':before,'after':after,'maxSlideLogical':20,'nativeInputs':[a,m,a]}
 def held(self):
  self.open();self.slot();before=self.status();a=self.find('喷水器');paint=self.getframe();self.start(a);self.tick(160);mid=self.status();middlePaint=self.getframe();self.end();after=self.status();self.tick()
  return {'before':before,'during':mid,'after':after,'frameBefore':paint,'frameDuring':middlePaint,'nativeInput':a}
if __name__=='__main__':
 assert opt.output.parent.resolve()==own
 with opt.output.open('x',encoding='utf-8')as f,sync_playwright()as pw:
  b=pw.chromium.launch(executable_path=str(root/'R49-browser-test/chrome-headless-shell-linux64/chrome-headless-shell'),args=['--no-sandbox','--disable-gpu-shader-disk-cache','--disable-cache','--disk-cache-size=1'])
  try:
   for W in ([opt.width]if opt.width else [320,390]):
    for name in opt.case or ['staleCategory','staleSell','slide','held','longDrag']:
     a=Audit(b,W)
     try:
      out=getattr(a,name)();out.update(case=name,width=W,afterGuard=opt.after,manifest=manifest,pageErrors=a.errors)
      f.write(json.dumps(out,ensure_ascii=False)+'\n');f.flush();print(W,name,out['before']['food'],out['after']['food'],out['before']['slots']!=out['after']['slots'],flush=True)
     finally:a.p.close()
  finally:b.close()
