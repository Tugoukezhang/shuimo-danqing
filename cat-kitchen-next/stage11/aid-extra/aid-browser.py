"""Stage10 manual aid trowel before/after actual browser, pure text evidence."""
from pathlib import Path
import argparse,hashlib,json,runpy,sys,traceback,subprocess
sys.dont_write_bytecode=True
from playwright.sync_api import sync_playwright
P=argparse.ArgumentParser();P.add_argument('--log',type=Path,required=True);P.add_argument('--candidate',action='store_true');P.add_argument('--case',choices=['320','390']);o=P.parse_args()
D=Path(__file__).resolve().parent;ROOT=D.parents[2];N=D.parents[1];S10=N/'restore-git-stage10-d6ddd4d';S9=N/'restore-git-readable-e263e12';S8=N/'restore-git-causal-dfcf8d3';S7=N/'restore-git-ground-d1f15f9';R=N/'restore-git-release-fbe67f5';BASE=ROOT/'R50-restored-clean';C=N/'restore-git-ui-8f2ad82';G=N/'restore-git-game-22c99c9';sha=lambda x:hashlib.sha256(x.encode() if isinstance(x,str) else x).hexdigest()
expected={'screenSHA256':'75e192607a29e953570ecad333a9190b51198891e5beb634abe1eada147fc897','rulesSHA256':'8e91bde3ddbf76029493b14f2ae2b2e43501c01295b762400313e3a6fe25a941','entrySHA256':'f45888803818722096dc8c1c2448a355921f687db8c328ce05803ea94dc62981','hostSHA256':'4fce83a029913d0f824338d9fc5f769b606e49121b5670a50560d56d1aea41b2','nativeSHA256':'ed54f25576af07ec35a46275db41c72c14101bba7efe4b987411aaa5c14e7fa9'}
html,meta,out=runpy.run_path(str(S10/'assemble-stage10.py'))['build_sources'](BASE,C,S10,game=G,release=R,ground=S7,causal=S8,readability=S9);assert all(meta[k]==v for k,v in expected.items()),meta
screen=out['screen'];original=screen;rules=out['rules']
fixtures=json.loads(subprocess.check_output(['node',str(D/'aid-fixtures.js'),str(BASE/'wechat/rules.js')],input=rules,text=True));assert fixtures['rulesSHA']==expected['rulesSHA256']
if o.candidate:
 screen=runpy.run_path(str(D/'aid-extra-screen.py'))['adapt_screen'](screen,(D/'aid-extra-screen.js').read_text());html=html.replace(original,screen,1);original=screen
 rr=runpy.run_path(str(D/'aid-extra-rules.py'))['adapt_rules'](rules,(D/'aid-extra-receipt.js').read_text());html=html.replace(rules,rr,1);rules=rr
actual_screen=sha(screen);actual_rules=sha(rules);actual_entry=sha(html)
def rep(a,b):
 global screen
 assert screen.count(a)==1,('probe',a[:110],screen.count(a));screen=screen.replace(a,b,1)
rep("if(!sceneDrawer&&!scenePaused)worldTarget44(x,y,w,h,()=>{if(travelling){","if(!sceneDrawer&&!scenePaused)qaAidFrame.rooms.push({room:i,x,y,w,h});if(!sceneDrawer&&!scenePaused)worldTarget44(x,y,w,h,()=>{if(travelling){")
rep('function trayControl(x,y,w,h,label,fn,opts={}){','function trayControl(x,y,w,h,label,fn,opts={}){qaAidFrame.tray.push({x,y,w,h,label,disabled:!!opts.disabled});')
rep("const target=project(e.targetPoint);\n   spriteFX(e.target==='door'","const target=project(e.targetPoint);qaAidFrame.repair.push({room:e.targetRoom,target:e.target,stage:e.stage,x:target.x,y:target.y,age:e.age,receipts:e.receipts,point:e.targetPoint});\n   spriteFX(e.target==='door'")
rep("g.save();g.globalAlpha=.50*(1-e.age);g.strokeStyle=e.target==='door'","qaAidFrame.sources.push({room:e.source.room,slot:e.source.slot,x:source.x,y:source.y,point:e.source.point});g.save();g.globalAlpha=.50*(1-e.age);g.strokeStyle=e.target==='door'")
rep('g.restore();env.frame(draw);','qaAidFrame.ui={page,room,clock,active:defenseClock.now(),paused:scenePaused,state:JSON.parse(JSON.stringify(s)),feedback,targets:buttons.map(b=>({x:b.x,y:b.y+pageOffset,w:b.w,h:b.h,custom:!!b.hit}))};qaAidFrame.geometry=worlds?.map((w,i)=>({gate:w.gate,chef:w.chef,slots:s.rooms[i].floor.map(v=>w.cell(v))}));g.restore();env.frame(draw);')
html=html.replace(original,screen,1)
HOOK=r"""(()=>{window.qaAidFrame={labels:[],tray:[],rooms:[],repair:[],sources:[]};window.qaAidTouch=[];const C=CanvasRenderingContext2D.prototype,F=C.fillRect,T=C.fillText,main=g=>g.canvas===document.querySelector('canvas');C.fillRect=function(x,y,w,h){if(main(this)&&x===0&&y===0&&w===this.canvas.width&&h===this.canvas.height)qaAidFrame={labels:[],tray:[],rooms:[],repair:[],sources:[]};return F.call(this,x,y,w,h)};C.fillText=function(t,x,y,...args){if(main(this)){const m=this.getTransform(),k=360/this.canvas.width;qaAidFrame.labels.push({t:String(t),x:(m.a*x+m.c*y+m.e)*k,y:(m.b*x+m.d*y+m.f)*k});}return T.call(this,t,x,y,...args)};document.addEventListener('pointerup',e=>qaAidTouch.push({trusted:e.isTrusted,type:e.pointerType}),true)})()"""
RECORD=r"""(()=>{const old=Rules.build;window.qaAidRecords=[];function frozen(v){return !v||typeof v!=='object'||Object.isFrozen(v)&&Object.values(v).every(frozen)}Rules.build=function(s,i,j,type,visual){const a=s.rooms[i],before={door:a.door,level:a.slots[j]?.level,food:s.rooms[s.player].food},receipts=[],cb={...(visual||{})};cb.manualAidResultMeta=d=>{receipts.push({receipt:d,frozen:frozen(d)});visual?.manualAidResultMeta?.(d)};const ok=old(s,i,j,type,cb);qaAidRecords.push({i,j,type,before,after:{door:a.door,level:a.slots[j]?.level,food:s.rooms[s.player].food},ok,receipts});return ok}})()"""
URL='http://stage11-aid.invalid/play.html';CHROME=ROOT/'R49-browser-test/chrome-headless-shell-linux64/chrome-headless-shell'
def run(br,w,h,legacy):
 f=fixtures['old' if legacy else 'new'];ctx=br.new_context(viewport={'width':w,'height':h},device_scale_factor=2,has_touch=True,is_mobile=True);ctx.route('**/*',lambda r:r.fulfill(status=200,content_type='text/html;charset=utf-8',body=html) if r.request.url==URL else r.abort());ctx.add_init_script(HOOK);ctx.add_init_script('localStorage.setItem("kitchen-room-v1",'+json.dumps(json.dumps(f['pre'],ensure_ascii=False))+')')
 pg=ctx.new_page();err=[];pg.on('pageerror',lambda e:err.append(str(e)));res={'viewport':[w,h],'legacy':legacy,'candidate':o.candidate,'errors':err,'actions':[],'frames':[],'pass':False}
 try:
  pg.goto(URL,wait_until='domcontentloaded');pg.wait_for_function('Object.values(assets).every(v=>v.naturalWidth)',timeout=25000);pg.clock.install();pg.clock.pause_at(pg.evaluate('Date.now()/1000')+.25);pg.clock.run_for(70);pg.evaluate(RECORD)
  def frame():return pg.evaluate('qaAidFrame')
  def st():return frame()['ui']['state']
  def tick(ms):pg.clock.run_for(ms)
  def tap(x,y,label):
   box=pg.locator('canvas').bounding_box();k=box['width']/360;pg.touchscreen.tap(box['x']+x*k,box['y']+y*k);tick(34);assert pg.evaluate('qaAidTouch.at(-1)')=={'trusted':True,'type':'touch'};res['actions'].append(label)
  def click(t):
   q=[x for x in frame()['labels'] if x['t']==t];assert q,(t,[x['t'] for x in frame()['labels']]);p=q[-1];tap(p['x'],p['y']-4,t)
  def control(t):
   q=[x for x in frame()['tray'] if x['label']==t];assert q,(t,frame()['tray']);p=q[-1];tap(p['x']+p['w']/2,p['y']+p['h']/2,t)
  def snap(tag):
   q=frame();s=q['ui'].pop('state');q['tag']=tag;q['t']=s['t'];q['door']=s['rooms'][f['ally']]['door'];q['wallet']=s['rooms'][f['own']]['food'];q['level']=s['rooms'][f['ally']]['slots'][0]['level'];q['stateSHA']=sha(json.dumps(s,ensure_ascii=False,separators=(',',':')));res['frames'].append(q);return q
  click('继续守厨房');tick(50);assert st()==f['pre'] and frame()['ui']['room']==f['own'];snap('natural history continued')
  click('总图');assert frame()['ui']['page']=='district';click('全览');q=[r for r in frame()['rooms'] if r['room']==f['ally']];assert q;q=q[-1];tap(q['x']+q['w']/2,q['y']+q['h']/2,'actual ally room');assert frame()['ui']['page']=='workshop' and frame()['ui']['room']==f['ally'];snap('selected actual ally')
  ts=[x for x in frame()['ui']['targets'] if x['custom'] and abs(x['w']-62)<.1 and abs(x['h']-52)<.1];assert len(ts)==len(st()['rooms'][f['ally']]['slots']);p=ts[0];tap(p['x']+p['w']/2,p['y']+p['h']/2,'actual trowel slot0');snap('before actual fee')
  control('升级 46');q=snap('after actual aid upgrade');assert st()==f['post'],(q['t'],q['door'],q['wallet'],q['level']);assert q['stateSHA']==f['postSHA'];assert pg.evaluate('JSON.parse(localStorage.getItem("kitchen-room-v1"))')==f['post']
  records=pg.evaluate('qaAidRecords');res['records']=records;assert len(records)==1 and records[0]['ok'] and records[0]['before']=={'door':78,'level':1,'food':71} and records[0]['after']=={'door':82,'level':2,'food':25}
  if o.candidate:
   assert len(records[0]['receipts'])==1 and records[0]['receipts'][0]['frozen'];d=records[0]['receipts'][0]['receipt'];assert d['before']==78 and d['after']==82 and d['gain']==4 and d['sourceSlots']==[{'slot':0,'type':'trowel','level':1}]
   assert any(e['stage']=='manual-aid' and e['room']==f['ally'] and e['point']==q['geometry'][f['ally']]['gate'] for e in q['repair'])
   assert any(e['room']==f['ally'] and e['slot']==0 and e['point']==q['geometry'][f['ally']]['slots'][0] for e in q['sources'])
   click('暂停');a=snap('pause active receipt');tick(600);b=snap('paused clock held');assert a['ui']['active']==b['ui']['active'] and a['repair']==b['repair'] and a['sources']==b['sources'] and a['stateSHA']==b['stateSHA'];res['pauseExact']=True
   # Returning title/continuing starts fresh presentation (no re-receipt).
   click('保存并返回标题');click('继续守厨房');q=snap('reentered same save, cleared observer');assert st()==f['post'];assert not any(e['stage']=='manual-aid' for e in q['repair'])
  else:
   assert not records[0]['receipts'];assert not q['repair'] and not q['sources'];res['missingActualAidCue']=True
  res['postStateSHA']=f['postSHA'];res['pass']=not err
 except Exception as e:
  res.update(error=str(e)[:900],traceback=traceback.format_exc()[-2000:]);
  try:snap('failure')
  except Exception:pass
 finally:ctx.close()
 return res
log=o.log.resolve();assert log.parent==D and log.suffix=='.jsonl'
with log.open('x',encoding='utf8') as f:
 def emit(r):f.write(json.dumps(r,ensure_ascii=False)+'\n');f.flush();print(json.dumps({k:v for k,v in r.items() if k not in ('frames','traceback')},ensure_ascii=False)[:1500],flush=True)
 emit({'kind':'source',**expected,'candidate':o.candidate,'actualScreenSHA':actual_screen,'actualRulesSHA':actual_rules,'actualEntrySHA':actual_entry,'method':'trusted touch and actual natural legal history, numeric render traces only'})
 with sync_playwright() as p:
  br=p.chromium.launch(executable_path=str(CHROME),args=['--no-sandbox','--disable-cache','--disable-gpu-shader-disk-cache'])
  try:
   for w,h,legacy in [(320,568,False),(390,844,True)]:
    if not o.case or o.case==str(w):emit(run(br,w,h,legacy))
  finally:br.close()
