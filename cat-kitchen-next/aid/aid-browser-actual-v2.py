"""Independent R50 aid priority actual-entry touch comparison.
Original and narrowly composed rules in memory only. Fresh save; game time
advances through regular RAF steps (accelerated virtual clock), no direct
state or rule mutations. Text/numeric evidence only, no image output.
"""
import json,hashlib,subprocess,argparse,traceback
from pathlib import Path
from playwright.sync_api import sync_playwright
cli=argparse.ArgumentParser();cli.add_argument('--width',type=int,choices=[320,390]);cli.add_argument('--variant',choices=['base','candidate','both'],default='both');cli.add_argument('--log-file',required=True,type=Path);args=cli.parse_args()
here=Path(__file__).resolve().parent;root=here.parent;orig=root/'R50-restored-clean';sha=lambda b:hashlib.sha256(b if isinstance(b,bytes) else b.encode()).hexdigest()
raw=(orig/'play.html').read_bytes();rules=(orig/'wechat/rules.js').read_bytes()
assert sha(raw)=='0d5f92738c093e71f282369e6325266796ea01b5f1d0e175ae1df840ab51d722'
assert sha(rules)=='6d8fdd2cbc9d9b25bb2496e10ae575e3ed9600f7a313de6b975abe6cf8b0926b' and raw.count(rules)==1
compose="const f=require('fs'),a=require(process.argv[1]);process.stdout.write(a.applyR50(f.readFileSync(process.argv[2],'utf8'),f.readFileSync(process.argv[3],'utf8')))"
candidate=subprocess.check_output(['node','-e',compose,str(here/'r50-aid-adapter.js'),str(orig/'wechat/rules.js'),str(here/'aid-priority.js')])
assert sha(candidate)=='1df141b57568b8bc01234e3b30d27dcba57f1091c869cf0100bc4cede1d44437';entries={'base':raw,'candidate':raw.replace(rules,candidate,1)}
url='http://aid-r50.invalid/play.html';key='kitchen-room-v1';chrome=root/'R49-browser-test/chrome-headless-shell-linux64/chrome-headless-shell'
# Observations of actual registered buttons, actual labels, and trust bit.
# We do not call a captured action or alter any Rules function/state.
hook=r"""(()=>{
 const p=CanvasRenderingContext2D.prototype,fill=p.fillRect,text=p.fillText,push=Array.prototype.push;
 window.aidFrame={id:0,labels:[],rects:[],active:null};window.aidTouch=[];
 const main=g=>g.canvas===document.querySelector('canvas');
 function coords(g,x,y,w=0,h=0){const m=g.getTransform(),r=g.canvas.getBoundingClientRect(),sx=r.width/g.canvas.width,sy=r.height/g.canvas.height;return {x:r.x+(m.a*x+m.c*y+m.e)*sx,y:r.y+(m.b*x+m.d*y+m.f)*sy,w:Math.abs(m.a*w)*sx,h:Math.abs(m.d*h)*sy}}
 p.fillRect=function(x,y,w,h){if(main(this)&&x===0&&y===0&&w===this.canvas.width&&h===this.canvas.height)aidFrame={id:aidFrame.id+1,labels:[],rects:[],active:null};return fill.call(this,x,y,w,h)};
 p.fillText=function(x,u,v,...rest){if(main(this)){const t=String(x),n=Math.min(this.measureText(t).width,rest[0]??Infinity),l=u+(this.textAlign==='center'?-n/2:['right','end'].includes(this.textAlign)?-n:0),f=parseFloat((this.font.match(/[0-9.]+px/)||['0'])[0]);push.call(aidFrame.labels,{t,...coords(this,l,v,n,f)})}return text.call(this,x,u,v,...rest)};
 Array.prototype.push=function(...a){const q=a[0];if(a.length===1&&q&&typeof q.fn==='function'&&['x','y','w','h'].every(k=>Number.isFinite(q[k]))){
  const c=document.querySelector('canvas');if(c){if(aidFrame.active!==this){aidFrame.active=this;aidFrame.rects=[]}
  push.call(aidFrame.rects,{...coords(c.getContext('2d'),q.x,q.y,q.w,q.h),hasHit:typeof q.hit==='function'});}}return push.apply(this,a)};
 document.addEventListener('pointerup',e=>push.call(aidTouch,{native:e.isTrusted,type:e.pointerType}),true);
})()"""
def run(browser,w,h,variant):
 ctx=browser.new_context(viewport={'width':w,'height':h},device_scale_factor=2,has_touch=True);ctx.add_init_script(hook);ctx.route('**/*',lambda r:r.fulfill(status=200,content_type='text/html;charset=utf-8',body=entries[variant]) if r.request.url==url else r.abort())
 p=ctx.new_page();errors=[];p.on('pageerror',lambda e:errors.append(str(e)));out={'kind':'case','variant':variant,'viewport':[w,h],'steps':[],'touches':0,'injectedState':False}
 try:
  p.goto(url,wait_until='domcontentloaded');p.wait_for_function('Object.values(assets).every(a=>a.naturalWidth)',timeout=15000)
  p.clock.install();p.clock.pause_at(p.evaluate('Date.now()/1000')+.20);p.clock.run_for(70)
  def saved():return p.evaluate("localStorage.getItem('kitchen-room-v1')")
  def state():return json.loads(saved()) if saved() else None
  def frame():return p.evaluate('({id:aidFrame.id,labels:aidFrame.labels,rects:aidFrame.rects})')
  def names():return [x['t'] for x in frame()['labels']]
  def tap(x,y):p.touchscreen.tap(x,y);out['touches']+=1;p.clock.run_for(35)
  def center(q):tap(q['x']+q['w']/2,q['y']+q['h']/2)
  def click(label,exact=True):
   fr=frame();ls=[x for x in fr['labels'] if x['t']==label or not exact and label in x['t']];assert ls,('no actual label',label,names())
   q=ls[-1];x=q['x']+q['w']/2;y=q['y']-q['h']*.3
   hits=[v for v in fr['rects'] if v['x']<=x<v['x']+v['w'] and v['y']<=y<v['y']+v['h']];assert hits,('label outside actual controls',label,q,fr['rects'])
   center(min(hits,key=lambda v:v['w']*v['h']))
  def map_room(i):
   # Actual four world target rectangles registered by the room loop, in index order.
   rs=[q for q in frame()['rects'] if not q['hasHit'] and q['w']>50 and q['h']>65]
   if len(rs)!=4 and '全览' in names():
    click('全览');rs=[q for q in frame()['rects'] if not q['hasHit'] and q['w']>50 and q['h']>65]
   assert len(rs)==4,('room rect count',rs,names());center(rs[i]);return rs[i]
  def qprice(i,j,t):
   return p.evaluate("([i,j,t])=>{const s=JSON.parse(localStorage.getItem('kitchen-room-v1'));return Rules.constructionCost(s.rooms[i],j,t,1)}",[i,j,t])
  def note(tag,extra={}):
   s=state();out['steps'].append({'tag':tag,'rawSHA':sha(saved()) if saved() else None,'t':s['t'] if s else None,'state':s,'labels':names(),**extra})
  assert saved() is None and '开始守灶' in names();click('开始守灶');click('经典守房');assert '标准' in names() and '选房入座' in names();click('选房入座');assert state()['status']=='seat' and not state().get('trail') and state()['map']==0 and not state().get('challenge')
  selected=map_room(0)
  for _ in range(50):
   if state()['status']=='live':break
   p.clock.fast_forward(100)
  assert state()['status']=='live' and state()['player']==0 and state()['map']==0 and state()['t']==0
  p.clock.run_for(60);s=state();assert s['rooms'][0]['food']==50 and s['rooms'][1]['food']==50 and not any(s['rooms'][1]['slots'])
  note('fresh classic standard actual room0 seat',{'roomTarget':selected})
  click('总图');helperTarget=map_room(1);assert any('援建 · 香草厨房' in x for x in names())
  cells=[v for v in frame()['rects'] if v['hasHit']];assert len(cells)==len(s['rooms'][1]['slots']),('actual slot targets',cells,names());center(cells[0]);assert any('空地 1' in x or '空地1' in x for x in names())
  if not any('分类 · 生产' in x for x in names()):
   click('分类 ·',False);click('生产')
  for _ in range(9):
   if '香草苗床' in names():break
   click('下一页',False)
  assert '香草苗床' in names() and any('己粮 22' in x for x in names())
  pre=state();assert pre['t']==0 and pre['rooms'][0]['food']==50 and pre['rooms'][1]['food']==50 and pre['rooms'][1]['slots'][0] is None
  price=qprice(1,0,'garden');assert price==22;note('actual R50 direct card, owner pays',{'quote':price,'helperTarget':helperTarget,'slot0Target':cells[0]});click('香草苗床')
  post=state();assert post['t']==0 and post['rooms'][0]['food']==28 and post['rooms'][1]['food']==50 and post['rooms'][1]['slots'][0]=={'type':'garden','level':1},post
  note('actual direct purchase committed garden',{'payerDebit':pre['rooms'][0]['food']-post['rooms'][0]['food'],'helperDebit':pre['rooms'][1]['food']-post['rooms'][1]['food']})
  # No other gameplay touch or stored-state write. Observe before/after the real 10s teammate cadence.
  for goal in [9,10]:
   for _ in range(130):
    if state()['t']>=goal:break
    p.clock.fast_forward(100)
   s=state();assert s['t']==goal,(goal,s['t']);note('natural rule beat t'+str(goal),{'actualSlots':s['rooms'][1]['slots'],'helperFood':s['rooms'][1]['food'],'ownFood':s['rooms'][0]['food'],'quoteBasic':qprice(1,1,'spray'),'quotePower':qprice(1,1,'power')})
   if goal==9:assert s['rooms'][1]['slots'][1] is None
  end=state();want='power' if variant=='base' else 'spray';assert end['rooms'][1]['slots'][1]['type']==want,end['rooms'][1]['slots'];assert end['rooms'][1]['slots'][0]['type']=='garden' and end['player']==0 and end['status']=='live'
  touches=p.evaluate('aidTouch.filter(x=>x.native&&x.type==="touch").length');assert touches==out['touches'] and not errors
  out.update(completed=True,passed=True,actualNewFacility=want,actualNewFacilityPrice=qprice(1,1,want),trustedTouches=touches,pageErrors=errors)
 except Exception as e:
  out.update(completed=False,passed=False,error=str(e)[:1700],traceback=traceback.format_exc()[-2000:],pageErrors=errors)
  try:out['lastFrame']=frame();out['lastState']=state();out['trustedTouches']=p.evaluate('aidTouch.filter(x=>x.native&&x.type==="touch").length')
  except Exception:pass
 finally:ctx.close()
 return out
with args.log_file.open('x',encoding='utf8') as f:
 def emit(v):f.write(json.dumps(v,ensure_ascii=False)+'\n');f.flush();print(json.dumps({k:x for k,x in v.items() if k not in ['steps','lastFrame','lastState','traceback']},ensure_ascii=False)[:1800],flush=True)
 emit({'kind':'metadata','rulesSHA':{'base':sha(rules),'candidate':sha(candidate)},'entrySHA':{k:sha(v) for k,v in entries.items()},'policySHA':sha((here/'aid-priority.js').read_bytes()),'adapterSHA':sha((here/'r50-aid-adapter.js').read_bytes()),'method':'Native Chromium touchscreen original R50 exact in-memory entry, only candidate rules composed by adapter; fresh state, no state injection or Rules rewrite. Virtual RAF advances normal game ticks; text only.'})
 with sync_playwright() as pw:
  b=pw.chromium.launch(executable_path=str(chrome),args=['--no-sandbox','--disable-gpu-shader-disk-cache','--disable-cache','--disk-cache-size=1','--media-cache-size=1'])
  try:
   for w,h in [(320,568),(390,844)]:
    if not args.width or args.width==w:
     for v in ['base','candidate'] if args.variant=='both' else [args.variant]:emit(run(b,w,h,v))
  finally:b.close()
