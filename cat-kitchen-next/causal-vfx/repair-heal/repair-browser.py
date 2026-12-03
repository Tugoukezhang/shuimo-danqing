"""Stage7 true-H5 controlled legal initial states, numeric paint/receipt proof.
No screenshots or image readback, no full entry output, no post-entry injection."""
from pathlib import Path
import argparse,hashlib,json,runpy,sys,traceback,math,subprocess
sys.dont_write_bytecode=True
from playwright.sync_api import sync_playwright
P=argparse.ArgumentParser();P.add_argument('--log',type=Path,required=True);P.add_argument('--width',type=int,choices=[320,390]);P.add_argument('--case',choices=['opposing','capped','full-noop','unpowered','cross-room','cart','bento','pears']);P.add_argument('--candidate',action='store_true');o=P.parse_args()
D=Path(__file__).resolve().parent;ROOT=D.parents[2];N=D.parents[1];S7=N/'restore-git-ground-d1f15f9';R=N/'restore-git-release-fbe67f5';BASE=ROOT/'R50-restored-clean';C=N/'restore-git-ui-8f2ad82';G=N/'restore-git-game-22c99c9';sha=lambda x:hashlib.sha256(x.encode() if isinstance(x,str) else x).hexdigest()
expected={'screenSHA256':'4c11269643c2c7ba2cf5cefc762f72925160bed9f7f5a9c681f8c265cc5e2173','rulesSHA256':'7537a8f6e987cffa7710d91b419e00c2a67ee67d83ffef019a06b5672eff7de9','entrySHA256':'167d0184ae4f6a294ee1b3a1ed7c3de0b789c425e65bf2f07766f5006907d519','hostSHA256':'4fce83a029913d0f824338d9fc5f769b606e49121b5670a50560d56d1aea41b2','nativeSHA256':'ed54f25576af07ec35a46275db41c72c14101bba7efe4b987411aaa5c14e7fa9'}
html,meta,out=runpy.run_path(str(S7/'assemble-ground-effects.py'))['build_sources'](BASE,C,S7,game=G,release=R);assert all(meta[k]==v for k,v in expected.items()),meta
screen=out['screen'];rules=out['rules'];original=screen
if o.candidate:
 screen=runpy.run_path(str(D/'repair-feedback-bridge.py'))['adapt_screen'](screen,(D/'repair-feedback.js').read_text());html=html.replace(original,screen,1);original=screen
 code='const fs=require("node:fs"),P=require(process.argv[1]);process.stdout.write(P.applyRepairReceipt(fs.readFileSync(0,"utf8"),fs.readFileSync(process.argv[2],"utf8")));'
 changed=subprocess.run(['node','-e',code,str(D/'repair-receipt-adapter.js'),str(D/'repair-receipt.js')],input=rules,text=True,capture_output=True,check=True).stdout;html=html.replace(rules,changed,1);rules=changed
actual_screen=sha(screen);actual_rules=sha(rules);actual_entry=sha(html)
def rep(a,b):
 global screen
 assert screen.count(a)==1,('probe anchor',a[:90]);screen=screen.replace(a,b,1)
rep('function spriteFX(cell,x,y,size,age){','function spriteFX(cell,x,y,size,age){if(qaRepairFrame)qaRepairFrame.fx.push({cell,x,y,size,age});')
rep('function emitLayer(domain,project,size,onlyRoom=-1){', '''function emitLayer(domain,project,size,onlyRoom=-1){
 if(domain==='def')qaRepairFrame.geo=worlds.map((w,i)=>({door:project(w.gate),chef:project(w.chef),slots:s.rooms[i].floor.map(t=>project(w.cell(t)))}));''')
if o.candidate:
 anchor="spriteFX(e.target==='door'?3:4,target.x,target.y,size*.68,e.age);"
 rep(anchor,"qaRepairFrame.repair.push({target:e.target,targetRoom:e.targetRoom,source:e.source,sourceRoom:e.sourceRoom,age:e.age,mechanisms:e.receipts.map(r=>r.mechanism),t:e.t,x:target.x,y:target.y});"+anchor)
 anchor='g.ellipse(source.x,source.y,5,3,0,0,Math.PI*2);'
 rep(anchor,'qaRepairFrame.sources.push({x:source.x,y:source.y,room:e.sourceRoom,slot:e.source.slot});'+anchor)
anchor="g.translate(0,pageOffset);g.fillStyle='#f3eddf';g.fillRect(0,0,360,viewH);"
rep(anchor,anchor+"qaRepairFrame={fx:[],repair:[],sources:[],labels:[],geo:[]};")
rep('g.restore();env.frame(draw);','window.qaRepairFrame.ui={page,clock,active:defenseClock.now(),paused:scenePaused,state:JSON.parse(JSON.stringify(s))};g.restore();env.frame(draw);')
html=html.replace(original,screen,1)
HOOK=r"""(()=>{window.qaRepairFrame={fx:[],repair:[],sources:[],labels:[],geo:[]};window.qaRepairRecord=null;const C=CanvasRenderingContext2D.prototype,T=C.fillText,main=g=>g.canvas===document.querySelector('canvas');C.fillText=function(t,x,y,...args){if(main(this)){const m=this.getTransform(),k=360/this.canvas.width,px=(m.a*x+m.c*y+m.e)*k,py=(m.b*x+m.d*y+m.f)*k,w=Math.min(this.measureText(String(t)).width,args[0]??Infinity)*Math.abs(m.a)*k;qaRepairFrame.labels.push({t:String(t),x:px+(this.textAlign==='center'?0:['right','end'].includes(this.textAlign)?-w/2:w/2),y:py});}return T.call(this,t,x,y,...args)};window.qaRepairTouch=[];document.addEventListener('pointerup',e=>qaRepairTouch.push({trusted:e.isTrusted,type:e.pointerType}),true)})()"""
RECORD=r"""(()=>{const old=Rules.second;Rules.second=function(s,visual){const repairs=[],contacts=[],shots=[];const cb=e=>visual?.(e);Object.assign(cb,visual);function frozen(v){return !v||typeof v!=='object'||Object.isFrozen(v)&&Object.values(v).every(frozen)}cb.repairResultMeta=d=>{repairs.push({receipt:d,frozen:frozen(d)});visual?.repairResultMeta?.(d)};cb.contactResultMeta=(a,e,d)=>{contacts.push({kind:a.kind,detail:d});visual?.contactResultMeta?.(a,e,d)};cb.shotResultMeta=(a,e,d)=>{shots.push({kind:a.kind,detail:d});visual?.shotResultMeta?.(a,e,d)};const value=old(s,cb);window.qaRepairRecord={repairs,contacts,shots,after:JSON.parse(JSON.stringify(s))};return value;}})()"""
fixtures=json.loads((D/'fixtures-v2.json').read_text())['fixtures'];URL='http://stage8-repair.invalid/play.html';CHROME=ROOT/'R49-browser-test/chrome-headless-shell-linux64/chrome-headless-shell'
def run(br,w,h,fixture):
 ctx=br.new_context(viewport={'width':w,'height':h},device_scale_factor=2,has_touch=True);ctx.route('**/*',lambda r:r.fulfill(status=200,content_type='text/html;charset=utf-8',body=html) if r.request.url==URL else r.abort());ctx.add_init_script(HOOK);ctx.add_init_script('localStorage.setItem("kitchen-room-v1",'+json.dumps(json.dumps(fixture['pre'],ensure_ascii=False))+')')
 pg=ctx.new_page();err=[];pg.on('pageerror',lambda e:err.append(str(e)));res={'viewport':[w,h],'case':fixture['name'],'controlledInitialOnly':True,'candidate':o.candidate,'errors':err,'frames':[],'touches':[],'pass':False}
 try:
  pg.goto(URL,wait_until='domcontentloaded');pg.wait_for_function('Object.values(assets).every(v=>v.naturalWidth)',timeout=25000);pg.clock.install();pg.clock.pause_at(pg.evaluate('Date.now()/1000')+.25);pg.clock.run_for(70);pg.evaluate(RECORD)
  def frame():return pg.evaluate('qaRepairFrame')
  def tick(ms):pg.clock.run_for(ms)
  def click(label):
   p=[x for x in frame()['labels'] if x['t']==label][-1];box=pg.locator('canvas').bounding_box();k=box['width']/360;pg.touchscreen.tap(box['x']+p['x']*k,box['y']+(p['y']-4)*k);tick(34);assert pg.evaluate('qaRepairTouch.at(-1)')=={'trusted':True,'type':'touch'};res['touches'].append(label)
  click('继续守厨房');assert frame()['ui']['page']=='workshop'
  # Cross-room actual overview makes donor and receiver visible.
  if fixture['name'] in ('cross-room','cart'):
   label=next((x for x in ['看总图','点此看总图','总图','全览'] if x in [p['t'] for p in frame()['labels']]),None)
   if label:click(label)
  for _ in range(100):
   if frame()['ui']['state']['t']>=fixture['post']['t']:break
   tick(17)
  record=pg.evaluate('qaRepairRecord');assert record and record['contacts']==fixture['contacts'] and record['shots']==fixture['shots']
  after=record['after'];assert after==fixture['post'],[k for k in after if after[k]!=fixture['post'].get(k)];res['ruleStateEqual']=True;res['postSHA']=sha(json.dumps(after,ensure_ascii=False,separators=(',',':')));res['record']=record
  def sample(tag):
   q=frame();res['frames'].append({k:q[k] for k in ['fx','repair','sources','geo']}|{'tag':tag,'clock':q['ui']['clock'],'active':q['ui']['active'],'paused':q['ui']['paused']});return q
  for target in [64,120,200,280,360,440,520,640,780]:
   for _ in range(80):
    q=frame()
    if q['ui']['clock']>=target:break
    tick(17)
   assert q['ui']['state']['t']==fixture['post']['t'];q=sample(str(target))
   if o.candidate and fixture['name']=='opposing' and target==120:
    click('暂停');b=sample('pause-start');tick(580);c=sample('pause-held');assert c['ui']['active']==b['ui']['active'] and c['repair']==b['repair'] and c['sources']==b['sources'] and c['ui']['state']==b['ui']['state'];res['pauseExact']=True;click('继续守厨房')
  if o.candidate:
   own=[x['receipt'] for x in record['repairs'] if x['receipt']['targetRoom']==0];assert all(x['frozen'] for x in record['repairs'])
   if fixture['name'] not in ('cross-room','cart'):
    actual=[{'mechanism':x['mechanism'],'room':x['sourceRoom'],'target':x['target'],'gain':x['gain'],'slots':[a['slot'] for a in x['sourceSlots']]} for x in own];assert sorted(actual,key=lambda x:x['mechanism'])==sorted(fixture['expected'],key=lambda x:x['mechanism']),(actual,fixture['expected'])
   for q in res['frames']:
    for e in q['repair']:
     p=q['geo'][e['targetRoom']][e['target']];assert math.hypot(p['x']-e['x'],p['y']-e['y'])<1e-8
    for v in q['sources']:
     p=q['geo'][v['room']]['slots'][v['slot']];assert math.hypot(p['x']-v['x'],p['y']-v['y'])<1e-8
   if fixture['name']=='full-noop':assert not record['repairs'] and all(not q['repair'] for q in res['frames'])
   else:assert any(q['repair'] for q in res['frames'])
  else:
   assert not record['repairs'];res['noAutoRepairFx']=not any(x['cell'] in (3,4) for q in res['frames'] for x in q['fx']);assert res['noAutoRepairFx']
  res['summary']={'receipts':len(record['repairs']),'targetFrames':sum(len(q['repair']) for q in res['frames']),'sourceFrames':sum(len(q['sources']) for q in res['frames']),'oldMarkerAbsent':'freezeRuleVersion' not in after}
  res['pass']=not err
 except Exception as e:
  res.update(error=str(e)[:1500],traceback=traceback.format_exc()[-2500:]);
  try:res['lastFrame']=frame()
  except Exception:pass
 finally:ctx.close()
 return res
log=o.log.resolve();assert log.parent==D and log.suffix=='.jsonl'
with log.open('x',encoding='utf8') as f:
 def emit(r):f.write(json.dumps(r,ensure_ascii=False)+'\n');f.flush();print(json.dumps({k:v for k,v in r.items() if k not in ('record','frames','lastFrame','traceback')},ensure_ascii=False)[:2000],flush=True)
 emit({'kind':'source',**expected,'candidate':o.candidate,'actualScreenSHA':actual_screen,'actualRulesSHA':actual_rules,'actualEntrySHA':actual_entry,'method':'real trusted touch, rule result callbacks and numeric actual paint; controlled legal initial history only'});
 with sync_playwright() as p:
  br=p.chromium.launch(executable_path=str(CHROME),args=['--no-sandbox','--disable-cache','--disable-gpu-shader-disk-cache']);
  try:
   for w,h in [(320,568),(390,844)]:
    if o.width and w!=o.width:continue
    for fixture in fixtures:
     if o.case and o.case!=fixture['name']:continue
     if not o.case and fixture['name'] not in ('opposing','capped','full-noop','unpowered'):continue
     emit(run(br,w,h,fixture))
  finally:br.close()
