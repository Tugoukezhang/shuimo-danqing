"""Native touchscreen world rendering QA, exact isolated legal fixtures.
No screenshots/media output; actual mark calls and rule receipts only."""
import argparse,hashlib,json,re,runpy,traceback
from pathlib import Path
from playwright.sync_api import sync_playwright
P=argparse.ArgumentParser();P.add_argument('--log',required=True,type=Path);P.add_argument('--width',type=int,choices=[320,390]);P.add_argument('--skip-economy390',action='store_true');P.add_argument('--case',choices=['economy','reserve','reserveRelease','short','full','legacy','noActivation','dead']);A=P.parse_args()
here=Path(__file__).resolve().parent;root=here.parents[2];d=root/'kitchen-next-20261203';stage=d/'restore-git-ground-d1f15f9'
html,meta,parts=runpy.run_path(str(stage/'assemble-ground-effects.py'))['build_sources'](root/'R50-restored-clean',d/'restore-git-ui-8f2ad82',stage,game=d/'restore-git-game-22c99c9',release=d/'restore-git-release-fbe67f5')
sha=lambda v:hashlib.sha256(v if isinstance(v,bytes) else v.encode()).hexdigest()
assert meta['entrySHA256']=='167d0184ae4f6a294ee1b3a1ed7c3de0b789c425e65bf2f07766f5006907d519'
model=json.loads((here/'model-result.json').read_text())
for kind,file in [('rules','production-receipt.js'),('screen','production-presentation.js')]:
 new=runpy.run_path(str(here/('r50-production-'+kind+'.py')))['adapt_'+kind](parts[kind],(here/file).read_text())
 html=html.replace(parts[kind],new,1);parts[kind]=new;meta[kind+'SHA256']=sha(new)
meta.update(entrySHA256=sha(html),entryBytes=len(html.encode()))
assert meta['rulesSHA256']==model['candidateRulesSHA'] and meta.get('embeddedMediaChecked')==45 and meta.get('savedMedia') is False
s=parts['screen']
def ins(a,b):
 global s
 assert s.count(a)==1,(a,s.count(a));s=s.replace(a,b,1)
ins("phase=now;", "phase=now;window.prodQA.marks=[];")
ins("genShot.productionResultMeta=detail=>productionFlow.receive(detail,defenseClock.now());",
    "genShot.productionResultMeta=detail=>{window.prodQA.receipts.push(detail);productionFlow.receive(detail,defenseClock.now());};")
ins("used.push(mark);productionFlowMark(detail.kind,mark.x,mark.y,size,detail.age,!!detail.shortage);",
    "used.push(mark);window.prodQA.marks.push({roomId,focus,overview,detail,mark,size,bounds,gate,anchor:project(worldAnchor)});productionFlowMark(detail.kind,mark.x,mark.y,size,detail.age,!!detail.shortage);")
ins("g.restore();env.frame(draw);\n }","window.prodQA.finish({page,t:s.t,status:s.status,scenePaused,clock,phase,defense: defenseClock.now()});g.restore();env.frame(draw);\n }")
html=html.replace(parts['screen'],s,1).encode();meta['qaEntrySHA256']=sha(html)
URL='http://production-flow-qa.invalid/play.html';chrome=root/'R49-browser-test/chrome-headless-shell-linux64/chrome-headless-shell'
HOOK=(d/'qa-natural/recovered-natural.py').read_text().split('HOOK=r"""',1)[1].split('"""',1)[0]
OBS=r"""window.prodQA={receipts:[],marks:[],frames:[],finish(v){this.current=JSON.parse(JSON.stringify({...v,marks:this.marks}));this.frames.push(this.current);if(this.frames.length>400)this.frames.shift()},take(){return this.frames.splice(0,this.frames.length)},last(){return this.current}};"""
def run(br,w,h,fix):
 ctx=br.new_context(viewport={'width':w,'height':h},device_scale_factor=2,has_touch=True)
 ctx.add_init_script(HOOK+';'+OBS+';localStorage.setItem("kitchen-room-v1",'+json.dumps(json.dumps(fix['pre'],ensure_ascii=False))+');')
 ctx.route('**/*',lambda r:r.fulfill(status=200,content_type='text/html;charset=utf-8',body=html) if r.request.url==URL else r.abort())
 p=ctx.new_page();errors=[];p.on('pageerror',lambda e:errors.append(str(e)));case=fix['spec']['id'];o={'viewport':[w,h],'case':case,'controlledDeadBoundary':fix['spec'].get('deadBoundary',False),'steps':[],'touches':0}
 try:
  def raw():return p.evaluate("localStorage.getItem('kitchen-room-v1')")
  def state():return json.loads(raw())
  def frame():return p.evaluate('({labels:naturalFrame.labels,targets:naturalFrame.targets})')
  def labels():return [x['t'] for x in frame()['labels']]
  def last():return p.evaluate('prodQA.last()')
  def runfor(ms):p.clock.run_for(ms)
  def take(tag):
   v=p.evaluate('prodQA.take()');o['steps'].append({'tag':tag,'frames':v,'rawSHA':sha(raw()),'labels':labels()});return v
  def center(q,ms=18):
   p.touchscreen.tap(q['x']+q['w']/2,q['y']+q['h']/2);o['touches']+=1
   if ms:runfor(ms)
  def click(label,ms=18):
   fr=frame();q=[v for v in fr['labels'] if v['t']==label][-1];x=q['x']+q['w']/2;y=q['y']-q['h']*.35;ts=[t for t in fr['targets'] if t['x']<=x<t['x']+t['w'] and t['y']<=y<t['y']+t['h']];assert ts,(label,q)
   center(min(ts,key=lambda t:t['w']*t['h']),ms)
  p.goto(URL,wait_until='domcontentloaded');p.wait_for_function('Object.values(assets).every(v=>v.naturalWidth)',timeout=25000)
  p.clock.install();p.clock.pause_at(p.evaluate('Date.now()/1000')+.2);runfor(80)
  click('继续守厨房')
  for _ in range(100):
   if state()['t']==fix['post']['t']:break
   runfor(16)
  assert state()==fix['post'],('rule state mismatch',state()['t'],fix['post']['t'])
  eventSHA=sha(raw());receipts=p.evaluate('prodQA.receipts');o['receipts']=receipts;assert receipts==fix['lastReceipts'],('receipt mismatch',receipts,fix['lastReceipts'])
  # Real mark delayed40ms; inspect actual invocation after fade-in.
  runfor(115);q=last();o['localMarks']=q['marks'];assert q['marks'],('no actual local mark',case,q)
  kinds=[v['detail']['kind'] for v in q['marks'] if v['roomId']==3];o['localKinds']=kinds
  wanted={'economy':{'send','garden'},'reserve':{'stove'},'reserveRelease':{'reserve'},'short':{'power'},'full':{'power'},'legacy':{'power'},'noActivation':{'stove'},'dead':{'garden'}}[case]
  assert wanted<=set(kinds),(case,wanted,kinds,q)
  if case in ('short','full','legacy'):
   power=next(v for v in q['marks'] if v['detail']['kind']=='power')
   assert power['detail']['shortage']==(case=='short')
   assert (power['detail']['slot']==5)==(case!='legacy')
  if case in ('reserve','dead','noActivation'):assert not any(v['detail']['kind'] in ('send','receive','power','powerShort') for v in q['marks'])
  o['sameRuleRaw']=True;take('actual next beat')
  if case in ('economy','short','full'):
   click('暂停');assert '厨房暂歇' in labels();q0=last();assert q0['marks']
   runfor(600);q1=last();frames=take('actual pause 600ms')
   assert sha(raw())==eventSHA and q0['clock']==q1['clock'] and q0['defense']==q1['defense']
   paused=[f for f in frames if f['scenePaused']]
   o['pausedFrames']=len(paused);o['pauseStable']=all(f['marks']==q0['marks'] for f in paused)
   assert o['pauseStable']
   click('继续守厨房');q2=last();assert q2['defense']>q1['defense'] and q2['marks'];take('actual resume')
  if case=='economy':
   click('总图');runfor(45);q3=last();o['pannedDistrictKinds']=[(v['roomId'],v['detail']['kind']) for v in q3['marks']]
   take('actual district, current camera')
   if not any(v['roomId']==0 for v in q3['marks']):
    assert '全览' in labels();click('全览');runfor(32);q3=last()
   o['districtMarks']=q3['marks'];o['districtKinds']=[(v['roomId'],v['detail']['kind']) for v in q3['marks']]
   take('actual fitted overview');assert (3,'send') in o['districtKinds'] and (0,'receive') in o['districtKinds'],o['districtKinds']
  runfor(500);e=last();o['expired']=not e['marks'];take('real active expiry');assert o['expired'] and sha(raw())==eventSHA,(case,e['clock'],e['marks'])
  o['trustedTouches']=p.evaluate('naturalTouches.filter(v=>v.trusted&&v.type==="touch").length')
  assert o['trustedTouches']==o['touches'] and not errors
  o['actualRawSHA']=eventSHA;o['expectedModelSHA']=fix['postSHA'];o['passed']=True
 except Exception as e:o.update(passed=False,error=str(e)[:1200],traceback=traceback.format_exc()[-2000:])
 try:o['lastFrame']=last();o['lastLabels']=labels()
 except:pass
 finally:o['pageErrors']=errors;ctx.close()
 return o
with A.log.open('x',encoding='utf8') as f:
 def emit(v):f.write(json.dumps(v,ensure_ascii=False)+'\n');f.flush();print(json.dumps({k:x for k,x in v.items() if k not in ('steps','receipts','lastFrame','traceback','localMarks','districtMarks')},ensure_ascii=False)[:1900],flush=True)
 emit({'kind':'metadata','assembly':meta,'modelSHA':sha((here/'model-result.json').read_bytes()),'method':'Exact legal model histories (dead separately controlled), true native browser touch/actual production receipts/mark arguments, virtual clock feature correctness only. No images.'})
 with sync_playwright() as pw:
  br=pw.chromium.launch(executable_path=str(chrome),args=['--no-sandbox','--disable-gpu-shader-disk-cache','--disable-cache','--disk-cache-size=1','--media-cache-size=1'])
  try:
   for w,h in [(320,568),(390,844)]:
    if A.width and w!=A.width:continue
    for fix in model['results']:
     if A.case and A.case!=fix['spec']['id']:continue
     if A.skip_economy390 and w==390 and fix['spec']['id']=='economy':continue
     if not A.case and fix['spec']['id'] in ('reserveRelease','legacy','noActivation') and w==320:continue
     emit(run(br,w,h,fix))
  finally:br.close()
