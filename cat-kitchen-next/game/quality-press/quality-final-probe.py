"""Exact Stage3 quality preference and card-hold numeric native H5 proof.
No screenshots, pixel readback, audio or asset writes."""
from pathlib import Path
import argparse,hashlib,json,re,runpy,traceback
from playwright.sync_api import sync_playwright
P=argparse.ArgumentParser();P.add_argument('--log',required=True,type=Path);A=P.parse_args();A.candidate=True
D=Path(__file__).resolve().parent;ROOT=D.parent.parent.parent;R=ROOT/'R50-restored-clean';C=ROOT/'kitchen-next-20261203/restore-git-ui-8f2ad82';GAME=D.parent
sha=lambda x:hashlib.sha256(x.encode() if isinstance(x,str) else x).hexdigest()
html,meta,blocks=runpy.run_path(str(GAME/'assemble-game.py'))['build_sources'](R,C,GAME)
expected={'screenSHA256':'7cee8b97974abf0dd0cbe8860ad717c090483c688ba29a4fd380e1e0feacd3bd','rulesSHA256':'7537a8f6e987cffa7710d91b419e00c2a67ee67d83ffef019a06b5672eff7de9','entrySHA256':'8b90c281626eb13c356b8fe900c8aec272e1e6a45588e47420518321fcd1f639','hostSHA256':'70d902fdb745b0a5f9c6cdb092fca52fe9e0f4ef49479030eb92c3bcef203fe8','nativeSHA256':'85e25247a37aec1f8192cada95454fbfa60b1cf58ac8bcedd0dd4c235812e881'}
assert all(meta[k]==v for k,v in expected.items()),meta
assert meta['embeddedMediaChecked']==45 and not meta['savedMedia']
screen=blocks['screen'];host=blocks['host'];source=screen;newhost=host
assert sha(html)==expected['entrySHA256'] and sha(screen)==expected['screenSHA256'] and sha(blocks['rules'])==expected['rulesSHA256'] and sha(host)==expected['hostSHA256'] and sha(blocks['native'])==expected['nativeSHA256']
def probe(src):
 def edit(a,b):
  nonlocal src
  assert src.count(a)==1,a[:100]
  src=src.replace(a,b,1)
 mark="panel(x+2,y+2,w-4,h-4,'rgba(238,222,163,.24)',5);return true;"
 edit(mark,"panel(x+2,y+2,w-4,h-4,'rgba(238,222,163,.24)',5);qaPress.shades.push({x,y,w,h});return true;")
 edit("g.restore();env.frame(draw);","qaPress.ui={page,nightChoice:nightChoice46,viewH,pageOffset,player:s.player,t:s.t,status:s.status,outfit:s.record.outfit||0,record:s.record,phase,clock,state:s,gesture:gesture?{x:gesture.x,y:gesture.y,lastX:gesture.lastX,lastY:gesture.lastY,dragged:gesture.dragged,page:gesture.page,press:gesture.press?{rect:[gesture.press.target.x,gesture.press.target.y,gesture.press.target.w,gesture.press.target.h]}:null}:null,buttons:buttons.map(b=>({x:b.x,y:b.y,w:b.w,h:b.h,custom:!!b.hit})),canvas:[canvas.width,canvas.height]};g.restore();env.frame(draw);")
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
  q=observe('default high fresh');assert q['ui']['page']=='title' and q['backing']==[round(q['cssCanvas']['width']*2),round(q['cssCanvas']['height']*2)]
  assert '清晰画质' in [v['t'] for v in q['labels']]
  out['pointerEvents']=[]
  if w==320:
   glyph=label('衣橱');event('touchStart',glyph);held('wardrobe glyph hold',glyph,True);event('touchEnd');assert f()['ui']['page']=='wardrobe'
   q=observe('wardrobe open');slots=[a for a in q['ui']['buttons'] if a['w']==110 and a['y']>=237];assert len(slots)==9
   card=slots[1];center=(card['x']+card['w']/2,card['y']+card['h']/2);old=q['ui']['outfit']
   event('touchStart',center);held('wardrobe hold',center,True);event('touchCancel');q=observe('card cancelled');assert q['ui']['outfit']==old and not q['shades']
   border=(card['x']+.8,center[1]);outside=(card['x']-2.5,center[1])
   event('touchStart',border);held('card edge hold',border,True);event('touchMove',outside);q=observe('card short drift');assert q['ui']['gesture'] and not q['ui']['gesture']['dragged'] and not q['shades'];event('touchEnd');assert f()['ui']['outfit']==old
   tap(*label('返回大厅'),'wardrobe back');assert f()['ui']['page']=='title'
   q=observe('before quality choice');stateHash=q['stateSHA'];high=q['backing'];css=q['cssCanvas']
   tap(*label('清晰画质'),'choose low');q=observe('low resolution');assert '低分辨画质' in [a['t'] for a in q['labels']]
   assert q['backing']==[round(css['width']*1.25),round(css['height']*1.25)] and q['cssCanvas']==css and q['prefs']=='low' and q['stateSHA']==stateHash
   out['pointerEvents']+=p.evaluate('qaTouches')
   p.reload(wait_until='load');p.wait_for_function("Object.values(assets).every(a=>a.naturalWidth)");p.clock.run_for(50)
   q=observe('reload retained low');assert q['backing']==[round(css['width']*1.25),round(css['height']*1.25)] and q['prefs']=='low' and q['stateSHA']==stateHash
   tap(*label('低分辨画质'),'restore high');q=observe('restored high');assert q['backing']==high and q['prefs']=='high' and q['stateSHA']==stateHash and q['cssCanvas']==css
   out['qualityProof']=True;out['holdProof']=True
  else:
   tap(*label('猫咪夜访'),'enter night hub');assert f()['ui']['page']=='nightHub'
   tap(*label('实时潜入'),'real-time choose cat');q=observe('cat choice open');assert q['ui']['page']=='raidPick'
   cats=[a for a in q['ui']['buttons'] if a['w']==82 and a['h']>=108];assert len(cats)>=2
   card=cats[1];center=(card['x']+card['w']/2,card['y']+card['h']/2);old=q['ui']['nightChoice']
   event('touchStart',center);held('night cat hold',center,True);event('touchCancel');q=observe('night cat cancelled');assert q['ui']['nightChoice']==old and not q['shades']
   border=(card['x']+.8,center[1]);outside=(card['x']-2.5,center[1])
   event('touchStart',border);held('night cat edge hold',border,True);event('touchMove',outside);q=observe('night cat short drift');assert q['ui']['gesture'] and not q['ui']['gesture']['dragged'] and not q['shades'];event('touchEnd');assert f()['ui']['nightChoice']==old
   event('touchStart',center);held('actual night selection hold',center,True);event('touchEnd');q=observe('actual cat selected');assert q['ui']['nightChoice']==1 and not q['shades']
   out['holdProof']=True
  out['pointerEvents']+=p.evaluate('qaTouches');assert all(a['trusted'] for a in out['pointerEvents'])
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
    r=run(b,w);emit(r);print(w,r['pass'],r.get('holdProof'),r.get('qualityProof'),r.get('error',''),flush=True)
  finally:b.close()
