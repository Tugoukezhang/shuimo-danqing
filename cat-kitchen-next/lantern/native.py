"""Short native rAF smoke check. Records JS callback spacing, never physical display FPS."""
from pathlib import Path
import math,sys
from playwright.sync_api import sync_playwright
src=Path(sys.argv[1] if len(sys.argv)>1 else Path(__file__).with_name("index.html")).resolve().as_uri()
exe=Path(sys.argv[2] if len(sys.argv)>2 else 'R49-browser-test/chrome-headless-shell-linux64/chrome-headless-shell').resolve()
def test(b,w,h):
 c=b.new_context(viewport={'width':w,'height':h},device_scale_factor=2,has_touch=True,is_mobile=True,offline=True)
 p=c.new_page();e=[];requests=[]
 p.on('pageerror',lambda v:e.append(str(v)))
 p.on('request',lambda v:requests.append(v.url) if v.url.startswith(('http://','https://')) else None)
 p.goto(src)
 def tap(*names):
  for name in names:p.locator('#btn-'+name).tap(timeout=3000)
 def measure(label):
  arr=p.evaluate("""()=>new Promise(resolve=>{const data=[];function cb(t){data.push(performance.now());if(data.length<56)requestAnimationFrame(cb);else resolve(data.slice(7))}requestAnimationFrame(cb)})""")
  ts=sorted([round(y-x,2) for x,y in zip(arr,arr[1:])])
  print(w,label,'interval p50/p95/max',ts[23],ts[45],ts[-1],'>33.3',sum(i>33.3 for i in ts),'>50',sum(i>50 for i in ts),flush=True)
 measure('title')
 tap('start','choose','room1','tile6','offer0','commit')
 measure('battle')
 tap('pause','sound','leave')
 p.reload()
 assert p.locator('#btn-sound').get_attribute('aria-label')=='开启声音'
 assert p.locator('#btn-start').get_attribute('aria-label')=='继续守厨房'
 tap('start','tile6','close','pause','leave')
 # Corrupt only the most recent record in the isolated test profile.
 p.evaluate("""()=>{const names=[0,1].map(i=>'lantern.portable.v2'+i);
 const bad=names.sort((a,b)=>JSON.parse(localStorage[b]).n-JSON.parse(localStorage[a]).n)[0];localStorage.setItem(bad,'{')}""")
 p.reload()
 assert p.locator('#btn-start').get_attribute('aria-label')=='继续守厨房'
 tap('start','pause','leave')
 assert not e and not requests,(e,requests)
 print(w,'native resume, mute, fallback OK',flush=True)
 c.close()
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=str(exe),args=['--no-sandbox','--disable-cache'])
 for w,h in ((320,568),(390,844)):test(b,w,h)
 b.close()
