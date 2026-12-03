"""Single diagnostic only. Reuses locked rev2 runner, adds CPU profile and
CDP timeline trace (no screenshots/categories with image capture). Trace is
processed in memory, only numeric event summary persisted."""
from pathlib import Path
import hashlib,sys
p=Path(__file__).with_name('perf-benchmark.py');src=p.read_text()
assert hashlib.sha256(src.encode()).hexdigest()=='1f9dc6b65db337079a7cb7f2fc69fd9fc28dae801d3306b2e68146e036ce293c'
old="""  if profile:
   cdp.send('Profiler.enable');cdp.send('Profiler.start')
  p.touchscreen.tap"""
new="""  if profile:
   traceSession=None;traceDone={}
   try:
    traceSession=browser.new_browser_cdp_session()
    traceSession.on('Tracing.tracingComplete',lambda event:traceDone.update(event))
    traceSession.send('Tracing.start',{'categories':'devtools.timeline,disabled-by-default-devtools.timeline.frame,cc,viz,gpu','transferMode':'ReturnAsStream'})
   except Exception as e:o['traceUnavailable']=str(e)[:500];traceSession=None
   cdp.send('Profiler.enable');cdp.send('Profiler.start')
  p.touchscreen.tap"""
assert src.count(old)==1;src=src.replace(old,new,1)
marker="""  f=sample.pop('frames');o['sample']={k:v for k,v in sample.items() if k not in ['stateStart','stateEnd']}"""
insert="""  if profile and traceSession is not None:
   # Trace is diagnostic instrumentation, not part of A/A samples. Avoid
   # retaining event arguments or raw trace, which are not required here.
   import base64,re
   try:
    traceSession.send('Tracing.end');deadline=time.monotonic()+25
    while 'stream' not in traceDone and time.monotonic()<deadline:p.wait_for_timeout(50)
    assert 'stream' in traceDone,'trace stream missing'
    stream=traceDone['stream'];chunks=[];total=0
    while True:
     packet=traceSession.send('IO.read',{'handle':stream,'size':1048576})
     chunk=base64.b64decode(packet['data']) if packet.get('base64Encoded') else packet['data'].encode()
     total+=len(chunk);assert total<100_000_000,'trace memory limit'
     chunks.append(chunk)
     if packet.get('eof'):break
    traceSession.send('IO.close',{'handle':stream})
    trace=json.loads(b''.join(chunks));events=trace.get('traceEvents',[])
    threads={};processes={}
    for e in events:
     if e.get('ph')=='M' and e.get('name')=='thread_name':threads[(e.get('pid'),e.get('tid'))]=e.get('args',{}).get('name','')
     if e.get('ph')=='M' and e.get('name')=='process_name':processes[e.get('pid')]=e.get('args',{}).get('name','')
    names=('RasterTask','DrawFrame','Paint','RunTask','FunctionCall','CompositeLayers','UpdateLayerTree','BeginMainFrame','SubmitCompositorFrame','Commit','ActivateLayerTree','DrawAndSwap')
    groups={}
    for e in events:
     name=e.get('name','');d=e.get('dur')
     if e.get('ph')=='X' and isinstance(d,(int,float)) and any(n in name for n in names):
      key=(name,e.get('pid'),e.get('tid'));groups.setdefault(key,[]).append(d/1000)
    z=[{'event':k[0],'pid':k[1],'tid':k[2],'process':processes.get(k[1]),'thread':threads.get((k[1],k[2])),
       'count':len(v),'sumInclusiveMs':sum(v),'p95Ms':qtile(v,.95),'maxMs':max(v)} for k,v in groups.items()]
    z.sort(key=lambda v:v['sumInclusiveMs'],reverse=True)
    o['traceSummary']={'traceEvents':len(events),'selectedGroups':len(groups),'top':z[:40],
      'categories':'devtools.timeline,disabled-by-default-devtools.timeline.frame,cc,viz,gpu',
      'note':'Nested inclusive durations overlap; not exclusive causal CPU time. No raw trace/arguments/screenshots written.'}
   except Exception as e:o['traceUnavailable']=str(e)[:500]
  f=sample.pop('frames');o['sample']={k:v for k,v in sample.items() if k not in ['stateStart','stateEnd']}"""
assert src.count(marker)==1;src=src.replace(marker,insert,1)
assert '--mode' not in sys.argv
sys.argv=[str(p),'--mode','profile',*sys.argv[1:]]
exec(compile(src,str(p),'exec'),{'__name__':'__main__','__file__':str(p)})
