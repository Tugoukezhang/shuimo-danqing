"""Stage7 chef feet regression: exact Stage6 H5, real Rules-seated rooms,
actual Canvas geometry plus controlled all-pose renderer matrix.
Original art read locally for alpha statistics only; no screenshot or media output."""
from pathlib import Path
from datetime import datetime,timedelta,timezone
import argparse,hashlib,json,math,re,runpy,subprocess,traceback
from PIL import Image
from playwright.sync_api import sync_playwright
D=Path(__file__).resolve().parent;ROOT=D.parents[2];BASE=ROOT/'R50-restored-clean';WX=BASE/'wechat'
A=D.parents[1];CK=A/'restore-git-ui-8f2ad82';GAME=A/'restore-git-game-22c99c9';RELEASE=A/'restore-git-release-fbe67f5'
BASE_SHA={'screenSHA256':'1518d9c41f9eac01e6410f8005646763339bb8b3855efa4bd4eb5b903c5b9fea','rulesSHA256':'7537a8f6e987cffa7710d91b419e00c2a67ee67d83ffef019a06b5672eff7de9','entrySHA256':'be7598500358c230dc8313f8b62c15c7e8abe70ce87926c661ce871c7442b9b8','hostSHA256':'4fce83a029913d0f824338d9fc5f769b606e49121b5670a50560d56d1aea41b2','nativeSHA256':'ed54f25576af07ec35a46275db41c72c14101bba7efe4b987411aaa5c14e7fa9'}
sha=lambda s:hashlib.sha256(s.encode()).hexdigest()
p=argparse.ArgumentParser();p.add_argument('--after',action='store_true');p.add_argument('--width',type=int,choices=(320,390));p.add_argument('--output',type=Path,required=True);opt=p.parse_args()
entry,meta,src=runpy.run_path(str(RELEASE/'assemble-release.py'))['build_sources'](BASE,CK,RELEASE,game=GAME)
assert all(meta[k]==v for k,v in BASE_SHA.items())and meta['embeddedMediaChecked']==45 and not meta['savedMedia']
assert sha(entry)==BASE_SHA['entrySHA256']
parts=re.findall(r'<script(?:\s[^>]*)?>(.*?)</script>',entry,re.S);assert len(parts)==4
screen=src['screen']
if opt.after:
 module=(D/'chef-feet.js').read_text();new=runpy.run_path(str(D/'chef-feet-adapter.py'))['adapt_screen'](screen,module)
 assert entry.count(screen)==1;entry=entry.replace(screen,new,1);screen=new;meta=dict(meta,screenSHA256=sha(screen),entrySHA256=sha(entry))
 subprocess.run(['node','--check'],input=screen,text=True,capture_output=True,check=True)
def bounds(a,b):
 start=screen.index(a);end=screen.index(b,start);return screen[start:end]
# Test-only controlled renderer exactly extracted from the product source.
# No replacement inside actual UI/game; these are the same functions called
# explicitly with a known display foot after actual gameplay observation.
matrix_src='\n'.join([bounds(' const icon=(i,x,y,w,h=w)=>{',' const outfits='),bounds(' function chefArt(', ' // This sheet deliberately'),bounds(' function motionSheetReady(', ' function motionCell('),bounds(' function chefMotion(', ' function cookingPose(')])
MATRIX_SHA=sha(matrix_src)
# Real legal Rules fixture: simulate an untreated round to one actual own-chef
# hit. A separate actual Rules configuration chooses a first 熄火猫 like the
# existing openingCat menu, and observes its actual ember effect.
setup="""const v=JSON.parse(require('fs').readFileSync(0,'utf8')),vm=require('vm');const c=vm.createContext({});
process.stdout.write(vm.runInContext(v.trail+'\\n'+v.rules+'\\n'+
'JSON.stringify((()=>{function fresh(outfit,opening){const s=Rules.create(0,false,{wins:0,rounds:0,firstGuide:"done",outfit});Rules.trailCalibrate(s,"standard",305419896);if(opening)s.openingCat=opening;Rules.seat(s,0);s.workshop=true;s.sceneUIVersion=42;s.rooms.forEach((r,i)=>{r.worldRoom=i;r.worldMap=s.map;r.layoutVersion=s.layoutVersion||1});return s}const clone=s=>JSON.parse(JSON.stringify(s));let s=fresh(12),before,hit;for(let i=0;i<120&&s.status==="live";i++){before=clone(s);Rules.second(s);if(s.status==="live"&&s.rooms[0].hp<before.rooms[0].hp){hit=clone(s);break}}if(!hit)throw Error("no actual chef hit");let n=fresh(5,"熄火猫"),ember;for(let i=0;i<120&&n.status==="live";i++){Rules.second(n);if(n.status==="live"&&n.rooms[0].emberUntil>=n.t){ember=clone(n);break}}if(!ember)throw Error("no actual ember");const d=Rules.mapLayout(s.map,s.layoutVersion);return{before,hit:{t:hit.t,hp:hit.rooms[0].hp,contacts:hit.contacts},ember,world:d.worlds.map(w=>({x:w.x,y:w.y,w:w.w,h:w.h,chef:w.chef}))}})())',c))"""
fixtures=json.loads(subprocess.check_output(['node','-e',setup],input=json.dumps({'trail':parts[0],'rules':src['rules']}),text=True))
# Reproduce a separate legal pre-hit state with selected outfit0 only; outfit
# is a supported wardrobe preference, not a rule mutation.
default=json.loads(json.dumps(fixtures['before']));default['record']['outfit']=0
AKEY={'actors':('figure-art/actors.png',220),'garments':('wardrobe-art/garments.png',192),'finalGarments':('wardrobe-art/finalGarments.png',192),'chefMotion41':('motion-art/chefMotion41.png',192)}
alpha={}
for k,(rel,u)in AKEY.items():
 with Image.open(WX/rel)as im:alpha[k]=im.getchannel('A')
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
 expected=0 if opt.after else (a-.93)*84
 assert abs(delta-expected)<1e-4 and abs(dx)<1e-4 and abs(W/q['scaleCSS'][0]-84)<.01,(outfit,pose,delta,expected,dx,q,foot)
 assert not q['mirror']
 return {'outfit':outfit,'pose':pose,'footCSS':foot,'draw':q,'alphaBottomRatio':a,'bottomDeltaLogical':delta,'centerDeltaLogical':dx,'frame':frame['frame']}
def running_matrix(p,frame):
 q=next(v for v in frame['draws']if v['key'] in AKEY)
 physical=q['physicalScale']
 f="""(()=>{const g=document.querySelector('canvas').getContext('2d'),images=assets,s={record:{outfit:0}};
 """+matrix_src+"""
 window.feetMatrix=[];g.save();
 try{g.setTransform(PHYS,0,0,PHYS,0,0);
  for(let outfit=0;outfit<13;outfit++)for(let pose=0;pose<4;pose++)for(const face of [1,-1]){
   window.feetTag={outfit,pose,face,foot:[180,300],side:84};
   chefMotion(pose,180,300,84,outfit,'idle',0,face,false);
  }
 }finally{window.feetTag=null;g.restore()}
 return feetMatrix;
 })()"""
 values=p.evaluate(f.replace('PHYS',str(physical)))
 assert len(values)==104
 for v in values:
  tag,q=v['tag'],v['draw'];outfit,pose,face=tag['outfit'],tag['pose'],tag['face']
  k,sx,sy,u=crop_for(outfit,pose);assert q['key']==k and q['crop']==[sx,sy,u,u]
  assert q['mirror']==(opt.after and face==-1)
  L,T,W,H=q['css'];scx,scy=q['scaleCSS'];x0,y0=q['canvasOrigin'];a=bottom(k,q['crop'])
  dx=(L+W/2-(x0+180*scx))/scx;dy=(T+a*H-(y0+300*scy))/scy
  expected=0 if opt.after else (a-.93)*84
  assert abs(dx)<1e-4 and abs(dy-expected)<1e-4 and abs(W/scx-84)<1e-4 and abs(H/scy-84)<1e-4,(tag,dx,dy,q)
  v.update(centerDeltaLogical=dx,bottomDeltaLogical=dy,alphaBottomRatio=a)
 return values
def state(p):
 s=p.evaluate("JSON.parse(localStorage.getItem('kitchen-room-v1'))")
 return {'t':s['t'],'hp':s['rooms'][s['player']]['hp'],'door':s['rooms'][s['player']]['door'],'food':s['rooms'][s['player']]['food'],'status':s['status'],'contacts':s.get('contacts',[]),'emberUntil':s['rooms'][s['player']].get('emberUntil'),'stateSHA':sha(json.dumps(s,sort_keys=True,ensure_ascii=False,separators=(',',':')))}
def run(b,W,seed,case,missing=False,matrix=False):
 p=b.new_page(viewport={'width':W,'height':568 if W==320 else 844},device_scale_factor=2,has_touch=True)
 errors=[];p.on('pageerror',lambda e:errors.append(str(e)))
 p.route('**/*',lambda r:r.fulfill(status=200,content_type='text/html;charset=utf-8',body=entry)if r.request.url=='http://feet.invalid/play.html' else r.abort())
 p.add_init_script(HOOK)
 p.add_init_script("localStorage.setItem('kitchen-room-v1',"+json.dumps(json.dumps(seed,ensure_ascii=False))+")")
 try:
  p.goto('http://feet.invalid/play.html',wait_until='load');p.wait_for_function("Object.keys(assets).length===36&&Object.values(assets).every(a=>a.naturalWidth)",timeout=20000)
  origin=datetime(2026,1,1,tzinfo=timezone.utc);p.clock.install(time=origin);p.clock.pause_at(origin+timedelta(seconds=3))
  def tick(ms=50):p.clock.fast_forward(ms);return p.evaluate('feetAudit')
  frame=tick()
  if missing:
   # Explicit controlled readiness failure, never a file or art mutation:
   # preserve original loaded reference and restore after the actual fallback.
   p.evaluate("()=>{window.heldMotion=assets.chefMotion41;assets.chefMotion41=null}")
  a=next(q for q in frame['labels']if q['text']=='继续守厨房')
  p.touchscreen.tap(a['x'],a['y']);frame=tick();outfit=seed['record']['outfit']
  before=state(p)
  expectedPose=1 if case=='ember'else 0
  samples=[dict(tag='actual legal entry',state=before,geometry=sample(frame,outfit,expectedPose))]
  if case!='ember':
   actual=None
   for _ in range(12):
    frame=tick(200);st=state(p)
    if st['t']==fixtures['hit']['t'] and st['hp']==fixtures['hit']['hp']:
     v=sample(frame,outfit,2,True)
     if v:actual=dict(tag='actual accepted chef hit',state=st,geometry=v);break
   assert actual,('no actual hurt draw',state(p),fixtures['hit'])
   samples.append(actual)
  else:assert before['emberUntil']>=before['t']
  if missing:p.evaluate("()=>{assets.chefMotion41=window.heldMotion;delete window.heldMotion}")
  m=running_matrix(p,frame)if matrix else []
  events=p.evaluate('feetAudit.touches');assert len(events)==1 and events[0]['trusted'] and not errors,(events,errors)
  return {'case':case,'width':W,'samples':samples,'matrix':m,'missingMotionControlled':missing,'nativeTouches':1,'pageErrors':errors}
 finally:p.close()
assert opt.output.resolve().parent==D and opt.output.suffix=='.jsonl'
with opt.output.open('x',encoding='utf-8')as f,sync_playwright()as pw:
 b=pw.chromium.launch(executable_path=str(ROOT/'R49-browser-test/chrome-headless-shell-linux64/chrome-headless-shell'),args=['--no-sandbox','--disable-dev-shm-usage','--disable-gpu-shader-disk-cache','--disable-cache','--disk-cache-size=1','--media-cache-size=1'])
 try:
  ok=True
  for W in ([opt.width]if opt.width else [320,390]):
   for name,seed,miss,mat in [('garment',fixtures['before'],False,True),('default',default,True,False),('ember',fixtures['ember'],False,False)]:
    row={'manifest':meta,'sourceMatrixSHA':MATRIX_SHA,'after':opt.after,'case':name,'width':W,'pass':False}
    try:row.update(run(b,W,seed,name,miss,mat));row['pass']=True
    except Exception as e:row.update(error=str(e)[:1400],traceback=traceback.format_exc()[-2000:]);ok=False
    f.write(json.dumps(row,ensure_ascii=False)+'\n');f.flush();print(W,name,row['pass'],[(v['geometry']['pose'],round(v['geometry']['bottomDeltaLogical'],4))for v in row.get('samples',[])],len(row.get('matrix',[])),row.get('error',''),flush=True)
  assert ok,'One or more actual geometry tests failed'
 finally:b.close()
