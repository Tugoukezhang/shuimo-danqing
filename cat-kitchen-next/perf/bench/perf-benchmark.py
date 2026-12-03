"""Central Stage5 performance QA. Actual native Chromium rAF/touch only.
Main A/A is normal LIVE on lawful fixed stress histories. Frozen state is a
separate diagnostic, never reported as ordinary game performance."""
from pathlib import Path
import argparse,json,hashlib,runpy,subprocess,statistics,math,os,platform,time,random,traceback,datetime
from playwright.sync_api import sync_playwright
HERE=Path(__file__).resolve().parent;ROOT=HERE.parents[2]
FIXED={
 'screenSHA256':'7cee8b97974abf0dd0cbe8860ad717c090483c688ba29a4fd380e1e0feacd3bd',
 'rulesSHA256':'7537a8f6e987cffa7710d91b419e00c2a67ee67d83ffef019a06b5672eff7de9',
 'entrySHA256':'8b90c281626eb13c356b8fe900c8aec272e1e6a45588e47420518321fcd1f639',
 'hostSHA256':'70d902fdb745b0a5f9c6cdb092fca52fe9e0f4ef49479030eb92c3bcef203fe8',
 'nativeSHA256':'85e25247a37aec1f8192cada95454fbfa60b1cf58ac8bcedd0dd4c235812e881'}
BASE=ROOT/'R50-restored-clean';CHECKOUT=ROOT/'kitchen-next-20261203/restore-git-ui-8f2ad82';GAME=ROOT/'kitchen-next-20261203/restore-git-game-22c99c9'
CHROME=ROOT/'R49-browser-test/chrome-headless-shell-linux64/chrome-headless-shell'
URL='http://r50-stage5-perf.invalid/play.html'
PROBE=(HERE/'probe.js').read_text();sha=lambda x:hashlib.sha256(x if isinstance(x,bytes) else x.encode()).hexdigest()
def canonical(x):return json.dumps(x,sort_keys=True,separators=(',',':'),ensure_ascii=False)
def canonical_sha(raw):return sha(canonical(json.loads(raw) if isinstance(raw,str) else raw))
def attach_probe(screen):
 def edit(a,b):
  nonlocal screen
  if screen.count(a)!=1:raise ValueError('nonunique timing probe anchor: '+a[:100])
  screen=screen.replace(a,b,1)
 edit("KitchenSettingsAudio.keepConfirmedFoyer(saved,s);","KitchenSettingsAudio.keepConfirmedFoyer(saved,s);window.__qaPerf.setReader(()=>JSON.stringify(s));")
 edit("function draw(now){","function draw(now){window.__qaPerf.begin(now);")
 # Off in main live. The diagnostic branch keeps real phase and the same
 # visual cycle but deliberately skips simulation; separate source+log flag.
 edit("clock+=Math.min(250,Math.max(0,now-last));if(clock>=1000)",
      "clock+=Math.min(250,Math.max(0,now-last));if(window.__qaPerf.freeze&&clock>=1000)clock%=1000;if(clock>=1000)")
 edit("if(walkingSheet)motionCell(sheet,0,walkingFrame,-size/2,-size*.96,size);",
      "window.__qaPerf.pose(kind,pose,x,foot,walkingSheet,attackSheet,walkingFrame,attackFrame);if(walkingSheet)motionCell(sheet,0,walkingFrame,-size/2,-size*.96,size);")
 edit("function spriteFX(cell,x,y,size,age){\n  if(age<0||age>=1)return;",
      "function spriteFX(cell,x,y,size,age){\n  if(age<0||age>=1)return;window.__qaPerf.fx(cell);")
 edit("function projectile(x,y,dx,dy,ice,scale=1){","function projectile(x,y,dx,dy,ice,scale=1){window.__qaPerf.projectile();")
 edit("const r=s.rooms[room],world=worlds[room],project=camera(room);",
      "const r=s.rooms[room],world=worlds[room],project=camera(room);window.__qaPerf.camera(project.z,project.zy,room);")
 edit("g.restore();env.frame(draw);",
      "window.__qaPerf.finish(g,buttons,page,page==='night'?nightPaused:scenePaused,room,s,clock,phase,sceneTop,sceneBottom);g.restore();env.frame(draw);")
 return screen
def assemble(candidate_args=None):
 html,meta,parts=runpy.run_path(str(GAME/'assemble-game.py'))['build_sources'](BASE,CHECKOUT,GAME)
 assert all(meta[k]==v for k,v in FIXED.items()) and meta['embeddedMediaChecked']==45 and not meta['savedMedia']
 entries={}
 def make(label,screen,product_entry,expected_screen):
  assert sha(screen)==expected_screen
  probe=attach_probe(screen)
  subprocess.run(['node','--check'],input=probe,text=True,capture_output=True,check=True)
  entry=product_entry.replace(screen,probe,1)
  assert product_entry.count(screen)==1
  entries[label]={'html':entry.encode(),'productEntrySHA':sha(product_entry),'screenSHA':sha(screen),'instrumentedEntrySHA':sha(entry),'instrumentedScreenSHA':sha(probe)}
 make('A',parts['screen'],html,FIXED['screenSHA256'])
 if candidate_args:
  a=candidate_args
  if a.candidate_screen_file:screen=a.candidate_screen_file.read_text()
  else:screen=runpy.run_path(str(a.candidate_adapter))['adapt_screen'](parts['screen'],a.candidate_module.read_text())
  product=html.replace(parts['screen'],screen,1)
  assert sha(product)==a.candidate_entry_sha
  make('B',screen,product,a.candidate_screen_sha)
 return entries,meta
def build_schedule():
 rng=random.Random(20261203)
 configs=[{'width':w,'height':568 if w==320 else 844,'cpu':cpu,'fixture':f} for w in [320,390] for cpu in [1,4] for f in ['six','twelve']]
 rows=[]
 for rep in range(1,4):
  order=list(configs);rng.shuffle(order)
  for i,c in enumerate(order):
   labels=['A0','A1'] if (rep+i)%2 else ['A1','A0']
   for j,label in enumerate(labels):rows.append({**c,'runMode':'live','rep':rep,'pair':f'live-{rep}-{c["width"]}-{c["cpu"]}-{c["fixture"]}','orderInPair':j+1,'label':label,'variant':'A'})
 order=list(configs);rng.shuffle(order)
 for i,c in enumerate(order):
  for j,label in enumerate(['A0','A1'] if i%2==0 else ['A1','A0']):
   rows.append({**c,'runMode':'frozen-diagnostic','rep':1,'pair':f'freeze-{c["width"]}-{c["cpu"]}-{c["fixture"]}','orderInPair':j+1,'label':label,'variant':'A'})
 return rows
def aba_schedule(base):
 # Keep each config/rep fixed; explicit A/B/A order, predetermined
 # workload ordering; optional subset CLI is logged, never post-selection.
 rows=[];seen=set()
 for x in base:
  if x['runMode']!='live' or x['pair'] in seen:continue
  seen.add(x['pair'])
  for j,v in enumerate(['A','B','A']):rows.append({**x,'label':['A-before','B','A-after'][j],'variant':v,'orderInPair':j+1})
 return rows
def qtile(xs,q):
 if not xs:return None
 a=sorted(xs);p=(len(a)-1)*q;i=int(p);return a[i]+(a[min(i+1,len(a)-1)]-a[i])*(p-i)
def metrics(frames):
 ts=[x['ts'] for x in frames];dt=[b-a for a,b in zip(ts,ts[1:])];cb=[x['callbackMs'] for x in frames]
 return {'frameCallbacks':len(frames),'intervalCount':len(dt),'intervalMedianMs':statistics.median(dt) if dt else None,
  'intervalP95Ms':qtile(dt,.95),'intervalP99Ms':qtile(dt,.99),'intervalMaxMs':max(dt) if dt else None,
  'intervalOver33_3':sum(round(v,3)>33.3 for v in dt),'intervalOver50':sum(round(v,3)>50 for v in dt),
  'callbackMedianMs':statistics.median(cb) if cb else None,'callbackP95Ms':qtile(cb,.95),'callbackP99Ms':qtile(cb,.99),'callbackMaxMs':max(cb) if cb else None,
  'callbackOver33_3':sum(round(v,3)>33.3 for v in cb),'callbackOver50':sum(round(v,3)>50 for v in cb),
  'actualLocalMin':min((x['local'] for x in frames),default=None),'actualLocalMax':max((x['local'] for x in frames),default=None),
  'actualTotalMin':min((x['total'] for x in frames),default=None),'actualTotalMax':max((x['total'] for x in frames),default=None),
  'actualFXCalls':sum(x['fx'] for x in frames),'actualProjectileCalls':sum(x['projectiles'] for x in frames),
  'bodyDrawCalls':sum(x['bodyCalls'] for x in frames)}
def host_snapshot():
 def read(p):
  try:return Path(p).read_text().strip()
  except OSError:return None
 return {'utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'loadavg':os.getloadavg(),
  'procLoadavg':read('/proc/loadavg'),'cpuMax':read('/sys/fs/cgroup/cpu.max'),'memoryMax':read('/sys/fs/cgroup/memory.max')}
def target(cap,label):
 labels=[v for v in cap['labels'] if v['t']==label];assert labels,(label,[v['t'] for v in cap['labels']])
 q=labels[-1];x=q['x']+q['w']/2;y=q['y']-q['h']*.35
 ts=[r for r in cap['targets'] if r['x']<=x<r['x']+r['w'] and r['y']<=y<r['y']+r['h']]
 assert ts,(label,q,cap['targets']);return min(ts,key=lambda t:t['w']*t['h'])
def run_sample(pw,row,entry,fixture,warm_ms,duration_ms,profile=False):
 o={**row,'hostBefore':host_snapshot(),'source':{k:v for k,v in entry.items() if k!='html'},'fixtureSHA':fixture['stateSHA256'],'fixtureSpec':fixture['spec'],'seed':fixture['seed'],'profileDiagnostic':profile}
 browser=None;p=None;errors=[]
 try:
  browser=pw.chromium.launch(executable_path=str(CHROME),args=['--no-sandbox','--disable-gpu-shader-disk-cache','--disable-cache','--disk-cache-size=1','--media-cache-size=1'])
  o['chromiumVersion']=browser.version
  context=browser.new_context(viewport={'width':row['width'],'height':row['height']},device_scale_factor=2,has_touch=True)
  s=canonical(fixture['state'])
  # Disposable QA context, genuine legal model-produced save. No user data.
  context.add_init_script("localStorage.setItem('kitchen-room-v1',"+json.dumps(s)+");")
  context.add_init_script(PROBE)
  p=context.new_page();p.on('pageerror',lambda e:errors.append(str(e)))
  context.route('**/*',lambda route:route.fulfill(status=200,content_type='text/html;charset=utf-8',body=entry['html']) if route.request.url==URL else route.abort())
  cdp=context.new_cdp_session(p);cdp.send('Emulation.setCPUThrottlingRate',{'rate':row['cpu']})
  p.goto(URL,wait_until='domcontentloaded')
  # One DOM-loaded roundtrip waits for the first title if it is not already
  # painted; it arms the page-local clock before the actual native touch.
  cold=p.evaluate("([freeze,warm,duration])=>__qaPerf.waitTitleAndPrepare(freeze,warm,duration)",[row['runMode']=='frozen-diagnostic',warm_ms,duration_ms])
  o['coldTitleCapture']={k:v for k,v in cold.items() if k!='capture'}
  q=target(cold['capture'],'继续守厨房')
  if profile:
   cdp.send('Profiler.enable');cdp.send('Profiler.start')
  p.touchscreen.tap(q['x']+q['w']/2,q['y']+q['h']/2)
  # Only one awaited result. The page schedules the entire warm/sample
  # window from the actual callback response, not from Python.
  bundle=p.evaluate("__qaPerf.awaitContinueSample()")
  first=bundle['first'];response=first['response'];sample=bundle['sample']
  assert response['trusted'] and response['pointerType']=='touch'
  o['coldContinue']={k:v for k,v in response.items() if k!='capture'};o['coldContinue']['tapAfterTitleMs']=response['inputAt']-cold['callbackEnd']
  o['coldContinue']['assetsDimensionsReadyAtResponse']=first['assetsAtResponse']
  geo=first['geometry'];o['geometryBefore']=geo
  assert geo['quality']=='high' and geo['dpr']==2 and all(abs(v-2)<.02 for v in geo['scale'])
  o['initialActualStateSHA']=canonical_sha(first['state']);o['initialScene']=first['scene']
  assert o['initialScene']['page']=='workshop' and o['initialScene']['status']=='live'
  if profile:
   prof=cdp.send('Profiler.stop')['profile'];nodes=prof.get('nodes',[])
   o['cpuProfile']={'startTime':prof.get('startTime'),'endTime':prof.get('endTime'),'sampleCount':len(prof.get('samples',[])),
    'topSelfHits':sorted(({'name':n['callFrame'].get('functionName',''),'line':n['callFrame'].get('lineNumber'),'hits':n.get('hitCount',0)} for n in nodes),key=lambda x:x['hits'],reverse=True)[:30]}
  f=sample.pop('frames');o['sample']={k:v for k,v in sample.items() if k not in ['stateStart','stateEnd']}
  o['sample']['startStateSHA']=canonical_sha(sample['stateStart']);o['sample']['endStateSHA']=canonical_sha(sample['stateEnd'])
  o['metrics']=metrics(f);o['frames']=f
  if f:
   fields=('ts','callbackStart','callbackEnd','page','status','room','t','clock','phase','local','total','hp','door','shield','food','shots','contacts','camera')
   o['sample']['firstFrame']={k:f[0].get(k) for k in fields};o['sample']['lastFrame']={k:f[-1].get(k) for k in fields}
   o['sample']['firstCallbackAfterWindowMs']=f[0]['callbackStart']-sample['start']
   o['sample']['lastCallbackBeforeWindowEndMs']=sample['end']-f[-1]['callbackEnd']
  # Retain terminal/wrong-pressure windows; do not select only good frames.
  active=[x for x in f if x['status']=='live' and x['page']=='workshop']
  # Continuous live prefix only; no artificial stitching across states.
  prefix=[]
  for x in f:
   if x['status']!='live' or x['page']!='workshop':break
   prefix.append(x)
  o['livePressurePrefixMetrics']=metrics(prefix);o['livePressureFrameCount']=len(active)
  o['cold']=p.evaluate('__qaPerf.cold()')
  if row['runMode']=='frozen-diagnostic':o['frozenStateIdentical']=o['sample']['startStateSHA']==o['sample']['endStateSHA']
  # Warm real input feedback AFTER measured window; never mix with timings.
  scene=p.evaluate('__qaPerf.scene()')
  if scene['page']=='workshop' and scene['status']=='live':
   p.evaluate("__qaPerf.captureNext('workshop',false,'暂停')")
   p.wait_for_function("__qaPerf.capture()?.scene?.page==='workshop'",timeout=10000)
   q=target(p.evaluate('__qaPerf.capture()'),'暂停')
   p.evaluate("__qaPerf.expectInput('pause','workshop',true,'厨房暂歇')")
   p.touchscreen.tap(q['x']+q['w']/2,q['y']+q['h']/2)
   p.wait_for_function("__qaPerf.response()?.name==='pause'",timeout=10000)
   r=p.evaluate('__qaPerf.response()');assert r['trusted']
   o['warmPause']={k:v for k,v in r.items() if k!='capture'}
  else:o['warmPauseSkipped']='natural terminal or non-workshop state'
  o['geometryAfter']=p.evaluate("""()=>{const c=document.querySelector('canvas'),b=c.getBoundingClientRect();return {css:[b.width,b.height],backing:[c.width,c.height],dpr:devicePixelRatio,scale:[c.width/b.width,c.height/b.height],quality:quality4.get()}}""")
  try:
   g=browser.new_browser_cdp_session().send('SystemInfo.getInfo')['gpu']
   aux=g.get('auxAttributes',{});o['renderer']={'devices':g.get('devices',[]),'glRenderer':aux.get('glRenderer'),'glVendor':aux.get('glVendor'),'displayType':aux.get('displayType'),'featureStatus':g.get('featureStatus',{})}
  except Exception as e:o['rendererUnavailable']=str(e)[:500]
  o['passed']=bool(f) and not errors and (row['runMode']!='frozen-diagnostic' or o['frozenStateIdentical']) and o['geometryAfter']['backing']==geo['backing']
 except Exception as e:
  o.update(passed=False,error=str(e)[:1500],traceback=traceback.format_exc()[-2500:])
  try:
   if p:o['lastScene']=p.evaluate('window.__qaPerf?.scene()')
  except Exception:pass
 finally:
  o['pageErrors']=errors
  if browser:browser.close()
  o['hostAfter']=host_snapshot()
 return o
def main():
 ap=argparse.ArgumentParser();ap.add_argument('--mode',choices=['prepare','pilot','aa','aba','profile'],default='prepare')
 ap.add_argument('--log',type=Path);ap.add_argument('--schedule',type=Path,default=HERE/'schedule-aa.json')
 ap.add_argument('--group',choices=['live','frozen','all'],default='live');ap.add_argument('--start-index',type=int,default=1,help='Explicit continuation in a NEW log after verifying retained rows.')
 ap.add_argument('--warm-ms',type=int,default=900);ap.add_argument('--duration-ms',type=int,default=3000);ap.add_argument('--cooldown',type=float,default=.5)
 ap.add_argument('--workload',action='append',help='Optional explicit workload subset like 390:4:twelve; logged before tests.')
 ap.add_argument('--candidate-screen-file',type=Path);ap.add_argument('--candidate-module',type=Path);ap.add_argument('--candidate-adapter',type=Path)
 ap.add_argument('--candidate-screen-sha');ap.add_argument('--candidate-entry-sha');A=ap.parse_args()
 cand=A if A.mode=='aba' else None
 if cand:assert A.candidate_screen_sha and A.candidate_entry_sha and (A.candidate_screen_file or A.candidate_module and A.candidate_adapter)
 entries,meta=assemble(cand)
 fixtureDoc=json.loads((HERE/'stable-fixtures.json').read_text());assert fixtureDoc['assembly']['rulesSHA256']==FIXED['rulesSHA256'];fixtures={v['spec']['id']:v for v in fixtureDoc['fixtures']}
 for f in fixtures.values():assert canonical_sha(f['state'])==f['stateSHA256'] and all(v['status']=='live' and v['local']>=f['spec']['count'] for v in f['continuation'])
 schedule=build_schedule()
 if A.mode=='prepare':
  if A.schedule.exists():assert json.loads(A.schedule.read_text())==schedule
  else:A.schedule.write_text(json.dumps(schedule,ensure_ascii=False,indent=2))
  print(json.dumps({'preparedOnly':True,'base':meta,'probeSHA':sha(PROBE),'instrumented':{k:v for k,v in entries['A'].items() if k!='html'},'fixtures':{k:v['stateSHA256'] for k,v in fixtures.items()},'scheduleSHA':sha(A.schedule.read_bytes()),'samples':len(schedule)},ensure_ascii=False))
  return
 assert A.log and A.schedule.exists() and json.loads(A.schedule.read_text())==schedule
 if A.mode=='pilot':schedule=[{**schedule[0],'width':w,'height':568 if w==320 else 844,'cpu':4,'fixture':fixture,'runMode':'live','pair':f'pilot-{w}-{fixture}','label':'pilot','variant':'A'} for w,fixture in [(320,'twelve'),(390,'six')]]
 elif A.mode=='profile':schedule=[{**schedule[0],'width':390,'height':844,'cpu':4,'fixture':'twelve','runMode':'live','pair':'profile','label':'profile','variant':'A'}]
 elif A.mode=='aba':schedule=aba_schedule(schedule)
 elif A.mode=='aa' and A.group!='all':schedule=[r for r in schedule if r['runMode']==('live' if A.group=='live' else 'frozen-diagnostic')]
 if A.workload:schedule=[r for r in schedule if f"{r['width']}:{r['cpu']}:{r['fixture']}" in A.workload]
 assert schedule
 schedule=[{**r,'predeclaredIndex':i} for i,r in enumerate(schedule,1)]
 selected=[r for r in schedule if r['predeclaredIndex']>=A.start_index];assert selected
 cpuModel=next((x.split(':',1)[1].strip() for x in Path('/proc/cpuinfo').read_text().splitlines() if x.startswith('model name')),None)
 with A.log.open('x',encoding='utf8') as f:
  def emit(v):f.write(json.dumps(v,ensure_ascii=False)+'\n');f.flush()
  emit({'kind':'metadata','mode':A.mode,'assembly':meta,'probeRevision':'rev2-page-deadline','probeSHA':sha(PROBE),'sources':{k:{i:v for i,v in x.items() if i!='html'} for k,x in entries.items()},
   'scheduled':schedule,'startIndex':A.start_index,'selectedCount':len(selected),'scheduleSHA':sha(A.schedule.read_bytes()),'fixtureFileSHA':sha((HERE/'stable-fixtures.json').read_bytes()),'warmMs':A.warm_ms,'durationMs':A.duration_ms,'cooldown':A.cooldown,
   'host':{'platform':platform.platform(),'cpuCount':os.cpu_count(),'cpuModel':cpuModel,**host_snapshot()},
   'method':'Actual native Chromium rAF callback timestamps/wall duration and native trusted pointerup to first correct paint-command callback completion; NOT display frames or true handset. Cold input before waiting assets, dimensions ready approximate poll, no decode claim. Main LIVE, frozen separate. All samples retained.'})
  with sync_playwright() as pw:
   for row in selected:
    i=row['predeclaredIndex'];r=run_sample(pw,row,entries[row['variant']],fixtures[row['fixture']],A.warm_ms,A.duration_ms,A.mode=='profile');r['sampleIndex']=i;emit(r)
    m=r.get('metrics',{});print(json.dumps({'sample':i,'of':len(schedule),'width':row['width'],'cpu':row['cpu'],'fixture':row['fixture'],'runMode':row['runMode'],'label':row['label'],'passed':r['passed'],'p95':m.get('intervalP95Ms'),'count':m.get('frameCallbacks'),'localRange':[m.get('actualLocalMin'),m.get('actualLocalMax')],'error':r.get('error')},ensure_ascii=False),flush=True)
    time.sleep(A.cooldown)
if __name__=='__main__':main()
