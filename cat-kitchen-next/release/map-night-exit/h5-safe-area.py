"""Actual Chromium CDP emulated safe-area, number-only; no image output."""
from pathlib import Path
import runpy,hashlib,json,argparse,traceback
from playwright.sync_api import sync_playwright
D=Path(__file__).resolve().parent;ROOT=D.parents[2];K=ROOT/'kitchen-next-20261203';G=K/'restore-git-game-22c99c9';P=argparse.ArgumentParser();P.add_argument('--log',type=Path,required=True);P.add_argument('--candidate',action='store_true');A=P.parse_args()
html,m,c=runpy.run_path(str(G/'assemble-game.py'))['build_sources'](ROOT/'R50-restored-clean',K/'restore-git-ui-8f2ad82',G);assert m['entrySHA256']=='8b90c281626eb13c356b8fe900c8aec272e1e6a45588e47420518321fcd1f639'
if A.candidate:
 old=c['host'];new=runpy.run_path(str(D/'r50-h5-safe-area-bridge.py'))['adapt_host'](old,(D/'h5-safe-area.js').read_text());assert html.count(old)==1;html=html.replace(old,new,1)
entry=hashlib.sha256(html.encode()).hexdigest();html=html.encode();url='http://safe-area.invalid/play.html'
HOOK="""(()=>{window.safeLabels=[];window.safeTouches=[];const p=CanvasRenderingContext2D.prototype,f=p.fillText,r=p.fillRect;const main=g=>g.canvas===document.querySelector('canvas');p.fillRect=function(x,y,w,h){if(main(this)&&x===0&&y===0&&w===this.canvas.width&&h===this.canvas.height)safeLabels=[];return r.call(this,x,y,w,h)};p.fillText=function(t,x,y,...a){if(main(this)){const m=this.getTransform();const k=360/this.canvas.width;safeLabels.push({t:String(t),x:(x*m.a+y*m.c+m.e)*k,y:(x*m.b+y*m.d+m.f)*k})}return f.call(this,t,x,y,...a)};document.addEventListener('pointerup',e=>safeTouches.push({trusted:e.isTrusted,kind:e.pointerType,clientX:e.clientX,clientY:e.clientY}),true);})();"""
MEASURE="""()=>{let d=document.querySelector('#safe-probe');if(!d){d=document.createElement('div');d.id='safe-probe';d.style.cssText='position:fixed;visibility:hidden;pointer-events:none;padding:env(safe-area-inset-top,0px) env(safe-area-inset-right,0px) env(safe-area-inset-bottom,0px) env(safe-area-inset-left,0px)';document.body.appendChild(d)}const s=getComputedStyle(d),c=document.querySelector('canvas'),b=c.getBoundingClientRect(),bb=document.body.getBoundingClientRect();return {meta:document.querySelector('meta[name=viewport]').content,env:[s.paddingTop,s.paddingRight,s.paddingBottom,s.paddingLeft].map(parseFloat),canvas:[b.x,b.y,b.width,b.height],backing:[c.width,c.height],body:[bb.x,bb.y,bb.width,bb.height],viewport:[innerWidth,innerHeight],visual:[visualViewport.width,visualViewport.height],dpr:devicePixelRatio,labels:safeLabels.map(a=>a.t)}}"""
res={'entrySHA':entry,'baseline':m['entrySHA256'],'candidate':A.candidate,'cases':[]}
with sync_playwright() as pw:
 browser=pw.chromium.launch(executable_path=str(ROOT/'R49-browser-test/chrome-headless-shell-linux64/chrome-headless-shell'),args=['--no-sandbox','--disable-dev-shm-usage','--disable-gpu-shader-disk-cache','--disable-cache','--disk-cache-size=1','--media-cache-size=1'])
 for w,h in [(320,568),(390,844)]:
  for insets in [(0,0,0,0),(44,4,34,4),(74,12,48,12)]:
   p=browser.new_page(viewport={'width':w,'height':h},device_scale_factor=2,is_mobile=True,has_touch=True);sess=p.context.new_cdp_session(p);case={'width':w,'height':h,'requested':insets,'errors':[]};res['cases'].append(case)
   p.route('**/*',lambda r:r.fulfill(status=200,content_type='text/html;charset=utf-8',body=html) if r.request.url==url else r.abort());p.add_init_script(HOOK);p.on('pageerror',lambda e:case['errors'].append(str(e)))
   try:
    sess.send('Emulation.setSafeAreaInsetsOverride',{'insets':dict(zip(('top','right','bottom','left'),insets))});case['overrideAccepted']=True
   except Exception as e:case['overrideAccepted']=False;case['overrideError']=str(e)[:400]
   try:
    p.goto(url,wait_until='load');p.wait_for_function("Object.values(assets).every(a=>a.naturalWidth)&&safeLabels.some(a=>a.t==='猫咪夜访')",timeout=20000);case['before']=p.evaluate(MEASURE)
    act=p.evaluate("safeLabels.filter(a=>a.t==='猫咪夜访').at(-1)");b=case['before']['canvas'];x=b[0]+act['x']*b[2]/360;y=b[1]+(act['y']-4)*b[2]/360;p.touchscreen.tap(x,y);p.wait_for_function("safeLabels.some(a=>a.t==='实时潜入')",timeout=5000);case['after']=p.evaluate(MEASURE);case['touch']=p.evaluate('safeTouches.at(-1)');case['pass']=case['touch']['trusted'] and case['touch']['kind']=='touch'
   except Exception as e:case['pass']=False;case['error']=str(e)[:350]
   finally:p.close()
   print(w,insets,case.get('overrideAccepted'),case.get('before',{}).get('env'),case.get('before',{}).get('canvas'),case.get('pass'),case.get('overrideError',''),flush=True)
 browser.close()
assert A.log.resolve().parent==D
with A.log.open('x') as f:json.dump(res,f,ensure_ascii=False)
