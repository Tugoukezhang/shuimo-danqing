"""Renderer smoke test for these new Canvas paths only. Not compositor/device FPS.
Same local setup as audit.py. One interleaved pair per size. Numeric output only.
"""
from pathlib import Path
import sys,hashlib,runpy,math
from playwright.sync_api import sync_playwright
sys.dont_write_bytecode=True
D=Path(__file__).resolve().parents[1];B=Path('R50-restored-clean').resolve()
L=runpy.run_path(str(D/'tools/launch-local.py'))
L['validate'](Path('R50-libcheck/kitchen-R50.zip'),B)
prior='11gdrpmfrwhetmtavr';next_stage='studio-20261212'
base,meta,old=runpy.run_path(str(D/'settlement-audit/assemble-chapter-reward.py'))['build_sources'](B,D,D/'settlement-audit')
new=runpy.run_path(str(D/'studio/assemble.py'))['restyle'](old['screen'],D/'studio')
browser=Path('R49-browser-test/chrome-headless-shell-linux64/chrome-headless-shell').resolve()
url='http://kitchen-smoke.invalid/'
def measure(br,w,h,stage):
 renderer=new if stage==next_stage else old['screen']
 entry=base.replace(old['screen'],renderer,1)
 assert hashlib.sha256(entry.encode()).hexdigest()==L['EXPECTED'][stage]['entrySHA256']
 assert L['MEDIA'].findall(entry)==L['MEDIA'].findall(base)
 start=' function draw(now){';end='g.restore();env.frame(draw);'
 assert renderer.count(start)==renderer.count(end)==1
 inst=renderer.replace(start,start+'const drawStart=performance.now();')
 inst=inst.replace(end,"""g.restore();
  if(window.studioSamples?.length<56)studioSamples.push([drawStart,performance.now()-drawStart]);
  window.liveDraw={name:page,H:viewH,targets:buttons,t:s.t,player:s.player,view:s.map};
  env.frame(draw);""")
 pg=br.new_page(viewport={'width':w,'height':h},device_scale_factor=2,has_touch=True,is_mobile=True)
 errors=[];pg.on('pageerror',lambda e:errors.append(str(e)))
 pg.route('**/*',lambda r:r.fulfill(status=200,content_type='text/html;charset=utf-8',body=entry.replace(renderer,inst,1)) if r.request.url==url else r.abort())
 pg.goto(url,wait_until='domcontentloaded')
 pg.wait_for_function("window.liveDraw?.name==='title'&&Object.keys(assets).length===36&&Object.values(assets).every(x=>x.naturalWidth)")
 def sample(view):
  pg.evaluate('window.studioSamples=[]')
  pg.wait_for_function('studioSamples.length===56')
  f=pg.evaluate('studioSamples')[7:]
  assert pg.evaluate('liveDraw.name')==view
  dt=[b[0]-a[0] for a,b in zip(f,f[1:])];cpu=[v[1] for v in f[1:]]
  def p(ar,x):return round(sorted(ar)[math.ceil(len(ar)*x)-1],2)
  print(w,'new' if stage==next_stage else 'old',view,'interval p50 p95 max >50',p(dt,.5),p(dt,.95),p(dt,1),sum(v>50 for v in dt),'draw-p50 p95',p(cpu,.5),p(cpu,.95),'t',pg.evaluate('liveDraw.t'),flush=True)
 sample('title')
 z=min(w/360,h/640);H=h/z
 def tap(x,y,view):
  pg.touchscreen.tap((w-360*z)/2+x*z,y*z)
  pg.wait_for_function('n=>liveDraw.name===n',arg=view)
 tap(180,H-181,'prepare');tap(212,H-53,'mapSelect')
 rooms=pg.evaluate('liveDraw.targets.filter(b=>!b.hit&&b.w>60&&b.h>70).map(b=>[b.x+b.w/2,b.y+b.h/2])')
 assert len(rooms)==4
 tap(*rooms[3],'workshop')
 assert pg.evaluate('liveDraw.view===0&&liveDraw.player===3')
 sample('workshop')
 assert not errors,errors
 pg.close()
with sync_playwright() as pw:
 br=pw.chromium.launch(executable_path=str(browser),args=['--no-sandbox','--disable-gpu-shader-disk-cache','--disable-cache'])
 for w,h,order in [(320,568,[prior,next_stage]),(390,844,[next_stage,prior])]:
  for stage in order:measure(br,w,h,stage)
 br.close()
