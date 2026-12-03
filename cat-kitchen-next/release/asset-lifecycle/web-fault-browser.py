"""Actual H5 native touch, observed real image/media events plus controlled
fault injections. No media output; exact entry held only in memory."""
import argparse,json,hashlib,runpy,re,traceback
from pathlib import Path
from playwright.sync_api import sync_playwright
P=argparse.ArgumentParser();P.add_argument('--log',type=Path,required=True);P.add_argument('--candidate',action='store_true');P.add_argument('--width',type=int,choices=[320,390]);P.add_argument('--case',choices=['image','audio-sync','audio-decode']);A=P.parse_args()
here=Path(__file__).resolve().parent;root=here.parents[2];base=root/'R50-restored-clean';checkout=here.parents[1]/'restore-git-ui-8f2ad82';game=here.parents[1]/'restore-git-game-22c99c9'
html,meta,parts=runpy.run_path(str(game/'assemble-game.py'))['build_sources'](base,checkout,game)
sha=lambda v:hashlib.sha256(v if isinstance(v,bytes) else v.encode()).hexdigest()
assert meta['hostSHA256']=='70d902fdb745b0a5f9c6cdb092fca52fe9e0f4ef49479030eb92c3bcef203fe8' and meta['nativeSHA256']=='85e25247a37aec1f8192cada95454fbfa60b1cf58ac8bcedd0dd4c235812e881'
if A.candidate:
 ad=runpy.run_path(str(here/'r50-asset-lifecycle.py'));src=(here/'asset-lifecycle.js').read_text()
 host=ad['adapt_host'](parts['host'],src)
 html=html.replace(parts['host'],host,1);meta.update(hostSHA256=sha(host),entrySHA256=sha(html),entryBytes=len(html.encode()))
 # Exact same 45 original embedded media strings, same order, no output.
 media=re.compile(r"data:[^;,\s\'\"]+;base64,[A-Za-z0-9+/=]+")
 assert len(media.findall(parts['host']))==45 and media.findall(parts['host'])==media.findall(host)
html=html.encode();URL='http://r50-asset-fault.invalid/play.html';chrome=root/'R49-browser-test/chrome-headless-shell-linux64/chrome-headless-shell'
HOOK=(root/'kitchen-next-20261203/qa-natural/recovered-natural.py').read_text().split('HOOK=r"""',1)[1].split('"""',1)[0]
FAULT=r"""(caseName=>{
 const I=HTMLImageElement.prototype,M=HTMLMediaElement.prototype,NativeAudio=window.Audio;
 const ids=new WeakMap(),imageEvents=[],audioEvents=[],mediaCalls=[];let imgN=0,audN=0,imgOriginal=null,audOriginal=null,imgAttempts=0,audAttempts=0,armed=false;
 const src=Object.getOwnPropertyDescriptor(I,'src');
 Object.defineProperty(I,'src',{...src,set(value){
  let n=ids.get(this);if(!n){n=++imgN;ids.set(this,n)}
  if(caseName==='image'&&n===10&&imgOriginal===null)imgOriginal=value;
  const target=caseName==='image'&&value===imgOriginal;
  if(target){const attempt=++imgAttempts;imageEvents.push({type:'assign',attempt,id:n});
   this.addEventListener('load',()=>imageEvents.push({type:'load',attempt,id:n,width:this.naturalWidth}),{once:true});
   this.addEventListener('error',()=>imageEvents.push({type:'error',attempt,id:n,width:this.naturalWidth}),{once:true});
   if(attempt===1)return src.set.call(this,'data:image/png;base64,AAAA');
  }return src.set.call(this,value);
 }});
 function AudioProbe(value){
  const n=++audN;if(caseName==='audio-decode'&&n===2&&audOriginal===null)audOriginal=value;
  const target=caseName==='audio-decode'&&value===audOriginal;
  const attempt=target?++audAttempts:0;
  const a=new NativeAudio(target&&attempt===1?'data:audio/wav;base64,AAAA':value);
  if(target){audioEvents.push({type:'create',attempt,id:n});a.addEventListener('error',()=>audioEvents.push({type:'error',attempt,id:n,code:a.error?.code??null}),{once:true});}
  return a;
 }
 AudioProbe.prototype=NativeAudio.prototype;Object.setPrototypeOf(AudioProbe,NativeAudio);window.Audio=AudioProbe;
 const name=a=>{try{return Object.keys(cues).find(k=>cues[k]===a)||'other'}catch{return 'unknown'}};
 const current=Object.getOwnPropertyDescriptor(M,'currentTime');
 Object.defineProperty(M,'currentTime',{...current,set(v){
  if(caseName==='audio-sync'&&armed&&name(this)==='buy'){armed=false;mediaCalls.push({type:'syntheticSetterThrow',name:'buy'});throw new DOMException('QA injected currentTime failure','InvalidStateError')}
  return current.set.call(this,v);
 }});
 const play=M.play,pause=M.pause;M.play=function(...a){
  const n=name(this);mediaCalls.push({type:'play',name:n,paused:this.paused,error:this.error?.code??null});
  let p;try{p=play.apply(this,a)}catch(e){mediaCalls.push({type:'throw',name:n,error:e.name});throw e}
  p?.then?.(()=>mediaCalls.push({type:'resolved',name:n,paused:this.paused}),e=>mediaCalls.push({type:'rejected',name:n,error:e.name}));
  return p;
 };M.pause=function(...a){mediaCalls.push({type:'pause',name:name(this)});return pause.apply(this,a)};
 window.qaFault={arm(){armed=true},data(){return {imageEvents:imageEvents.slice(),audioEvents:audioEvents.slice(),mediaCalls:mediaCalls.slice(),imgAttempts,audAttempts,
  imageTarget:typeof assets!=='undefined'?assets.catMotion41?.naturalWidth??0:null,buy:typeof cues!=='undefined'?{paused:cues.buy?.paused??null,time:cues.buy?.currentTime??null,error:cues.buy?.error?.code??null}:null}}};
})(%s)"""
def run(br,w,h,case):
 ctx=br.new_context(viewport={'width':w,'height':h},device_scale_factor=2,has_touch=True);ctx.add_init_script(HOOK+';'+(FAULT%json.dumps(case)))
 ctx.route('**/*',lambda r:r.fulfill(status=200,content_type='text/html;charset=utf-8',body=html) if r.request.url==URL else r.abort())
 p=ctx.new_page();errors=[];p.on('pageerror',lambda e:errors.append(str(e)));o={'viewport':[w,h],'case':case,'steps':[],'trustedTouches':0,'touches':0,'syntheticFaultOnly':True}
 try:
  def raw():return p.evaluate("localStorage.getItem('kitchen-room-v1')")
  def state():return json.loads(raw()) if raw() else None
  def fault():return p.evaluate('qaFault.data()')
  def frame():return p.evaluate('({labels:naturalFrame.labels,targets:naturalFrame.targets})')
  def names():return [v['t'] for v in frame()['labels']]
  def nap(ms):
   while ms:
    n=min(ms,180);p.clock.fast_forward(n);ms-=n
  def snap(tag,extra={}):
   o['steps'].append({'tag':tag,'rawSHA':sha(raw()) if raw() else None,'state':state(),'fault':fault(),'labels':names(),**extra})
  def center(q,ms=45):
   p.touchscreen.tap(q['x']+q['w']/2,q['y']+q['h']/2);o['touches']+=1
   if ms:p.clock.run_for(ms)
  def click(label,ms=45):
   fr=frame();q=[v for v in fr['labels'] if v['t']==label][-1];x=q['x']+q['w']/2;y=q['y']-q['h']*.35
   ts=[t for t in fr['targets'] if t['x']<=x<t['x']+t['w'] and t['y']<=y<t['y']+t['h']]
   assert ts,(label,q);center(min(ts,key=lambda t:t['w']*t['h']),ms)
  def boot(reload=False):
   if reload:o['trustedTouches']+=p.evaluate('naturalTouches.filter(v=>v.trusted&&v.type==="touch").length');p.reload(wait_until='domcontentloaded')
   else:p.goto(URL,wait_until='domcontentloaded')
   p.wait_for_function("Object.entries(assets).every(([k,v])=>k==='catMotion41'||v.naturalWidth>0)",timeout=25000)
  boot()
  if case=='image':
   p.wait_for_function("qaFault.data().imageEvents.some(x=>x.type==='error')",timeout=12000);snap('actual image error')
   p.evaluate("window.dispatchEvent(new Event('offline'));window.dispatchEvent(new Event('online'))")
   p.wait_for_timeout(2600)
   snap('after controlled online and backoff')
   v=fault();o['imageAttempts']=v['imgAttempts'];o['imageRecovered']=v['imageTarget']>0
   if A.candidate:assert o['imageRecovered'] and v['imgAttempts']==2
   else:assert not o['imageRecovered'] and v['imgAttempts']==1
  if case=='audio-decode':
   p.wait_for_function("qaFault.data().audioEvents.some(x=>x.type==='error')",timeout=10000);snap('actual audio preload media error')
   assert not any(v['type']=='play' for v in fault()['mediaCalls'])
  p.clock.install();p.clock.pause_at(p.evaluate('Date.now()/1000')+.2);p.clock.run_for(100)
  assert raw() is None;click('开始守灶');click('新手');click('选房入座')
  rs=[r for r in frame()['targets'] if not r['custom'] and r['w']>60 and r['h']>70];assert len(rs)==4;center(rs[3])
  for _ in range(80):
   if state()['status']=='live':break
   nap(100)
  nap(70);assert state()['status']=='live' and state()['player']==3 and state()['t']==0
  snap('actual fresh live seat')
  # Observe actual successful rule mutation before sound/dispatch save. No
  # mutation by observer, no state injection and no bypass of UI confirmation.
  p.evaluate("""(()=>{const old=Rules.build;window.qaRuleCommit=null;Rules.build=function(...a){const yes=old.apply(this,a);if(yes)qaRuleCommit=JSON.parse(JSON.stringify(a[0]));return yes}})()""")
  j=p.evaluate('r=>r.floor.findIndex((_,j)=>Rules.nearDoor(r,j))',state()['rooms'][3]);tiles=[t for t in frame()['targets'] if t['custom']];assert len(tiles)==len(state()['rooms'][3]['slots'])
  center(tiles[j]);click('喷水器');old=raw();assert state()['rooms'][3]['food']==50 and not state()['rooms'][3]['slots'][j]
  if case=='audio-sync':p.evaluate('qaFault.arm()')
  click('建造 27',16)
  commit=p.evaluate('qaRuleCommit');assert commit and commit['rooms'][3]['food']==23 and commit['rooms'][3]['slots'][j]['type']=='spray'
  o['ruleCommitObserved']=True;o['savedSameBeat']=bool(state()['rooms'][3]['slots'][j] and state()['rooms'][3]['slots'][j]['type']=='spray')
  snap('actual commit after injected fault',{'committedFood':commit['rooms'][3]['food'],'rawBeforeSHA':sha(old)})
  if case=='audio-sync' and not A.candidate:
   assert not o['savedSameBeat'] and raw()==old and any('QA injected currentTime failure' in e for e in errors)
   # Orderly reload may fire visibility hide and save the already committed
   # in-memory game. Do not claim loss; same-beat save was definitely skipped.
   boot(True);slotAfter=state()['rooms'][3]['slots'][j]
   o['orderlyReloadRecovered']=bool(slotAfter and slotAfter['type']=='spray')
   snap('actual orderly reload (may save via hide)',{'beforeSHA':sha(old),'recovered':o['orderlyReloadRecovered']})
  else:
   assert o['savedSameBeat'] and state()['rooms'][3]['food']==23
   # Allow bounded recovery cooldown; do a real lawful new cue, not replay.
   nap(1200);s=state();hp=str(s['rooms'][3]['hp'])+'/65';click(hp)
   price=p.evaluate('r=>Rules.stoveCost(r)',s['rooms'][3]);click('灶台升级 '+str(price),16)
   assert state()['rooms'][3]['stove']==2;snap('next actual legitimate buy cue')
   p.wait_for_timeout(250)
   snap('media promises settled')
   if A.candidate:
    assert not errors and any(z['type']=='resolved' and z['name']=='buy' for z in fault()['mediaCalls'])
    if case=='audio-decode':assert fault()['audAttempts']==2 and fault()['buy']['error'] is None
   elif case=='audio-decode':
    assert fault()['audAttempts']==1 and fault()['buy']['error'] is not None
  o['trustedTouches']+=p.evaluate('naturalTouches.filter(v=>v.trusted&&v.type==="touch").length');assert o['trustedTouches']==o['touches']
  o['passed']=True
 except Exception as e:
  o.update(passed=False,error=str(e)[:1500],traceback=traceback.format_exc()[-2300:])
  try:o['lastFault']=fault();o['lastLabels']=names();o['lastState']=state()
  except Exception:pass
 finally:o['pageErrors']=errors;ctx.close()
 return o
with A.log.open('x',encoding='utf8') as f:
 def emit(v):f.write(json.dumps(v,ensure_ascii=False)+'\n');f.flush();print(json.dumps({k:x for k,x in v.items() if k not in ['steps','lastState','lastFault','traceback']},ensure_ascii=False)[:1800],flush=True)
 emit({'kind':'metadata','assembly':meta,'method':'Actual Chromium H5 native touch, exact source in memory. Controlled one-shot invalid data URI image/audio decoder or currentTime throw, actual browser events/Play promise and save bytes; not a real network or device claim. No media output.'})
 with sync_playwright() as pw:
  br=pw.chromium.launch(executable_path=str(chrome),args=['--no-sandbox','--disable-gpu-shader-disk-cache','--disable-cache','--disk-cache-size=1','--media-cache-size=1'])
  try:
   for w,h in [(320,568),(390,844)]:
    if A.width and A.width!=w:continue
    for case in ['image','audio-sync','audio-decode']:
     if A.case and A.case!=case:continue
     emit(run(br,w,h,case))
  finally:br.close()
