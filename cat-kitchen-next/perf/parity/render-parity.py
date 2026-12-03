"""Stage5 geometry/draw parity diagnostic ONLY, never a performance benchmark.
Normal native game entry and touches; lawful model-created save fixtures.
A single render-only observation may fix the visual clock/phase, with rules tick
skipped and originals restored after it. No live rule/state mutation, screenshot,
pixel read, image file, persisted HTML, product change or remote transfer.

Candidate source/manifest and raw-function names must be supplied after review.
Do not run concurrently with central benchmark; use only approved QA windows.
"""
from pathlib import Path
import argparse,hashlib,json,runpy,re,subprocess,traceback,math,itertools
from playwright.sync_api import sync_playwright
D=Path(__file__).resolve().parent; ROOT=D.parents[2]; NEXT=ROOT/'kitchen-next-20261203'; R=ROOT/'R50-restored-clean'
P=argparse.ArgumentParser();P.add_argument('--log',required=True,type=Path)
P.add_argument('--candidate-builder',type=Path);P.add_argument('--candidate-args-json');P.add_argument('--candidate-manifest',type=Path)
P.add_argument('--candidate-adapter',type=Path);P.add_argument('--candidate-module',type=Path);P.add_argument('--adapter-function',default='adapt_screen')
for k in ['screen','rules','entry','host','native']:P.add_argument('--expected-'+k,required=True)
P.add_argument('--candidate-foot-raw',required=True);P.add_argument('--candidate-size-raw',required=True)
P.add_argument('--fixture-script',type=Path,default=NEXT/'restore-git-ui-8f2ad82/ui/combat-labels/legal-label-fixtures.js')
P.add_argument('--width',type=int,choices=[320,390]);P.add_argument('--case');P.add_argument('--matrix',action='store_true');P.add_argument('--compare-full',action='store_true',help='Treat even unrelated static/poster canvas ops as strict parity gates')
A=P.parse_args(); sha=lambda x:hashlib.sha256(x if isinstance(x,bytes) else x.encode()).hexdigest(); jsha=lambda x:sha(json.dumps(x,ensure_ascii=False,separators=(',',':'),allow_nan=False))
OLD={'screenSHA256':'7cee8b97974abf0dd0cbe8860ad717c090483c688ba29a4fd380e1e0feacd3bd','rulesSHA256':'7537a8f6e987cffa7710d91b419e00c2a67ee67d83ffef019a06b5672eff7de9','entrySHA256':'8b90c281626eb13c356b8fe900c8aec272e1e6a45588e47420518321fcd1f639','hostSHA256':'70d902fdb745b0a5f9c6cdb092fca52fe9e0f4ef49479030eb92c3bcef203fe8','nativeSHA256':'85e25247a37aec1f8192cada95454fbfa60b1cf58ac8bcedd0dd4c235812e881'}
C=NEXT/'restore-git-ui-8f2ad82'; G=NEXT/'restore-git-game-22c99c9'

def assembly():
 html,m,s=runpy.run_path(str(G/'assemble-game.py'))['build_sources'](R,C,G)
 assert all(m[k]==v for k,v in OLD.items()),'Not the approved Stage4 baseline'
 if A.candidate_builder:
  assert A.candidate_args_json and not A.candidate_adapter
  args=[Path(x) for x in json.loads(A.candidate_args_json)]
  kw={'manifest':json.loads(A.candidate_manifest.read_text())} if A.candidate_manifest else {}
  new,n,t=runpy.run_path(str(A.candidate_builder))['build_sources'](*args,**kw)
 else:
  assert A.candidate_adapter and A.candidate_module and not A.candidate_builder
  mod=A.candidate_module.read_text(); adapter=A.candidate_adapter
  if adapter.suffix=='.py':screen=runpy.run_path(str(adapter))[A.adapter_function](s['screen'],mod)
  else:
   node='const fs=require("node:fs"),a=require(process.argv[1])[process.argv[2]];process.stdout.write(a(fs.readFileSync(0,"utf8"),fs.readFileSync(process.argv[3],"utf8")))'
   screen=subprocess.run(['node','-e',node,str(adapter.resolve()),A.adapter_function,str(A.candidate_module.resolve())],input=s['screen'],text=True,capture_output=True,check=True).stdout
  t={**s,'screen':screen};new=html.replace(s['screen'],screen,1);n={**m,'screenSHA256':sha(screen),'entrySHA256':sha(new)}
 for k in ('screen','rules','entry','host','native'):
  assert n[k+'SHA256']==getattr(A,'expected_'+k),(k,n[k+'SHA256'])
 assert t['rules']==s['rules'],'Rendering parity runner does not approve rule changes'
 assert t['host']==s['host'] and t['native']==s['native'],'Rendering parity runner requires identical hosts and quality defaults'
 return [(html,m,s),(new,n,t)]

# Capture only logical geometry/API commands, never canvas pixels or source image bytes.
# The full main-canvas trace is retained only in memory until paired comparison.
# JSON output carries hashes, exact important draw calls, and first mismatch records.
HOOK=r"""(()=>{
 const C=CanvasRenderingContext2D.prototype,P=Array.prototype.push;
 const Q=window.qaParity={request:null,active:false,scope:[],ops:[],scoped:[],counts:{},direct:[],result:null,touches:[],ui:null};
 const main=g=>g.canvas===document.querySelector('canvas');
 Q.count=k=>{if(Q.active)Q.counts[k]=(Q.counts[k]||0)+1;};
 Q.record=(k,args)=>{if(Q.active)P.call(Q.direct,{scope:[...Q.scope],k,args:Array.from(args)});};
 Q.wrapStart=(k)=>{if(Q.active)Q.scope.push(k);};Q.wrapEnd=()=>{if(Q.active)Q.scope.pop();};
 Q.begin=q=>{Q.active=true;Q.scope=[];Q.ops=[];Q.scoped=[];Q.counts={};Q.direct=[];Q.before=q;Q.result=null;};
 Q.finish=q=>{Q.result={before:Q.before,after:q,ops:Q.ops,scoped:Q.scoped,counts:Q.counts,direct:Q.direct};Q.active=false;Q.scope=[];Q.request=null;};
 const mt=g=>{const m=g.getTransform();return [m.a,m.b,m.c,m.d,m.e,m.f];};
 const style=g=>[String(g.fillStyle),String(g.strokeStyle),g.globalAlpha,g.globalCompositeOperation,g.lineWidth,g.lineCap,g.lineJoin,g.shadowBlur,g.shadowOffsetX,g.shadowOffsetY,String(g.shadowColor),g.font,g.textAlign,g.textBaseline,g.imageSmoothingEnabled,g.imageSmoothingQuality,g.getLineDash?.()||[]];
 const imageKey=i=>{if(typeof assets!=='undefined'){const k=Object.keys(assets).find(k=>assets[k]===i);if(k)return k;}return 'anonymous:'+String(i?.constructor?.name||'image')+':'+String(i?.naturalWidth||i?.width||0)+'x'+String(i?.naturalHeight||i?.height||0);};
 const push=(g,k,args)=>{
  const q={k,args:Array.from(args),matrix:mt(g),scope:[...Q.scope]};
  if(['fill','stroke','fillText','strokeText','fillRect','strokeRect','drawImage'].includes(k))q.style=style(g);
  P.call(Q.ops,q);if(Q.scope.length)P.call(Q.scoped,q);
 };
 for(const k of ['save','restore','beginPath','closePath','moveTo','lineTo','arc','arcTo','ellipse','rect','roundRect','bezierCurveTo','quadraticCurveTo','clip','fill','stroke','fillRect','strokeRect','clearRect','fillText','strokeText','translate','scale','rotate','transform','setTransform','resetTransform','setLineDash','drawImage']){
  const fn=C[k];if(typeof fn!=='function')continue;
  C[k]=function(...a){if(Q.active&&main(this)){
    // Path2D/DOMMatrix overloads are deliberately represented by type, not
    // interrogated or rasterized. A nonnumeric overload cannot imply pixel proof.
    const clean=x=>x===null||['string','number','boolean'].includes(typeof x)?x:Array.isArray(x)?x.map(clean):x&&['a','b','c','d','e','f'].every(y=>Number.isFinite(x[y]))?['matrix',x.a,x.b,x.c,x.d,x.e,x.f]:'object:'+String(x?.constructor?.name||typeof x);
    push(this,k,k==='drawImage'?[imageKey(a[0]),...a.slice(1).map(clean)]:a.map(clean));
   }return Reflect.apply(fn,this,a);};
 }
 // Regular labels/targets are captured independently to drive the actual touch path.
 const fr=C.fillRect,ft=C.fillText;window.qaTouchFrame={labels:[],targets:[],active:null};
 function rect(g,x,y,w,h){const m=g.getTransform(),b=g.canvas.getBoundingClientRect(),kx=b.width/g.canvas.width,ky=b.height/g.canvas.height;return {x:b.x+(m.a*x+m.c*y+m.e)*kx,y:b.y+(m.b*x+m.d*y+m.f)*ky,w:Math.abs(m.a*w)*kx,h:Math.abs(m.d*h)*ky};}
 C.fillRect=function(x,y,w,h){if(main(this)&&x===0&&y===0&&w===this.canvas.width&&h===this.canvas.height)qaTouchFrame={labels:[],targets:[],active:null};return fr.call(this,x,y,w,h);};
 C.fillText=function(t,x,y,...a){if(main(this)){const n=Math.min(this.measureText(t).width,a[0]??Infinity),cx=x+(this.textAlign==='center'?-n/2:['right','end'].includes(this.textAlign)?-n:0),f=parseFloat((this.font.match(/[0-9.]+px/)||['0'])[0]);P.call(qaTouchFrame.labels,{t:String(t),...rect(this,cx,y,n,f)});}return ft.call(this,t,x,y,...a);};
 Array.prototype.push=function(...a){const q=a[0];if(a.length===1&&q&&typeof q.fn==='function'&&['x','y','w','h'].every(k=>Number.isFinite(q[k]))){const c=document.querySelector('canvas');if(c){if(qaTouchFrame.active!==this){qaTouchFrame.active=this;qaTouchFrame.targets=[];}P.call(qaTouchFrame.targets,{...rect(c.getContext('2d'),q.x,q.y,q.w,q.h),custom:typeof q.hit==='function'});}}return P.apply(this,a);};
 document.addEventListener('pointerup',e=>P.call(Q.touches,{trusted:e.isTrusted,type:e.pointerType}),true);
})();"""

def instrument(src,foot_raw,size_raw):
 # Exact-source changes in memory for QA only. Abort if a reviewed candidate
 # changes these anchors; don't infer or edit unknown production structures.
 def edit(a,b):
  nonlocal src
  assert src.count(a)==1,('ambiguous/exact anchor',a[:100]);src=src.replace(a,b,1)
 def find(name):
  q=list(re.finditer(r'(?m)^\s*function '+re.escape(name)+r'\(',src));assert len(q)==1,name
  start=q[0].start();head=src.index('){',q[0].end())+2
  return start,head
 def entry(name,js):
  nonlocal src
  _,head=find(name);src=src[:head]+js+src[head:]
 # Only structure whose screen host style has a one-space closing brace is
 # scope-wrapped. Candidate adapters that change this syntax require re-review.
 def scope(name):
  nonlocal src
  _,head=find(name);match=re.search(r'\n }(?=\n)',src[head:]);assert match,name;end=head+match.start()+2
  src=src[:head]+f"const qaScope_{name}=window.qaParity.active;if(qaScope_{name})window.qaParity.wrapStart('{name}');try{{"+src[head:end]+f"}}finally{{if(qaScope_{name})window.qaParity.wrapEnd();}}"+src[end:]
 # All affected stage regions: bodies and badges, gun aim/flight, terminal receipt,
 # travel actor ordering. Nested traces are recorded once with stack metadata.
 for name in ('defenseCrowd48','body','paintCombatLabel','gunArt','drawFlights','terminalReceipt','trailTravelActors45'):
  scope(name)
 entry(foot_raw,"if(window.qaParity.active)window.qaParity.count('footRaw');")
 entry(size_raw,"if(window.qaParity.active)window.qaParity.count('sizeRaw');")
 entry('body',"if(window.qaParity.active)window.qaParity.record('body',[kind,pose,x,foot,size,face,walking,motion]);")
 entry('paintCombatLabel',"if(window.qaParity.active)window.qaParity.record('label',[label,rect]);")
 entry('panel',"if(window.qaParity.active&&window.qaParity.scope.length)window.qaParity.record('panel',[x,y,w,h,color,r]);")
 # Capture actual projection and real state/selection/layout metadata at frame time.
 entry('defenseCrowd48',"if(window.qaParity.active){const a=project({x:0,y:0}),b=project({x:1,y:1});window.qaParity.record('project',[a,b,project.z,project.zy??null,!!project.portrait49]);}")
 edit('function draw(now){','''function draw(now){
  const qaFixed=window.qaParity.request;
  const qaOld=qaFixed?{clock,phase,last}:null;
  if(qaFixed){clock=qaFixed.clock;now=qaFixed.phase;window.qaParity.begin({clock,phase:now,t:s.t,status:s.status,state:JSON.stringify(s),stored:localStorage.getItem('kitchen-room-v1'),page,room,contactCount:contactActors48.size});}
 ''')
 edit("if(page==='night'&&s.night?.result==='live'&&last!==null&&!nightPaused){","if(!qaFixed&&page==='night'&&s.night?.result==='live'&&last!==null&&!nightPaused){")
 edit("if((page==='live'||page==='workshop'||page==='district')&&last!==null&&!scenePaused){","if(!qaFixed&&(page==='live'||page==='workshop'||page==='district')&&last!==null&&!scenePaused){")
 # Phase clock and last are restored; the actual rule envelope must not change.
 # Motion memo candidate has the exact reviewed try/finally wrapper; insert
 # the diagnostic observation before its cleanup, without changing it.
 mark='g.restore();env.frame(draw);' if foot_raw=='stagedFoot48' else 'g.restore();\n  }finally{renderGeometryMemo5.end();}\n  env.frame(draw);'
 edit(mark,'''window.qaParity.ui={page,room,t:s.t,clock,phase,sceneTop,sceneBottom,viewH,drawer:sceneDrawer?{kind:sceneDrawer.kind,slot:sceneDrawer.slot}:null,contactCount:contactActors48.size};
  if(qaFixed){window.qaParity.finish({clock,phase,t:s.t,status:s.status,state:JSON.stringify(s),stored:localStorage.getItem('kitchen-room-v1'),page,room,clip:[0,sceneTop,360,sceneBottom-sceneTop],contactCount:contactActors48.size,targets:buttons.map(b=>({x:b.x,y:b.y,w:b.w,h:b.h,custom:!!b.hit}))});phase=qaOld.phase;clock=qaOld.clock;last=qaOld.last;}
  '''+mark)
 # Parser-only syntax check; no execution of generated screen or HTML.
 subprocess.run(['node','--check'],input=src,text=True,capture_output=True,check=True)
 return src

URL='http://stage5-parity.invalid/play.html';CHROME=ROOT/'R49-browser-test/chrome-headless-shell-linux64/chrome-headless-shell'

def run(br,html,fixture,w,variant):
 h=568 if w==320 else 844; state=json.dumps(fixture['state'],ensure_ascii=False,separators=(',',':'))
 out={'variant':variant,'viewport':[w,h],'spec':fixture['spec'],'fixtureSHA':sha(state),'actions':[],'frames':[],'errors':[],'success':False};p=br.new_page(viewport={'width':w,'height':h},device_scale_factor=2,has_touch=True)
 p.route('**/*',lambda r:r.fulfill(status=200,content_type='text/html;charset=utf-8',body=html) if r.request.url==URL else r.abort())
 p.add_init_script("localStorage.setItem('kitchen-room-v1',"+json.dumps(state)+");"+HOOK);p.on('pageerror',lambda e:out['errors'].append(str(e)))
 try:
  p.goto(URL,wait_until='load');p.wait_for_function('Object.values(assets).every(a=>a.naturalWidth)');p.clock.install();p.clock.pause_at(p.evaluate('Date.now()/1000')+.25);p.clock.run_for(100)
  def f():return p.evaluate('({labels:qaTouchFrame.labels,targets:qaTouchFrame.targets,ui:qaParity.ui})')
  def names():return [x['t'] for x in f()['labels']]
  def tap(x,y,label):
   p.touchscreen.tap(x,y);p.clock.run_for(34);out['actions'].append({'label':label,'xy':[x,y]})
  def click(text):
   v=f();ls=[q for q in v['labels'] if q['t']==text];assert ls,(text,names());q=ls[-1];x=q['x']+q['w']/2;y=q['y']-q['h']*.35
   ts=[r for r in v['targets'] if r['x']<=x<r['x']+r['w'] and r['y']<=y<r['y']+r['h']];assert ts,(text,q,v['targets']);r=min(ts,key=lambda z:z['w']*z['h']);tap(r['x']+r['w']/2,r['y']+r['h']/2,text)
  def snap(tag,clocks=(0,165,500,999)):
   for cl in clocks:
    # Same arbitrary phase per paired render. No rule update is permitted;
    # read/save envelopes must remain byte-identical across this observation.
    ph=100000+cl
    p.evaluate('(q)=>{qaParity.result=null;qaParity.request=q}',{'clock':cl,'phase':ph})
    for _ in range(4):
     p.clock.run_for(17)
     if p.evaluate('!!qaParity.result'):break
    q=p.evaluate('qaParity.result');assert q is not None,'no diagnostic frame';q['tag']=tag;q['clockRequested']=cl
    assert q['before']['state']==q['after']['state'] and q['before']['stored']==q['after']['stored'],'render changed rule/save envelope'
    assert q['before']['t']==q['after']['t'] and q['after']['clock']==cl and q['after']['phase']==ph
    assert not p.evaluate('qaParity.active')
    out['frames'].append(q)
  click('继续守厨房');assert f()['ui']['page']=='workshop';snap('workshop')
  click('总图');assert f()['ui']['page']=='district'
  if '全览' in names():click('全览')
  snap('district fit');click('＋');click('＋');snap('district enlarged edge')
  if '全览' in names():click('全览')
  # Native tap actual world room rect identified by projected room target at fit.
  room=fixture['spec']['room'];v=f();ts=[q for q in v['targets'] if not q['custom'] and q['w']>50 and q['h']>60];assert len(ts)==4,(names(),ts)
  q=ts[room];tap(q['x']+q['w']/2,q['y']+q['h']/2,'actual own room');assert f()['ui']['page']=='workshop';snap('return workshop',(165,))
  # Native actual slot point, not injected UI state.
  v=f();ts=[q for q in v['targets'] if q['custom']];assert ts;q=ts[0];tap(q['x']+q['w']/2,q['y']+q['h']/2,'actual device0');assert f()['ui']['drawer'] and f()['ui']['drawer']['slot']==0;snap('device drawer',(165,))
  # Contact phase is tested only if the actual deterministic next rules tick
  # emits a contact actor via existing UI. No fabricated contact, HP or cat.
  t=f()['ui']['t'];
  for _ in range(9):
   p.clock.fast_forward(220)
   if f()['ui']['t']>t:break
  contact=f()['ui']['contactCount'];out['actualNextTickContactCount']=contact
  if contact>0:snap('lawful next tick contact',(0,165,500))
  out['trustedTouch']=p.evaluate('qaParity.touches');assert len(out['trustedTouch'])==len(out['actions']) and all(q['trusted'] and q['type']=='touch' for q in out['trustedTouch']);out['success']=not out['errors']
 except Exception as exc:
  out['error']=str(exc)[:1500];out['traceback']=traceback.format_exc()[-1800:]
 finally:p.close()
 return out

def first(a,b):
 for i,(x,y) in enumerate(zip(a,b)):
  if x!=y:return {'index':i,'baseline':x,'candidate':y}
 return None if len(a)==len(b) else {'lengths':[len(a),len(b)]}

def summary(q):
 if not q:return None
 def side(v):return {k:(sha(v[k]) if k in ('state','stored') and v[k] is not None else v[k]) for k in v if k!='targets'}
 return {'tag':q['tag'],'clock':q['clockRequested'],'before':side(q['before']),'after':side(q['after']),'targetSHA':jsha(q['after']['targets']),'counts':q['counts'],'opCount':len(q['ops']),'scopeCount':len(q['scoped']),'opSHA':jsha(q['ops']),'scopeSHA':jsha(q['scoped']),'directSHA':jsha(q['direct']),
         'importantCommands':[z for z in q['scoped'] if z['k'] in ('drawImage','fillText','strokeText')],
         'directBodyLabelProject':[z for z in q['direct'] if z['k'] in ('body','label','project')]}

def compare(a,b):
 frames=[];all_equal=a['success'] and b['success'] and a['fixtureSHA']==b['fixtureSHA'] and a['actions']==b['actions'] and len(a['frames'])==len(b['frames'])
 for x,y in itertools.zip_longest(a['frames'],b['frames']):
  if not x or not y:frames.append({'missingFrame':True,'baseline':summary(x),'candidate':summary(y)});all_equal=False;continue
  meta=x['tag']==y['tag'] and x['clockRequested']==y['clockRequested'] and x['before']==y['before'] and x['after']==y['after']
  direct=x['direct']==y['direct'];scoped=x['scoped']==y['scoped'];full=x['ops']==y['ops'];gate=meta and direct and scoped and (full if A.compare_full else True)
  all_equal=all_equal and gate
  frames.append({'samePhaseStateTargets':meta,'directEqual':direct,'scopedEqual':scoped,'fullEqual':full,'directMismatch':first(x['direct'],y['direct']),'scopeMismatch':first(x['scoped'],y['scoped']),'fullMismatch':first(x['ops'],y['ops']),'baseline':summary(x),'candidate':summary(y)})
 return {'kind':'pair','viewport':a['viewport'],'spec':a['spec'],'fixtureSHA':a['fixtureSHA'],'allEqual':all_equal,'baseline':{k:v for k,v in a.items() if k!='frames'},'candidate':{k:v for k,v in b.items() if k!='frames'},'frames':frames}

# Never print or save complete assembled HTML, old assets, or screenshot bytes.
assert A.log.resolve().parent==D and A.log.suffix=='.jsonl'
variants=assembly();fixtureInput=(R/'wechat/trail.js').read_text()+'\n'+variants[0][2]['rules'];fixtures=json.loads(subprocess.run(['node',str(A.fixture_script.resolve())],input=fixtureInput,text=True,capture_output=True,check=True).stdout)
probes=[]
for j,(html,m,s) in enumerate(variants):
 rawnames=('stagedFoot48','actorSize48') if j==0 else (A.candidate_foot_raw,A.candidate_size_raw)
 probe=instrument(s['screen'],*rawnames);probes.append((html.replace(s['screen'],probe,1),m,sha(probe+HOOK)))
# Default narrow representative pair, broader matrix only if explicitly approved.
requested=[(320,'twelve'),(390,'edge-danger-six')]
if A.matrix:requested=[(w,f['spec']['id']) for w in (320,390) for f in fixtures]
if A.case:requested=[(w,A.case) for w in ([A.width] if A.width else (320,390))]
elif A.width:requested=[v for v in requested if v[0]==A.width]
with A.log.open('x',encoding='utf8') as lp:
 def emit(d):lp.write(json.dumps(d,ensure_ascii=False,separators=(',',':'),allow_nan=False)+'\n');lp.flush()
 emit({'kind':'source','baseline':probes[0][1],'candidate':probes[1][1],'probeHashes':[v[2] for v in probes],'fixtureScriptSHA':sha(A.fixture_script.read_bytes()),'diagnosticOnly':True,'fixedRenderOnly':True,'notPerf':True})
 with sync_playwright() as pw:
  br=pw.chromium.launch(executable_path=str(CHROME),args=['--no-sandbox','--disable-dev-shm-usage','--disk-cache-size=1','--media-cache-size=1'])
  try:
   for w,k in requested:
    fixture=next(f for f in fixtures if f['spec']['id']==k);a=run(br,probes[0][0],fixture,w,'baseline');b=run(br,probes[1][0],fixture,w,'candidate');pair=compare(a,b);emit(pair);print(w,k,pair['allEqual'],a.get('error',''),b.get('error',''),flush=True)
  finally:br.close()
