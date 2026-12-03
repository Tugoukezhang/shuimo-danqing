"""R50→RB12 historical ledger, exact Stage4 source and actual wardrobe crop map.
Only read original local alpha numerics and observe actual Canvas draw geometry.
No screenshot, raster output, asset/H5 persistence, new product code or perf tests.
"""
from pathlib import Path
from datetime import datetime,timedelta,timezone
import argparse,hashlib,json,re,runpy
from PIL import Image
from playwright.sync_api import sync_playwright

D=Path(__file__).resolve().parent;ROOT=D.parents[1];BASE=ROOT/'R50-restored-clean';WX=BASE/'wechat'
CHECKOUT=D.parent/'restore-git-ui-8f2ad82';GAME=D.parent/'restore-git-game-22c99c9'
SHA={'screenSHA256':'7cee8b97974abf0dd0cbe8860ad717c090483c688ba29a4fd380e1e0feacd3bd','rulesSHA256':'7537a8f6e987cffa7710d91b419e00c2a67ee67d83ffef019a06b5672eff7de9','entrySHA256':'8b90c281626eb13c356b8fe900c8aec272e1e6a45588e47420518321fcd1f639','hostSHA256':'70d902fdb745b0a5f9c6cdb092fca52fe9e0f4ef49479030eb92c3bcef203fe8','nativeSHA256':'85e25247a37aec1f8192cada95454fbfa60b1cf58ac8bcedd0dd4c235812e881'}
ASSETS={'actors':('figure-art/actors.png',220),'garments':('wardrobe-art/garments.png',192),'finalGarments':('wardrobe-art/finalGarments.png',192),'chefMotion41':('motion-art/chefMotion41.png',192)}
sha=lambda s:hashlib.sha256(s.encode()).hexdigest()
def source():
 h,m,src=runpy.run_path(str(GAME/'assemble-game.py'))['build_sources'](BASE,CHECKOUT,GAME)
 assert all(m[k]==v for k,v in SHA.items())and m['embeddedMediaChecked']==45 and not m['savedMedia']
 assert sha(h)==SHA['entrySHA256']and sha(src['screen'])==SHA['screenSHA256']
 screen=src['screen']
 # If anything changed, stop rather than reasoning from stale formulae.
 for token in ('let runnerChef = KitchenGrounded.lobbyPresenter({','chefArt(1, rect.x, rect.y, rect.width, outfit);','187 / 192 : .93','218 / 220 : .93','foot-size*.93','-size/2,-size*.96,size','images.finalGarments,pose*192,(preview-9)*192','images.garments,pose*192,(preview-1)*192'):
  assert token in screen,token
 return h,src,m
def cell_for(outfit,pose):
 if outfit==0:return 'actors',pose*220,0,220
 if outfit<=8:return 'garments',pose*192,(outfit-1)*192,192
 return 'finalGarments',pose*192,(outfit-9)*192,192
def alpha_rows():
 alphas={}
 for key,(p,u)in ASSETS.items():
  with Image.open(WX/p)as im:
   assert im.mode=='RGBA'
   alphas[key]=im.getchannel('A')
 # Numeric alpha>=32, bottom exclusive, same as prior depth test.
 def row(k,sx,sy,u):
  sheet=alphas[k];assert sx+u<=sheet.width and sy+u<=sheet.height
  a=sheet.crop((sx,sy,sx+u,sy+u));bb=a.point([0]*32+[255]*224).getbbox();assert bb
  bottom3=[]
  for y in range(max(bb[1],bb[3]-3),bb[3]):
   for x in range(bb[0],bb[2]):
    if a.getpixel((x,y))>=32:bottom3.append(x)
  return {'key':k,'crop':[sx,sy,u,u],'alphaBBox':list(bb),'alphaBottomExclusive':bb[3],'bottom3X':[min(bottom3),max(bottom3)+1],
          'supportXCenterDeltaAt75':((min(bottom3)+max(bottom3)+1)/2-u/2)*75/u,
          'fixed93BottomDeltaAt84':(bb[3]/u-.93)*84}
 portraits=[]
 for outfit in range(13):
  for pose in range(4):
   k,sx,sy,u=cell_for(outfit,pose);r=row(k,sx,sy,u)
   anchor=218 if outfit==0 else 187
   r.update(outfit=outfit,pose=pose,lobbyPortraitActualPose=(pose==1),pose1Anchor=anchor,
            lobbyPose1BottomDeltaAt75=(r['alphaBottomExclusive']-anchor)*75/u if pose==1 else None)
   portraits.append(r)
 motion=[]
 for y in range(2):
  for f in range(4):
   r=row('chefMotion41',f*192,y*192,192)
   r.update(row=y,frame=f,fixed96BottomDeltaAt75=(r['alphaBottomExclusive']/192-.96)*75);motion.append(r)
 return portraits,motion
HOOK=r"""(()=>{
 const g=CanvasRenderingContext2D.prototype,D=g.drawImage,F=g.fillRect,T=g.fillText;
 window.wardrobeAudit={frame:0,draws:[],labels:[],touches:[]};
 document.addEventListener('touchend',e=>wardrobeAudit.touches.push({trusted:e.isTrusted}),true);
 const main=c=>c.canvas===document.querySelector('canvas');
 g.fillRect=function(x,y,w,h){if(main(this)&&x===0&&y===0&&w===this.canvas.width&&h===this.canvas.height){wardrobeAudit.frame++;wardrobeAudit.draws=[];wardrobeAudit.labels=[]}return F.apply(this,arguments)};
 g.drawImage=function(im,...v){if(main(this)&&typeof assets!=='undefined'&&v.length===8){
  const key=['actors','garments','finalGarments'].find(k=>assets[k]===im);if(key){
   const m=this.getTransform(),b=this.canvas.getBoundingClientRect(),kx=b.width/this.canvas.width,ky=b.height/this.canvas.height;
   const x=v[4],y=v[5],w=v[6],h=v[7];
   wardrobeAudit.draws.push({key,crop:v.slice(0,4),sheet:[im.width,im.height],css:[b.x+(m.a*x+m.c*y+m.e)*kx,b.y+(m.b*x+m.d*y+m.f)*ky,Math.abs(m.a*w)*kx,Math.abs(m.d*h)*ky],mirror:m.a<0,seq:wardrobeAudit.draws.length});
  }}return D.call(this,im,...v)};
 g.fillText=function(t,x,y,w){if(main(this)){const m=this.getTransform(),b=this.canvas.getBoundingClientRect(),q=this.measureText(String(t)),z=Math.min(1,w===undefined?1:w/(q.width||1)),kx=b.width/this.canvas.width,ky=b.height/this.canvas.height;
  const cx=x+(q.actualBoundingBoxRight-q.actualBoundingBoxLeft)*z/2,cy=y+(q.actualBoundingBoxDescent-q.actualBoundingBoxAscent)/2;
  wardrobeAudit.labels.push({text:String(t),x:b.x+(m.a*cx+m.c*cy+m.e)*kx,y:b.y+(m.b*cx+m.d*cy+m.f)*ky});}return T.apply(this,arguments)};
})()"""
def run(b,h,W,H):
 p=b.new_page(viewport={'width':W,'height':H},device_scale_factor=2,has_touch=True)
 errors=[];p.on('pageerror',lambda e:errors.append(str(e)))
 p.route('**/*',lambda r:r.fulfill(status=200,content_type='text/html;charset=utf-8',body=h)if r.request.url=='http://grounds.invalid/play.html' else r.abort())
 p.add_init_script(HOOK)
 try:
  p.goto('http://grounds.invalid/play.html',wait_until='load');p.wait_for_function("Object.values(assets).every(a=>a.naturalWidth)",timeout=20000)
  origin=datetime(2026,1,1,tzinfo=timezone.utc);p.clock.install(time=origin);p.clock.pause_at(origin+timedelta(seconds=3))
  def tick():p.clock.fast_forward(50);return p.evaluate('wardrobeAudit')
  frame=tick();taps=[]
  def tap(label):
   nonlocal frame
   a=next(q for q in reversed(frame['labels'])if q['text']==label)
   p.touchscreen.tap(a['x'],a['y']);taps.append({'label':label,'point':[a['x'],a['y']]});frame=tick()
  tap('衣橱')
  poseNames=['做饭','休息','受击','欢呼'];pairs=set();samples=[];page=0
  def sample(pose,page):
   names=[q['text']for q in frame['labels']];assert '动作 · '+poseNames[pose] in names
   observed=[]
   # Each visible card is actual real display crop; the first/default hero
   # preview may repeat the same cell. All exact source strips preserved.
   outfits=range(9)if page==0 else range(9,13)
   for i in outfits:
    k,sx,sy,u=cell_for(i,pose);v=[q for q in frame['draws']if q['key']==k and q['crop']==[sx,sy,u,u]]
    assert v,(W,pose,page,i,frame['draws'])
    # Hero larger than any grid card; choose smaller actual card.
    q=min(v,key=lambda q:q['css'][2]);assert q['css'][2]>0 and abs(q['css'][2]-q['css'][3])<.02 and not q['mirror']
    observed.append({'outfit':i,'pose':pose,'draw':q});pairs.add((i,pose))
   assert len(observed)==len(outfits)
   samples.append({'pose':pose,'page':page,'frame':frame['frame'],'observed':observed})
  for pose in range(4):
   sample(pose,page);tap('下一页'if page==0 else '上一页');page=1-page;sample(pose,page)
   if pose<3:tap('动作 · '+poseNames[pose])
  assert len(pairs)==52 and not errors
  ev=p.evaluate('wardrobeAudit.touches');assert all(v['trusted']for v in ev)and len(ev)==len(taps)
  return {'width':W,'height':H,'pairs':len(pairs),'samples':samples,'nativeTouches':len(ev),'taps':taps,'pageErrors':errors,
          'scope':'actual wardrobe preview crop geometry, not grounded world movement'}
 finally:p.close()
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--output',type=Path,required=True);p.add_argument('--alpha-only',action='store_true');a=p.parse_args()
 assert a.output.resolve().parent==D and a.output.suffix=='.json'
 h,src,meta=source();portraits,motion=alpha_rows()
 out={'exactStage4':SHA,'portraits':portraits,'motion':motion,'actualWardrobe':[],'rasterOutput':False}
 if not a.alpha_only:
  with sync_playwright()as pw:
   b=pw.chromium.launch(executable_path=str(ROOT/'R49-browser-test/chrome-headless-shell-linux64/chrome-headless-shell'),args=['--no-sandbox','--disable-dev-shm-usage','--disable-gpu-shader-disk-cache','--disable-cache','--disk-cache-size=1','--media-cache-size=1'])
   try:
    for W,H in ((320,568),(390,844)):
     out['actualWardrobe'].append(run(b,h,W,H));print(W,'52/52 actual wardrobe crop pairs',flush=True)
   finally:b.close()
 with a.output.open('x',encoding='utf-8')as f:json.dump(out,f,ensure_ascii=False,indent=2);f.write('\n')
 print('portrait alpha records',len(portraits),'motion records',len(motion),'lobby pose1 bottom residual max',max(abs(q['lobbyPose1BottomDeltaAt75'])for q in portraits if q['pose']==1),'fixed.93 fallback max abs at84',max(abs(q['fixed93BottomDeltaAt84'])for q in portraits),'default motion max abs at75',max(abs(q['fixed96BottomDeltaAt75'])for q in motion))
