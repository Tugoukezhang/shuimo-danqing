"""Exact final Stage7 narrow real garment cook→accepted chef hit.
No controlled pose matrix, screenshot, raster or composed-source output.
"""
from pathlib import Path
from datetime import datetime,timedelta,timezone
import argparse,hashlib,json,re,runpy,subprocess,traceback
from PIL import Image
from playwright.sync_api import sync_playwright
D=Path(__file__).resolve().parent;ROOT=D.parents[2];BASE=ROOT/'R50-restored-clean';WX=BASE/'wechat'
sha=lambda s:hashlib.sha256(s.encode()).hexdigest()
p=argparse.ArgumentParser()
for field in ('checkout','game','release','stage7'):p.add_argument('--'+field,type=Path,required=True)
for field in ('screen','rules','entry','host','native'):p.add_argument('--'+field+'-sha',required=True)
p.add_argument('--width',type=int,choices=(320,390),default=390)
p.add_argument('--reference',type=Path)
p.add_argument('--output',type=Path,required=True);opt=p.parse_args()
entry,meta,src=runpy.run_path(str(opt.stage7/'assemble-ground-effects.py'))['build_sources'](BASE,opt.checkout,opt.stage7,game=opt.game,release=opt.release)
for field in ('screen','rules','entry','host','native'):
 expected=getattr(opt,field+'_sha');assert meta[field+'SHA256']==expected and sha(entry if field=='entry'else src[field])==expected
assert meta['embeddedMediaChecked']==45 and not meta['savedMedia']
parts=re.findall(r'<script(?:\s[^>]*)?>(.*?)</script>',entry,re.S);assert len(parts)==4
# Real legal rules fixture of a genuine accepted chef hit, same as the
# original independent audit but no other scenario/matrix.
setup="""const v=JSON.parse(require('fs').readFileSync(0,'utf8')),vm=require('vm');const c=vm.createContext({});
process.stdout.write(vm.runInContext(v.trail+'\\n'+v.rules+'\\n'+
'JSON.stringify((()=>{const s=Rules.create(0,false,{wins:0,rounds:0,firstGuide:"done",outfit:12});Rules.trailCalibrate(s,"standard",305419896);Rules.seat(s,0);s.workshop=true;s.sceneUIVersion=42;s.rooms.forEach((r,i)=>{r.worldRoom=i;r.worldMap=s.map;r.layoutVersion=s.layoutVersion||1});let before,hit;for(let i=0;i<120&&s.status==="live";i++){before=JSON.parse(JSON.stringify(s));Rules.second(s);if(s.status==="live"&&s.rooms[0].hp<before.rooms[0].hp){hit=JSON.parse(JSON.stringify(s));break}}if(!hit)throw Error("no actual chef hit");const d=Rules.mapLayout(s.map,s.layoutVersion);return{before,hit:{t:hit.t,hp:hit.rooms[0].hp,contacts:hit.contacts},world:d.worlds.map(w=>({x:w.x,y:w.y,w:w.w,h:w.h,chef:w.chef}))}})())',c))"""
fixtures=json.loads(subprocess.check_output(['node','-e',setup],input=json.dumps({'trail':parts[0],'rules':src['rules']}),text=True))
AKEY={'actors':('figure-art/actors.png',220),'garments':('wardrobe-art/garments.png',192),'finalGarments':('wardrobe-art/finalGarments.png',192),'chefMotion41':('motion-art/chefMotion41.png',192)}
alpha={}
with Image.open(WX/AKEY['finalGarments'][0])as im:alpha['finalGarments']=im.getchannel('A')
def crop_for(outfit,pose):
 return ('actors',pose*220,0,220)if outfit==0 else ('garments',pose*192,(outfit-1)*192,192)if outfit<=8 else ('finalGarments',pose*192,(outfit-9)*192,192)
def bottom(key,crop):
 sx,sy,w,h=map(int,crop);a=alpha[key].crop((sx,sy,sx+w,sy+h));b=a.point([0]*32+[255]*224).getbbox();assert b;return b[3]/h
HOOK=r"""(()=>{
 const g=CanvasRenderingContext2D.prototype,D=g.drawImage,F=g.fillRect,T=g.fillText;
 window.feetAudit={frame:0,draws:[],labels:[],touches:[]};window.feetMatrix=[];window.feetTag=null;
 document.addEventListener('touchend',e=>feetAudit.touches.push({trusted:e.isTrusted}),true);
 const main=c=>c.canvas===document.querySelector('canvas');
 g.fillRect=function(x,y,w,h){if(main(this)&&x===0&&y===0&&w===this.canvas.width&&h===this.canvas.height){feetAudit.frame++;feetAudit.draws=[];feetAudit.labels=[]}return F.apply(this,arguments)};
 g.drawImage=function(im,...v){if(main(this)&&typeof assets!=='undefined'&&v.length===8){
  const key=['rooms29','r43Rooms','greenhouse','clocktower','actors','garments','finalGarments','chefMotion41'].find(k=>assets[k]===im);
  if(key){const m=this.getTransform(),b=this.canvas.getBoundingClientRect(),kx=b.width/this.canvas.width,ky=b.height/this.canvas.height,
   X=(x,y)=>b.x+(m.a*x+m.c*y+m.e)*kx,Y=(x,y)=>b.y+(m.b*x+m.d*y+m.f)*ky;
   const x=v[4],y=v[5],w=v[6],h=v[7],x0=X(x,y),y0=Y(x,y),x1=X(x+w,y+h),y1=Y(x+w,y+h);
   const q={key,crop:v.slice(0,4),sheet:[im.width,im.height],css:[Math.min(x0,x1),Math.min(y0,y1),Math.abs(x1-x0),Math.abs(y1-y0)],scaleCSS:[Math.abs(m.a)*kx,Math.abs(m.d)*ky],physicalScale:Math.abs(m.d),mirror:m.a<0,canvasOrigin:[b.x,b.y],skew:[m.b,m.c]};
   if(feetTag){feetMatrix.push({tag:feetTag,draw:q});}else feetAudit.draws.push(q);
  }}return D.call(this,im,...v)};
 g.fillText=function(t,x,y,w){if(main(this)){const m=this.getTransform(),b=this.canvas.getBoundingClientRect(),q=this.measureText(String(t)),z=Math.min(1,w===undefined?1:w/(q.width||1)),kx=b.width/this.canvas.width,ky=b.height/this.canvas.height,
  cx=x+(q.actualBoundingBoxRight-q.actualBoundingBoxLeft)*z/2,cy=y+(q.actualBoundingBoxDescent-q.actualBoundingBoxAscent)/2;
  feetAudit.labels.push({text:String(t),x:b.x+(m.a*cx+m.c*cy+m.e)*kx,y:b.y+(m.b*cx+m.d*cy+m.f)*ky});}return T.apply(this,arguments)};
})()"""
def projecting(frame,room=0):
 boxes=[]
 for q in frame['draws']:
  if q['key'] not in ('rooms29','r43Rooms','greenhouse','clocktower'):continue
  sx,sy,sw,sh=q['crop'];iw,ih=q['sheet']
  if sw!=iw/2 or int(sx/(iw/2))+2*int(sy/(ih/2))!=room:continue
  x,y,w,h=q['css'];boxes.append([x,y,x+w,y+h])
 assert boxes,frame['draws'][:12]
 L,T,R,B=min(q[0]for q in boxes),min(q[1]for q in boxes),max(q[2]for q in boxes),max(q[3]for q in boxes)
 w=fixtures['world'][room];z=(R-L)/w['w'];zy=(B-T)/w['h']
 return {'x':L+(w['chef']['x']-w['x'])*z,'y':T+(w['chef']['y']-w['y'])*zy,'z':z,'zy':zy,'roomRect':[L,T,R,B]}
def sample(frame,outfit,pose,may_be_absent=False):
 k,sx,sy,u=crop_for(outfit,pose);draws=[q for q in frame['draws']if q['key']==k and q['crop']==[sx,sy,u,u] and abs(q['css'][3]/q['scaleCSS'][1]-84)<.02]
 if may_be_absent and not draws:return None
 assert len(draws)==1,(k,outfit,pose,draws,[q for q in frame['draws']if q['key']in AKEY])
 q=draws[0];foot=projecting(frame);L,T,W,H=q['css'];a=bottom(k,q['crop']);delta=(T+a*H-foot['y'])/q['scaleCSS'][1];dx=(L+W/2-foot['x'])/q['scaleCSS'][0]
 expected=0
 assert abs(delta-expected)<1e-4 and abs(dx)<1e-4 and abs(W/q['scaleCSS'][0]-84)<.01,(outfit,pose,delta,expected,dx,q,foot)
 if pose==0:assert not q['mirror']
 return {'outfit':outfit,'pose':pose,'footCSS':foot,'draw':q,'alphaBottomRatio':a,'bottomDeltaLogical':delta,'centerDeltaLogical':dx,'frame':frame['frame']}
def state(p):
 s=p.evaluate("JSON.parse(localStorage.getItem('kitchen-room-v1'))")
 return {'t':s['t'],'hp':s['rooms'][s['player']]['hp'],'door':s['rooms'][s['player']]['door'],'food':s['rooms'][s['player']]['food'],'status':s['status'],'contacts':s.get('contacts',[]),'emberUntil':s['rooms'][s['player']].get('emberUntil'),'stateSHA':sha(json.dumps(s,sort_keys=True,ensure_ascii=False,separators=(',',':')))}

def run(b,W):
 p=b.new_page(viewport={'width':W,'height':568 if W==320 else 844},device_scale_factor=2,has_touch=True)
 errors=[];p.on('pageerror',lambda e:errors.append(str(e)))
 p.route('**/*',lambda r:r.fulfill(status=200,content_type='text/html;charset=utf-8',body=entry)if r.request.url=='http://feet-final.invalid/play.html' else r.abort())
 p.add_init_script(HOOK);seed=fixtures['before']
 p.add_init_script("localStorage.setItem('kitchen-room-v1',"+json.dumps(json.dumps(seed,ensure_ascii=False))+")")
 try:
  p.goto('http://feet-final.invalid/play.html',wait_until='load');p.wait_for_function("Object.keys(assets).length===36&&Object.values(assets).every(a=>a.naturalWidth)",timeout=20000)
  origin=datetime(2026,1,1,tzinfo=timezone.utc);p.clock.install(time=origin);p.clock.pause_at(origin+timedelta(seconds=3))
  def tick(ms=50):p.clock.fast_forward(ms);return p.evaluate('feetAudit')
  frame=tick();a=next(q for q in frame['labels']if q['text']=='继续守厨房')
  p.touchscreen.tap(a['x'],a['y']);frame=tick();outfit=seed['record']['outfit']
  before=state(p);samples=[dict(tag='actual legal entry',state=before,geometry=sample(frame,outfit,0))]
  actual=None
  for _ in range(15):
   frame=tick(200);st=state(p)
   if st['t']==fixtures['hit']['t'] and st['hp']==fixtures['hit']['hp']:
    v=sample(frame,outfit,2,True)
    if v:actual=dict(tag='actual accepted chef hit',state=st,geometry=v);break
  assert actual,('no actual hurt draw',state(p),fixtures['hit'])
  samples.append(actual)
  assert any(q['target']=='chef'and q['room']==0 for q in actual['state']['contacts'])
  assert before['hp']>actual['state']['hp']
  assert samples[0]['geometry']['footCSS']==samples[1]['geometry']['footCSS']
  # A3 may supply an actual left-facing contact; this A1 audit checks unchanged
  # geometry regardless of reflection, not a duplicate direction contract.
  ev=p.evaluate('feetAudit.touches');assert len(ev)==1 and ev[0]['trusted']and not errors,(ev,errors)
  match=None
  if opt.reference:
   prior=next(z for z in (json.loads(l)for l in opt.reference.read_text().splitlines())if z['width']==W and z['case']=='garment' and z['pass'])
   assert len(prior['samples'])==len(samples)
   for x,y in zip(prior['samples'],samples):
    u,v=x['geometry'],y['geometry'];assert x['state']['stateSHA']==y['state']['stateSHA']and u['footCSS']==v['footCSS']
    assert u['draw']['crop']==v['draw']['crop']and u['draw']['key']==v['draw']['key']
    assert max(abs(u['draw']['css'][i]-v['draw']['css'][i])for i in range(4))<1e-6
   match=True
  return {'case':'garment cook and accepted hurt','width':W,'samples':samples,'matchesIndependentA1':match,'nativeTouches':1,'pageErrors':errors}
 finally:p.close()

assert opt.output.resolve().parent==D and opt.output.suffix=='.jsonl'
with opt.output.open('x',encoding='utf-8')as f,sync_playwright()as pw:
 b=pw.chromium.launch(executable_path=str(ROOT/'R49-browser-test/chrome-headless-shell-linux64/chrome-headless-shell'),args=['--no-sandbox','--disable-dev-shm-usage','--disable-gpu-shader-disk-cache','--disable-cache','--disk-cache-size=1','--media-cache-size=1'])
 row={'manifest':meta,'pass':False}
 try:
  try:row.update(run(b,opt.width));row['pass']=True
  except Exception as e:row.update(error=str(e)[:1500],traceback=traceback.format_exc()[-2000:])
  f.write(json.dumps(row,ensure_ascii=False)+'\n');f.flush()
  print(opt.width,row['pass'],[(x['geometry']['pose'],x['geometry']['bottomDeltaLogical'],x['geometry']['draw']['mirror'])for x in row.get('samples',[])],row.get('error',''),flush=True)
  assert row['pass'],'Narrow integrated actual chef foot test failed'
 finally:b.close()
