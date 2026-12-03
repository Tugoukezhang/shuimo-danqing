"""Exact Stage6 canvas defense source/body/impact numeric observations.
Controlled initial fixture only, actual title Continue touch and real beat.
No image output, readback, media writes or post-entry state injection."""
from pathlib import Path
import argparse,hashlib,json,runpy,sys,traceback,math
sys.dont_write_bytecode=True
from playwright.sync_api import sync_playwright
P=argparse.ArgumentParser();P.add_argument('--log',type=Path,required=True);P.add_argument('--width',type=int,choices=[320,390]);P.add_argument('--density',type=int,choices=[6,12]);P.add_argument('--candidate',action='store_true');o=P.parse_args()
D=Path(__file__).resolve().parent;ROOT=D.parents[2];N=D.parents[1];R=N/'restore-git-release-fbe67f5';BASE=ROOT/'R50-restored-clean';C=N/'restore-git-ui-8f2ad82';G=N/'restore-git-game-22c99c9';sha=lambda x:hashlib.sha256(x.encode() if isinstance(x,str) else x).hexdigest()
expected={'screenSHA256':'1518d9c41f9eac01e6410f8005646763339bb8b3855efa4bd4eb5b903c5b9fea','rulesSHA256':'7537a8f6e987cffa7710d91b419e00c2a67ee67d83ffef019a06b5672eff7de9','entrySHA256':'be7598500358c230dc8313f8b62c15c7e8abe70ce87926c661ce871c7442b9b8','hostSHA256':'4fce83a029913d0f824338d9fc5f769b606e49121b5670a50560d56d1aea41b2','nativeSHA256':'ed54f25576af07ec35a46275db41c72c14101bba7efe4b987411aaa5c14e7fa9'}
html,meta,out=runpy.run_path(str(R/'assemble-release.py'))['build_sources'](BASE,C,R,game=G);assert all(meta[k]==v for k,v in expected.items()),meta
screen=out['screen'];original=screen
if o.candidate:
 screen=runpy.run_path(str(D/'shot-contact-bridge.py'))['adapt_screen'](screen,(D/'shot-contact.js').read_text());html=html.replace(original,screen,1);original=screen
actual_screen=sha(screen);actual_entry=sha(html)
def rep(a,b):
 global screen
 assert screen.count(a)==1,('probe anchor',a[:90]);screen=screen.replace(a,b,1)
# Keep actor identity, actual numeric drawing transform, and exact callback.
rep('dodge,fog:!!c.fog,contactLead});','dodge,fog:!!c.fog,contactLead,qaShotActor:c});') if not o.candidate else None
anchor="  if(['蒸汽猫','雪团猫','海绵猫','穿堂猫'].includes(kind)){g.shadowColor="
rep(anchor,"  if(motion.qaShotActor||motion.shotActor){const a=motion.qaShotActor||motion.shotActor;qaShotFrame.bodies.push({id:qaShotId.get(a),kind,pose,rect:qaShotMatrix(g,-size/2,-size*.96,size/2,0),anchor:qaShotPoint(g,0,-size*.38),alpha:g.globalAlpha,shotReceipt:!!motion.shotReceipt});}\n"+anchor)
anchor='  // The spray icon includes a painted jet.'
rep(anchor,"  if(key.startsWith('def'))qaShotFrame.guns.push({key,type,anchor:qaShotPoint(g,native*size*.19,-size*.16)});\n"+anchor)
anchor='   if(t<=1)projectile(start.x+(b.x-start.x)*t,start.y+(b.y-start.y)*t,b.x-start.x,b.y-start.y,f.ice,scale);'
rep(anchor,"   qaShotFrame.flights.push({actor:qaShotId.get(f.actor),room:f.room,slot:f.slot,miss:f.miss,ice:f.ice,frozen:f.frozen,elapsed,t,start,b,actualEffect:t>1,receipt:!!f.receipt,actualSource:f.actualSource??null});\n"+anchor)
anchor="g.translate(0,pageOffset);g.fillStyle='#f3eddf';g.fillRect(0,0,360,viewH);"
rep(anchor,anchor+"qaShotFrame={bodies:[],guns:[],flights:[],labels:[]};qaShotBase=g.getTransform().inverse();")
rep('g.restore();env.frame(draw);','window.qaShotFrame.ui={page,clock,state:JSON.parse(JSON.stringify(s))};g.restore();env.frame(draw);')
html=html.replace(original,screen,1)
HOOK=r"""(()=>{window.qaShotFrame={labels:[],bodies:[],guns:[],flights:[]};window.qaShotId=new WeakMap();window.qaShotBase=null;window.qaShotRecord=null;window.qaShotPoint=(g,x,y)=>{const m=qaShotBase.multiply(g.getTransform()),p=new DOMPoint(x,y).matrixTransform(m);return {x:p.x,y:p.y}};window.qaShotMatrix=(g,l,t,r,b)=>[qaShotPoint(g,l,t),qaShotPoint(g,r,t),qaShotPoint(g,l,b),qaShotPoint(g,r,b)];const C=CanvasRenderingContext2D.prototype,T=C.fillText,main=g=>g.canvas===document.querySelector('canvas');C.fillText=function(t,x,y,...args){if(main(this)&&qaShotBase){const m=this.getTransform(),k=360/this.canvas.width,px=(m.a*x+m.c*y+m.e)*k,py=(m.b*x+m.d*y+m.f)*k,w=Math.min(this.measureText(String(t)).width,args[0]??Infinity)*Math.abs(m.a)*k;qaShotFrame.labels.push({t:String(t),x:px+(this.textAlign==='center'?0:['right','end'].includes(this.textAlign)?-w/2:w/2),y:py});}return T.call(this,t,x,y,...args)};window.qaShotTouch=[];document.addEventListener('pointerup',e=>qaShotTouch.push({trusted:e.isTrusted,type:e.pointerType}),true)})()"""
RECORD=r"""(()=>{const old=Rules.second;Rules.second=function(s,visual){window.qaShotId=new WeakMap(s.cats.map((a,i)=>[a,i]));const records=[];const cb=e=>visual?.(e);Object.assign(cb,visual);cb.shotResultMeta=(a,e,d)=>{records.push({actor:qaShotId.get(a),kind:a.kind,detail:d});visual?.shotResultMeta?.(a,e,d);};const value=old(s,cb);window.qaShotRecord={records,after:JSON.parse(JSON.stringify(s))};return value;}})()"""
fixtures=json.loads((D/'fixtures-v1.json').read_text())['fixtures'];URL='http://stage7-shot-contact.invalid/play.html';CHROME=ROOT/'R49-browser-test/chrome-headless-shell-linux64/chrome-headless-shell'
def run(br,w,h,fixture):
 ctx=br.new_context(viewport={'width':w,'height':h},device_scale_factor=2,has_touch=True);ctx.route('**/*',lambda r:r.fulfill(status=200,content_type='text/html;charset=utf-8',body=html) if r.request.url==URL else r.abort());ctx.add_init_script(HOOK);ctx.add_init_script('localStorage.setItem("kitchen-room-v1",'+json.dumps(json.dumps(fixture['initial'],ensure_ascii=False))+')')
 pg=ctx.new_page();err=[];pg.on('pageerror',lambda e:err.append(str(e)));res={'viewport':[w,h],'density':fixture['count'],'controlledInitialOnly':True,'candidate':o.candidate,'errors':err,'frames':[],'pass':False}
 try:
  pg.goto(URL,wait_until='domcontentloaded');pg.wait_for_function('Object.values(assets).every(v=>v.naturalWidth)',timeout=25000);pg.clock.install();pg.clock.pause_at(pg.evaluate('Date.now()/1000')+.25);pg.clock.run_for(70);pg.evaluate(RECORD)
  def frame():return pg.evaluate('qaShotFrame')
  def tick(ms):pg.clock.run_for(ms)
  labels=frame()['labels'];p=[x for x in labels if x['t']=='继续守厨房'][-1];box=pg.locator('canvas').bounding_box();k=box['width']/360;pg.touchscreen.tap(box['x']+p['x']*k,box['y']+(p['y']-4)*k);tick(40)
  assert pg.evaluate('qaShotTouch.at(-1)')=={'trusted':True,'type':'touch'};res['trustedTouch']=True
  assert frame()['ui']['page']=='workshop'
  for _ in range(100):
   if frame()['ui']['state']['t']>=32:break
   tick(17)
  record=pg.evaluate('qaShotRecord');assert record and record['records']==fixture['shots'],(record and record['records'],fixture['shots'])
  before=record['after'];assert before==fixture['after'],[k for k in before if before[k]!=fixture['after'].get(k)];res['ruleStateEqual']=True;res['actualReceipt']=record['records'];res['afterSHA']=sha(json.dumps(before,ensure_ascii=False,separators=(',',':')))
  for target in [80,110,150,200,250,300,350,410,500,600,720,825]:
   for _ in range(80):
    q=frame()
    if q['ui']['clock']>=target:break
    tick(17)
   assert q['ui']['state']['t']==32,q['ui']['state']['t'];res['frames'].append({k:q[k] for k in ['bodies','guns','flights']}|{'clock':q['ui']['clock']})
  observations=[]
  for q in res['frames']:
   bodies={x['id']:x for x in q['bodies']};guns={x['key']:x for x in q['guns']}
   for f in q['flights']:
    b=bodies.get(f['actor']);gun=guns.get('def'+str(f['room'])+'/'+str(f['slot']));detail=next(a['detail'] for a in res['actualReceipt'] if a['actor']==f['actor']);assert f['slot'] in detail['actualFireSlots']
    bodyError=math.hypot(f['b']['x']-b['anchor']['x'],f['b']['y']-b['anchor']['y']) if b and not f['miss'] else None
    gunError=math.hypot(f['start']['x']-gun['anchor']['x'],f['start']['y']-gun['anchor']['y']) if gun else None
    inside=bool(b and min(v['x'] for v in b['rect'])<=f['b']['x']<=max(v['x'] for v in b['rect']) and min(v['y'] for v in b['rect'])<=f['b']['y']<=max(v['y'] for v in b['rect']))
    observations.append({'clock':q['clock'],'actor':f['actor'],'slot':f['slot'],'bodyError':bodyError,'gunError':gunError,'bodyPresent':bool(b),'miss':f['miss'],'insideBodyRect':inside,'effect':f['actualEffect'],'killed':detail['shotKilled'],'freezeApplied':detail['freezeApplied'],'frozenVisual':f['frozen']})
  assert observations;res['observations']=observations;res['summary']={'maxLiveBodyError':max([v['bodyError'] for v in observations if v['bodyError'] is not None] or [0]),'maxGunError':max([v['gunError'] for v in observations if v['gunError'] is not None] or [0]),'missInsideBodySamples':sum(v['miss'] and v['insideBodyRect'] for v in observations),'killedEffectNoBodySamples':sum(v['killed'] and v['effect'] and not v['bodyPresent'] for v in observations),'liveHitSamples':sum(v['bodyError'] is not None and not v['killed'] for v in observations),'actualSlots':sorted({v['slot'] for v in observations})}
  if o.candidate:
   assert res['summary']['maxLiveBodyError']<1e-4 and res['summary']['maxGunError']<1e-4 and res['summary']['missInsideBodySamples']==0,res['summary']
   assert all(f['receipt'] and f['actualSource'] is True for q in res['frames'] for f in q['flights'])
   assert all(v['freezeApplied']==v['frozenVisual'] for v in observations)
  else:assert res['summary']['maxLiveBodyError']>.2 and res['summary']['maxGunError']>.2 and res['summary']['missInsideBodySamples']>0 and res['summary']['killedEffectNoBodySamples']>0,res['summary']
  res['pass']=not err
 except Exception as e:
  res.update(error=str(e)[:1500],traceback=traceback.format_exc()[-2500:]);
  try:res['lastFrame']=frame()
  except Exception:pass
 finally:ctx.close()
 return res
log=o.log.resolve();assert log.parent==D and log.suffix=='.jsonl'
with log.open('x',encoding='utf8') as f:
 def emit(r):f.write(json.dumps(r,ensure_ascii=False)+'\n');f.flush();print(json.dumps({k:v for k,v in r.items() if k not in ('actualReceipt','frames','observations','lastFrame','traceback')},ensure_ascii=False)[:1900],flush=True)
 emit({'kind':'source',**expected,'candidate':o.candidate,'actualScreenSHA':actual_screen,'actualEntrySHA':actual_entry,'method':'actual trusted touch+rule result callbacks+numeric actual canvas transform; controlled initial real Rules snapshots'});
 with sync_playwright() as p:
  br=p.chromium.launch(executable_path=str(CHROME),args=['--no-sandbox','--disable-cache','--disable-gpu-shader-disk-cache']);
  try:
   for w,h in [(320,568),(390,844)]:
    if o.width and w!=o.width:continue
    for fixture in fixtures:
     if o.density and o.density!=fixture['count']:continue
     emit(run(br,w,h,fixture))
  finally:br.close()
