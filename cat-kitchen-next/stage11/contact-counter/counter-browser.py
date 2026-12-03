"""Actual Stage10 thimble counter contact and Stage11 candidate both viewports.
Legally generated prior state, real native touches and committed Rules.step.
Numeric receipt/ground ink geometry only, no raster/media or original output."""
from pathlib import Path
import argparse,hashlib,json,runpy,subprocess,traceback
from playwright.sync_api import sync_playwright
P=argparse.ArgumentParser();P.add_argument('--log',type=Path,required=True);P.add_argument('--candidate',action='store_true');P.add_argument('--width',type=int,choices=[320,390]);P.add_argument('--stage11',type=Path);P.add_argument('--screen-sha');P.add_argument('--entry-sha');P.add_argument('--rules-sha');A=P.parse_args()
D=Path(__file__).resolve().parent;N=D.parents[1];ROOT=N.parent;B=ROOT/'R50-restored-clean';C=N/'restore-git-ui-8f2ad82';G=N/'restore-git-game-22c99c9';U=N/'restore-git-release-fbe67f5';T=N/'restore-git-ground-d1f15f9';V=N/'restore-git-causal-dfcf8d3';W=N/'restore-git-readable-e263e12';S=N/'restore-git-stage10-d6ddd4d'
sha=lambda s:hashlib.sha256(s if isinstance(s,bytes) else s.encode()).hexdigest()
BASE={'screenSHA256':'75e192607a29e953570ecad333a9190b51198891e5beb634abe1eada147fc897','rulesSHA256':'8e91bde3ddbf76029493b14f2ae2b2e43501c01295b762400313e3a6fe25a941','entrySHA256':'f45888803818722096dc8c1c2448a355921f687db8c328ce05803ea94dc62981','hostSHA256':'4fce83a029913d0f824338d9fc5f769b606e49121b5670a50560d56d1aea41b2','nativeSHA256':'ed54f25576af07ec35a46275db41c72c14101bba7efe4b987411aaa5c14e7fa9'}
html,meta,parts=runpy.run_path(str(S/'assemble-stage10.py'))['build_sources'](B,C,S,game=G,release=U,ground=T,causal=V,readability=W)
assert all(meta[k]==v for k,v in BASE.items());baselineRules=parts['rules']
if A.stage11:
 html,meta,parts=runpy.run_path(str(A.stage11/'assemble-stage11.py'))['build_sources'](B,C,A.stage11,game=G,release=U,ground=T,causal=V,readability=W,stage10=S)
 assert (meta['screenSHA256'],meta['entrySHA256'],meta['rulesSHA256'])==(A.screen_sha,A.entry_sha,A.rules_sha)
elif A.candidate:
 for k,n,module in [('rules','counter-rules.py','counter-receipt.js'),('screen','counter-screen.py','counter-feedback.js')]:
  x=runpy.run_path(str(D/n))['adapt_'+k](parts[k],(D/module).read_text());html=html.replace(parts[k],x,1);parts[k]=x;meta[k+'SHA256']=sha(x)
 meta['entrySHA256']=sha(html);meta['entryBytes']=len(html.encode())
isCandidate=A.candidate or A.stage11 is not None
assert meta['embeddedMediaChecked']==45 and sha(html)==meta['entrySHA256'] and all(sha(parts[k])==meta[k+'SHA256'] for k in parts)
# Exact current rule model, public legitimate selection/build, no changing
# HP/food/cat properties or forced arrival. Capture true optional receipt
# mutation using the independently authored observer, compare all beats.
model="""const fs=require('node:fs'),M=require('node:module'),P=require('node:path'),A=require('node:assert/strict'),q=JSON.parse(fs.readFileSync(0,'utf8')),file=P.resolve(process.argv[1]),cp=x=>JSON.parse(JSON.stringify(x));function load(x){const m=new M(file,module);m.filename=file;m.paths=M._nodeModulePaths(P.dirname(file));m._compile(x,file);return m.exports}const R=load(q.base),V=load(q.receipt),out={};
for(const [id,map]of [['320',0],['390',18]]){const s=R.create(map,false,{wins:0,rounds:0,muted:true,firstGuide:'done'});s.openingCat='擀面猫';s.encounterSet=19;R.seat(s,3);s.workshop=true;s.sceneUIVersion=42;s.rooms.forEach((r,i)=>{r.worldRoom=i;r.worldMap=map;r.layoutVersion=s.layoutVersion||1});const slot=s.rooms[3].slots.findIndex(v=>!v);A(R.build(s,3,slot,'thimble'));const t=cp(s),th=cp(s);let pre,hits=[],checks=0;
 for(let i=0;i<85&&s.status==='live'&&!hits.length;i++){
  if(!s.rooms[3].door){const z=R.action(s,3,'door');A.equal(V.action(t,3,'door'),z);A.equal(V.action(th,3,'door'),z);}
  pre=cp(s);R.second(s);const f=()=>{},bad=()=>{};f.counterContactResultMeta=d=>{A(Object.isFrozen(d)&&Object.isFrozen(d.sourceSlots)&&d.sourceSlots.every(Object.isFrozen));hits.push(d)};bad.counterContactResultMeta=()=>{throw Error('test observer')};V.second(t,f);V.second(th,bad);A.equal(JSON.stringify(s),JSON.stringify(t));A.equal(JSON.stringify(s),JSON.stringify(th));checks++;}
 A(hits.length&&hits[0].damage===4&&hits[0].sourceSlots[0].slot===slot);out[id]={pre,after:s,hits,checks}}
console.log(JSON.stringify(out));"""
receiptRules=runpy.run_path(str(D/'counter-rules.py'))['adapt_rules'](baselineRules,(D/'counter-receipt.js').read_text())
fixtures=json.loads(subprocess.run(['node','-e',model,str(B/'wechat/rules.js')],input=json.dumps({'base':baselineRules,'receipt':receiptRules}),capture_output=True,text=True,check=True).stdout)
old=parts['screen'];screen=old
def edit(a,b):
 global screen
 assert screen.count(a)==1,a
 screen=screen.replace(a,b,1)
if isCandidate:
 edit("genShot.counterContactResultMeta=detail=>{","genShot.counterContactResultMeta=detail=>{qaCounter.receipts.push(detail);")
 edit('KitchenCounterFeedback11.ink(g,src.x,src.y,e.age,true);','{qaCounter.marks.push({source:true,detail:e.detail,x:src.x,y:src.y,age:e.age});KitchenCounterFeedback11.ink(g,src.x,src.y,e.age,true);}')
 edit('KitchenCounterFeedback11.ink(g,target.x,target.y,e.age,false);','qaCounter.marks.push({source:false,detail:e.detail,x:target.x,y:target.y,age:e.age});KitchenCounterFeedback11.ink(g,target.x,target.y,e.age,false);')
edit("last=now;buttons=[];g.save();const v=env.viewport||","qaCounter.marks=[];last=now;buttons=[];g.save();const v=env.viewport||")
edit("g.restore();env.frame(draw);","window.qaCounter.frame={page,room,t:s.t,clock,active:defenseClock.now(),paused:scenePaused,sceneTop,sceneBottom,raw:JSON.stringify(s),cats:s.cats.map(v=>({kind:v.kind,room:v.room,hp:v.hp,hitAt:v.hitAt}))};g.restore();env.frame(draw);")
html=html.replace(old,screen,1)
HOOK=(N/'qa-natural/recovered-natural.py').read_text().split('HOOK=r"""',1)[1].split('"""',1)[0]
HOOK+=';window.qaCounter={receipts:[],marks:[],frame:null};'
URL='http://stage11-counter.invalid/play.html';CHROME=ROOT/'R49-browser-test/chrome-headless-shell-linux64/chrome-headless-shell'
def run(br,w,h):
 fix=fixtures[str(w)];ctx=br.new_context(viewport={'width':w,'height':h},device_scale_factor=2,has_touch=True);ctx.add_init_script(HOOK+';if(localStorage.getItem("kitchen-room-v1")==null)localStorage.setItem("kitchen-room-v1",'+json.dumps(json.dumps(fix['pre'],ensure_ascii=False))+');')
 ctx.route('**/*',lambda r:r.fulfill(status=200,content_type='text/html;charset=utf-8',body=html) if r.request.url==URL else r.abort());p=ctx.new_page();errs=[];p.on('pageerror',lambda e:errs.append(str(e)))
 o={'viewport':[w,h],'map':fix['pre']['map'],'legalModelBeats':fix['checks'],'expected':fix['hits'],'steps':[],'touches':0,'trusted':0,'passed':False}
 try:
  def qa():return p.evaluate('qaCounter')
  def raw():return p.evaluate("localStorage.getItem('kitchen-room-v1')")
  def labels():return p.evaluate('naturalFrame.labels')
  def frame():return p.evaluate('({labels:naturalFrame.labels,targets:naturalFrame.targets})')
  def boot(reload=False):
   if reload:o['trusted']+=p.evaluate('naturalTouches.filter(v=>v.trusted&&v.type==="touch").length');p.reload(wait_until='domcontentloaded')
   else:p.goto(URL,wait_until='domcontentloaded')
   p.wait_for_function('Object.values(assets).every(v=>v.naturalWidth)',timeout=25000)
   p.clock.install();p.clock.pause_at(p.evaluate('Date.now()/1000')+.2);p.clock.run_for(70)
  def click(t):
   f=frame();ls=[x for x in f['labels'] if x['t']==t];assert ls,(t,[r['t'] for r in f['labels']]);x=ls[-1];cx=x['x']+x['w']/2;cy=x['y']-x['h']*.35
   ts=[r for r in f['targets'] if r['x']<=cx<r['x']+r['w'] and r['y']<=cy<r['y']+r['h']];assert ts,(t,x)
   q=min(ts,key=lambda r:r['w']*r['h']);p.touchscreen.tap(q['x']+q['w']/2,q['y']+q['h']/2);o['touches']+=1;p.clock.run_for(20)
  def snap(tag):
   q=qa();row={'tag':tag,'rawSHA':sha(raw()),'frame':q['frame'],'marks':q['marks'],'receipts':q['receipts'],'labels':[v['t']for v in labels()]};o['steps'].append(row);return q
  boot();click('继续守厨房');assert qa()['frame']['page']=='workshop' and qa()['frame']['t']==fix['pre']['t'];snap('continue')
  for _ in range(100):
   if qa()['frame']['t']>fix['pre']['t']:break
   p.clock.run_for(20)
  q=snap('real committed counter beat');assert q['frame']['t']==fix['after']['t'] and not q['marks']
  # Rule save includes restore canonicalization; compare actual critical
  # branch values and full raw across before/after browser runs.
  z=json.loads(raw());hit=fix['hits'][0];assert z['cats'][hit['actorIndex']]['hp']==hit['after'] and z['rooms'][3]['door']==fix['after']['rooms'][3]['door']
  if isCandidate:assert q['receipts']==fix['hits']
  # pause before real impact clock and ensure no presentation clock advance
  click('暂停');q=snap('paused before contact');active=q['frame']['active'];pauseRaw=raw();p.clock.run_for(600)
  q2=snap('hold before contact');assert q2['frame']['active']==active and raw()==pauseRaw and not q2['marks']
  click('继续守厨房');p.clock.run_for(240)
  q=snap('actual contact after resume')
  if isCandidate:
   assert any(not m['source']for m in q['marks']) and any(m['source']for m in q['marks']),q['marks']
   assert all(m['detail']==hit and 0<=m['age']<1 for m in q['marks'])
  else:assert not q['marks']
  click('暂停');q=snap('pause contact age');active=q['frame']['active'];marks=q['marks'];p.clock.run_for(500);q2=snap('hold active mark')
  assert q2['frame']['active']==active and q2['marks']==marks
  click('继续守厨房');p.clock.run_for(260);q=snap('contact ended');assert not q['marks']
  click('暂停');click('保存并返回标题');oldraw=raw();boot(True);assert raw()==oldraw
  click('继续守厨房');q=snap('reload no replay');assert not q['receipts'] and not q['marks']
  o['trusted']+=p.evaluate('naturalTouches.filter(v=>v.trusted&&v.type==="touch").length')
  assert o['trusted']==o['touches'] and not errs;o['passed']=True
 except Exception as e:
  o.update(passed=False,error=str(e)[:1200],trace=traceback.format_exc()[-1600:])
  try:o['last']=qa();o['lastLabels']=[v['t']for v in labels()]
  except Exception:pass
 finally:o['pageErrors']=errs;ctx.close()
 return o
with A.log.open('x',encoding='utf-8') as f,sync_playwright() as pw:
 def emit(v):
  f.write(json.dumps(v,ensure_ascii=False)+'\n');f.flush();print(json.dumps({k:x for k,x in v.items() if k not in ['steps','last','trace']},ensure_ascii=False)[:1600],flush=True)
 emit({'kind':'source','base':BASE,'screen':meta['screenSHA256'],'rules':meta['rulesSHA256'],'entry':meta['entrySHA256'],'qaEntry':sha(html),'model':{k:{'checks':v['checks'],'hits':v['hits']}for k,v in fixtures.items()}})
 br=pw.chromium.launch(executable_path=str(CHROME),args=['--no-sandbox','--disable-gpu-shader-disk-cache','--disk-cache-size=1','--disable-cache'])
 try:
  for w,h in [(320,568),(390,844)]:
   if A.width in (None,w):emit(run(br,w,h))
 finally:br.close()
