"""Actual portable CLI/loopback entry and essential rollback verification.
No persistent assembled page, screenshot, original-resource or saved-state export.
Playback is a local browser check, not a device/performance certification.
"""
from pathlib import Path
import argparse,hashlib,json,runpy,subprocess,sys,urllib.request
from playwright.sync_api import sync_playwright
P=argparse.ArgumentParser()
P.add_argument('--checkout',type=Path,default=Path(__file__).resolve().parents[1])
P.add_argument('--base',type=Path,default=Path('R50-restored-clean'))
P.add_argument('--r50-zip',type=Path,default=Path('R50-libcheck/kitchen-R50.zip'))
P.add_argument('--browser',type=Path,default=Path('R49-browser-test/chrome-headless-shell-linux64/chrome-headless-shell'))
P.add_argument('--port',type=int,default=8782)
A=P.parse_args();C=A.checkout.resolve();launch=C/'tools/launch-local.py'
L=runpy.run_path(str(launch));assert L['STAGE_ALIASES']=={'playtest-20261204':'11gdrpmfrwhetmtavr'}
cmd=[sys.executable,'-X','utf8',str(launch),'--r50-zip',str(A.r50_zip.resolve()),'--base',str(A.base.resolve())]
def check(report,stage):
 expected={**L['COMMON'],**L['EXPECTED'][stage]}
 assert all(report[k]==v for k,v in expected.items()) and report['originalMediaIdentical']==45 and report['stage']==stage
 return {**report}
URL='http://127.0.0.1:'+str(A.port)+'/'
proc=subprocess.Popen(cmd+['--stage','playtest-20261204','--port',str(A.port),'--serve'],stdout=subprocess.PIPE,stderr=subprocess.PIPE,text=True,encoding='utf-8')
HOOK=r"""(()=>{const C=CanvasRenderingContext2D.prototype,old=C.fillText;window.entryLabels={};window.entryTouch=null;
 C.fillText=function(t,x,y,...a){if(this.canvas===document.querySelector('canvas')){
  const m=this.getTransform(),r=this.canvas.getBoundingClientRect(),k=r.width/this.canvas.width,ky=r.height/this.canvas.height;
  entryLabels[String(t)]={x:r.x+(m.a*x+m.c*(y-5)+m.e)*k,y:r.y+(m.b*x+m.d*(y-5)+m.f)*ky};
 }return old.call(this,t,x,y,...a)};
 document.addEventListener('pointerup',e=>{if(e.isTrusted)entryTouch={trusted:e.isTrusted,type:e.pointerType}},true);
})()"""
try:
 lines=[]
 for line in proc.stdout:
  if line.startswith('Local H5:'):break
  lines.append(line)
 else:raise AssertionError('Local entry did not listen: '+proc.stderr.read()[:600])
 alias=check(json.loads(''.join(lines)),L['STAGE_ALIASES']['playtest-20261204'])
 assert alias['requestedStage']=='playtest-20261204'
 with urllib.request.urlopen(urllib.request.Request(URL,method='HEAD'),timeout=10) as response:
  assert response.status==200 and int(response.headers['Content-Length'])==alias['entryBytes']
 with sync_playwright() as pw:
  br=pw.chromium.launch(executable_path=str(A.browser.resolve()),args=['--no-sandbox','--disable-gpu-shader-disk-cache','--disable-cache'])
  try:
   p=br.new_page(viewport={'width':390,'height':844},device_scale_factor=2,is_mobile=True,has_touch=True)
   errors=[];p.on('pageerror',lambda e:errors.append(str(e)));p.add_init_script(HOOK)
   resp=p.goto(URL,wait_until='load');assert resp.status==200
   p.wait_for_function("Object.keys(assets).length===36&&Object.values(assets).every(a=>a.naturalWidth)&&entryLabels['开始守灶']&&entryLabels['别让猫进厨房']",timeout=35000)
   facts=p.evaluate("({canvas:[document.querySelector('canvas').width,document.querySelector('canvas').height],dpr:devicePixelRatio,images:Object.keys(assets).length,title:!!entryLabels['别让猫进厨房']})")
   assert facts=={'canvas':[780,1688],'dpr':2,'images':36,'title':True}
   t=p.evaluate("entryLabels['开始守灶']");p.touchscreen.tap(t['x'],t['y'])
   p.wait_for_function("entryLabels['新手']&&entryLabels['标准']&&entryTouch?.trusted&&entryTouch.type==='touch'",timeout=15000)
   assert not errors
   facts.update(HTTP=200,touch=p.evaluate('entryTouch'),difficulty=True,pageErrors=errors)
   print('ALIAS_ENTRY',json.dumps({'report':alias,'browser':facts},ensure_ascii=False),flush=True)
  finally:br.close()
finally:
 proc.terminate()
 try:proc.wait(timeout=10)
 except subprocess.TimeoutExpired:proc.kill();proc.wait()
# Essential actual rollback entries; no change to old EXPECTED/dispatch table.
for name,args,stage in [('canonical',['--stage','11gdrpmfrwhetmtavr'],'11gdrpmfrwhetmtavr'),('previous',['--stage','11gdrpmfrwhetmtav'],'11gdrpmfrwhetmtav'),('default',[],'11'),('stable',['--stage','10'],'10')]:
 report=check(json.loads(subprocess.check_output(cmd+args,text=True,encoding='utf-8')),stage)
 assert 'requestedStage' not in report
 if name=='canonical':assert {k:v for k,v in alias.items() if k!='requestedStage'}==report
 print('ROLLBACK',name,json.dumps(report,ensure_ascii=False),flush=True)
print('PLAYTEST_ENTRY_COMPLETE',hashlib.sha256(launch.read_bytes()).hexdigest(),flush=True)
