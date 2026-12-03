"""Exact Stage3 quality preference and card-hold numeric native H5 proof.
No screenshots, pixel readback, audio or asset writes."""
from pathlib import Path
import argparse,hashlib,json,re,runpy,traceback
from playwright.sync_api import sync_playwright
P=argparse.ArgumentParser();P.add_argument('--log',required=True,type=Path);P.add_argument('--candidate',action='store_true');A=P.parse_args()
D=Path(__file__).resolve().parent;ROOT=D.parent.parent.parent;R=ROOT/'R50-restored-clean';C=ROOT/'kitchen-next-20261203/restore-git-ui-8f2ad82'
sha=lambda x:hashlib.sha256(x.encode() if isinstance(x,str) else x).hexdigest()
html,meta,blocks=runpy.run_path(str(C/'ui/assemble-ui.py'))['build_sources'](R,C,C/'ui')
assert meta['screenSHA256']=='2c0f778033857a213b95771c6015432c5458473b77d65f5dae780d8fe0bf6f8a'
assert meta['rulesSHA256']=='a93153ecd1dfaeeec048f2a91d7c8b82a37f535b30387216c59dfeacb74f3ff5'
assert meta['entrySHA256']=='aea443131420daed4d1aa162011468bc0ca17749cb7a9e0800b9f4e1d16fd69c'
assert meta['hostSHA256']=='b585f11cef74da3e4767d6585b75e080b21ab044b1d759c24c4efa1500cf92b6'
assert meta['nativeSHA256']=='5c7c3a1a6a89bcd8fdcad10f367f4e7b7acbfe255d7c9a1c916e738bdacc699c'
screen=blocks['screen'];host=blocks['host'];source=screen;newhost=host
if A.candidate:
 adapter=runpy.run_path(str(D/'r50-quality-press.py'));mod=(D/'quality-press.js').read_text()
 source=adapter['adapt_screen'](screen,mod);newhost=adapter['adapt_host'](host,mod)
 assert re.findall(r"data:[^;,\s\"']+;base64,[A-Za-z0-9+/=]+",host)==re.findall(r"data:[^;,\s\"']+;base64,[A-Za-z0-9+/=]+",newhost)
def probe(src):
 def edit(a,b):
  nonlocal src
  assert src.count(a)==1,a[:100]
  src=src.replace(a,b,1)
 mark="panel(x+2,y+2,w-4,h-4,'rgba(238,222,163,.24)',5);return true;"
 edit(mark,"panel(x+2,y+2,w-4,h-4,'rgba(238,222,163,.24)',5);qaPress.shades.push({x,y,w,h});return true;")
 edit("g.restore();env.frame(draw);","qaPress.ui={page,prepare:prepare46,chapterRun:s.chapterRun||null,nightChoice:nightChoice46,viewH,pageOffset,player:s.player,t:s.t,status:s.status,outfit:s.record.outfit||0,record:s.record,phase,clock,state:s,gesture:gesture?{x:gesture.x,y:gesture.y,lastX:gesture.lastX,lastY:gesture.lastY,dragged:gesture.dragged,page:gesture.page,press:gesture.press?{rect:[gesture.press.target.x,gesture.press.target.y,gesture.press.target.w,gesture.press.target.h]}:null}:null,buttons:buttons.map(b=>({x:b.x,y:b.y,w:b.w,h:b.h,custom:!!b.hit})),canvas:[canvas.width,canvas.height]};g.restore();env.frame(draw);")
 return src
HOOK=r"""(()=>{
const p=CanvasRenderingContext2D.prototype,fr=p.fillRect,ft=p.fillText;
window.qaPress={labels:[],shades:[]};window.qaTouches=[];
const main=g=>g.canvas===document.querySelector('canvas');
const pos=(g,x,y)=>{const m=g.getTransform(),k=360/g.canvas.width;return [(m.a*x+m.c*y+m.e)*k,(m.b*x+m.d*y+m.f)*k]};
p.fillRect=function(x,y,w,h){if(main(this)&&x===0&&y===0&&w===this.canvas.width&&h===this.canvas.height)qaPress={labels:[],shades:[]};return fr.call(this,x,y,w,h)};
p.fillText=function(t,x,y,...a){if(main(this)){const q=pos(this,x,y),m=this.getTransform(),w=Math.min(this.measureText(t).width,a[0]??Infinity)*Math.abs(m.a)*360/this.canvas.width;qaPress.labels.push({t:String(t),x:q[0]+(this.textAlign==='center'?0:['end','right'].includes(this.textAlign)?-w/2:w/2),y:q[1]})}return ft.call(this,t,x,y,...a)};
for(const t of ['pointerdown','pointermove','pointerup','pointercancel'])document.addEventListener(t,e=>{qaTouches.push({t,trusted:e.isTrusted,x:e.clientX,y:e.clientY});},true);
})();"""
URL='http://quality-press.invalid/play.html';chrome=ROOT/'R49-browser-test/chrome-headless-shell-linux64/chrome-headless-shell'
def run(b,w):
 h=568 if w==320 else 844;p=b.new_page(viewport={'width':w,'height':h},device_scale_factor=2,has_touch=True)
 out={'kind':'case','viewport':[w,h],'candidate':A.candidate,'samples':[],'touches':[],'errors':[],'pass':False}
 data=html.replace(screen,probe(source),1).replace(host,newhost,1)
 p.route('**/*',lambda r:r.fulfill(status=200,content_type='text/html;charset=utf-8',body=data) if r.request.url==URL else r.abort())
 p.add_init_script(HOOK);p.on('pageerror',lambda e:out['errors'].append(str(e)))
 try:
  p.goto(URL,wait_until='load');p.wait_for_function("Object.values(assets).every(a=>a.naturalWidth)")
  p.clock.install();p.clock.pause_at(p.evaluate('Date.now()/1000')+.25);p.clock.run_for(70)
  cdp=p.context.new_cdp_session(p);f=lambda:p.evaluate('qaPress')
  def canvas():return p.locator('canvas').bounding_box()
  def coord(x,y):
   r=canvas();sc=r['width']/360;return(r['x']+x*sc,r['y']+y*sc)
  def label(t):
   q=[a for a in f()['labels'] if a['t']==t];assert q,(t,f()['ui']['page'],[a['t'] for a in f()['labels']])
   return q[-1]['x'],q[-1]['y']-5
  def tap(x,y,name):
   p.touchscreen.tap(*coord(x,y));p.clock.run_for(34);out['touches'].append(name)
  def event(t,xy=None):
   touch=[] if xy is None else [{'x':coord(*xy)[0],'y':coord(*xy)[1],'id':1}]
   cdp.send('Input.dispatchTouchEvent',{'type':t,'touchPoints':touch});p.clock.run_for(34)
  def observe(tag):
   q=f();u=q['ui'];s=u.pop('state');q['stateSHA']=sha(json.dumps(s,sort_keys=True));q['tag']=tag;q['cssCanvas']=canvas();q['backing']=u['canvas'];q['prefs']=p.evaluate("localStorage.getItem('kitchen-quality-v1')");out['samples'].append(q);return q
  def contains(sh,x,y):return sh['x']<=x<sh['x']+sh['w'] and sh['y']<=y<sh['y']+sh['h']
  def held(tag,xy,wanted):
   q=observe(tag);assert q['ui']['gesture'] is not None
   actual=any(contains(a,*xy) for a in q['shades']);assert actual==wanted,(tag,q['shades'],xy)
   return q
  def checkCard(tag,rect,read,release=False):
   center=(rect['x']+rect['w']/2,rect['y']+rect['h']/2);before=read()
   event('touchStart',center);held(tag+' hold',center,A.candidate);event('touchCancel');q=observe(tag+' cancel');assert read()==before and not q['shades']
   border=(rect['x']+.8,center[1]);outside=(rect['x']-2.5,center[1])
   event('touchStart',border);held(tag+' edge hold',border,A.candidate);event('touchMove',outside);q=observe(tag+' drift outside');assert q['ui']['gesture'] and not q['ui']['gesture']['dragged'] and not q['shades'];event('touchEnd');assert read()==before
   if release:
    event('touchStart',center);held(tag+' actual selection hold',center,A.candidate);event('touchEnd');observe(tag+' selected');assert read()!=before
  tap(*label('开始守灶'),'enter actual prepare')
  q=observe('prepare open');assert q['ui']['page']=='prepare'
  cards=[a for a in q['ui']['buttons'] if a['w']==102 and a['h']==84];assert len(cards)==3
  checkCard('prepare classic',cards[1],lambda:f()['ui']['prepare']['mode'],True)
  assert f()['ui']['prepare']['mode']=='classic'
  tap(*label('返回'),'prepare back');assert f()['ui']['page']=='title'
  tap(*label('章节手记'),'enter actual chapter book');q=observe('chapter open');assert q['ui']['page']=='campaign'
  chapters=[a for a in q['ui']['buttons'] if a['x']==10 and a['w']==340 and a['h']>100];assert len(chapters)==1
  checkCard('open chapter',chapters[0],lambda:(f()['ui']['page'],f()['ui']['chapterRun']))
  tap(*label('返回标题'),'chapter back');assert f()['ui']['page']=='title'
  tap(*label('猫咪夜访'),'enter night hub');assert f()['ui']['page']=='nightHub'
  tap(*label('实时潜入'),'real-time choose cat');q=observe('cat choice open');assert q['ui']['page']=='raidPick'
  cats=[a for a in q['ui']['buttons'] if a['w']==82 and a['h']>=108];assert len(cats)>=2
  checkCard('night cat',cats[1],lambda:f()['ui']['nightChoice'],True);assert f()['ui']['nightChoice']==1
  out['extraCardsProof']=True
  out['pointerEvents']=p.evaluate('qaTouches');assert all(a['trusted'] for a in out['pointerEvents'])
  out['pass']=not out['errors']
 except Exception as e:out.update(error=str(e)[:1500],traceback=traceback.format_exc()[-2300:])
 finally:p.close()
 return out
assert A.log.resolve().parent==D and A.log.suffix=='.jsonl'
with A.log.open('x',encoding='utf-8') as log:
 def emit(x):print(json.dumps(x,ensure_ascii=False),file=log,flush=True)
 emit({'kind':'source','base':meta,'candidate':A.candidate,'screenSHA':sha(source),'hostSHA':sha(newhost),'entrySHA':sha(html.replace(screen,source,1).replace(host,newhost,1)),'probeSHA':sha(probe(source)+HOOK)})
 with sync_playwright() as pw:
  b=pw.chromium.launch(executable_path=str(chrome),args=['--no-sandbox','--disable-dev-shm-usage'])
  try:
   for w in (320,390):
    r=run(b,w);emit(r);print(w,r['pass'],r.get('extraCardsProof'),r.get('error',''),flush=True)
  finally:b.close()
