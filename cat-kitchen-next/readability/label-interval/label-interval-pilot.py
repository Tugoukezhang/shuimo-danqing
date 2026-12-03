"""Stage9 pilot reuses locked Stage8 actual numeric QA in memory.
No product, art or complete H5 files written; candidate is independently linked
only after verifying exact recovered Stage8 screen/entry/rules/host/native."""
from pathlib import Path
import sys,hashlib
D=Path(__file__).resolve().parent;S=D.parents[1]/'causal-vfx-stage8/combined-qa/vfx-geometry-qa.py';s=S.read_text();assert hashlib.sha256(S.read_bytes()).hexdigest()=='bd8428726cf01e16591f417d1193dc13ed2eb577f6773a74aa0c5b07f1495493'
candidate='--candidate' in sys.argv
if candidate:sys.argv.remove('--candidate')
def edit(a,b):
 global s
 assert s.count(a)==1,a[:100];s=s.replace(a,b,1)
if candidate:
 # Keep original five actual base locks; read exact independent module source.
 a="old=components['screen'];assert sha(old)==expected['screenSHA256'] and sha(html)==expected['entrySHA256'];probe=old"
 b=a+"\nbaseLock=expected.copy();candidateSource=runpy.run_path(str(D/'r50-label-interval-bridge.py'))['adapt_screen'](old,(D/'label-interval.js').read_text());html=html.replace(old,candidateSource,1);old=candidateSource;probe=old;expected={**baseLock,'screenSHA256':sha(old),'entrySHA256':sha(html)};meta={**meta,**expected};print('candidate locks',expected['screenSHA256'],expected['entrySHA256'],flush=True)"
 edit(a,b)
 # Existing Stage8 exact protection renderer uses the actual interval plan output.
 a=" mark='const placedProtection8=KitchenCombatLabels.layout(labels,obstacles,'+bounds+');'\n edit(mark,mark+layoutProbe('placedProtection8'))"
 b=" mark='  const placedProtection8=labelInterval9.place(';edit(mark,\"  const qaIntervalStart=qa8.realNow();\\n\"+mark);\n mark='  for(const v of placedProtection8){';edit(mark,layoutProbe('placedProtection8')+\"qa8.intervalWork=labelInterval9.stats();qa8.intervalElapsed=qa8.realNow()-qaIntervalStart;\"+mark)"
 edit(a,b)
 edit("const C=CanvasRenderingContext2D.prototype,refs=new WeakMap(),paths=new WeakMap();let next=0,tick=0;", "const C=CanvasRenderingContext2D.prototype,refs=new WeakMap(),paths=new WeakMap(),nativeWall=performance.now.bind(performance);let next=0,tick=0;")
 edit("ui:null,step:()=>tick+=20", "ui:null,realNow:()=>nativeWall(),intervalElapsed:0,intervalWork:null,step:()=>tick+=20")
 edit("vfx:q.vfx,layout:q.layout});", "vfx:q.vfx,layout:q.layout,intervalElapsed:q.intervalElapsed,intervalWork:q.intervalWork});")
 edit("if A.layout_input:f['layout']=v['layout']", "if A.layout_input:f['layout']=v['layout']\n if v.get('intervalWork'):f['intervalWork']=v['intervalWork'];f['intervalElapsed']=v['intervalElapsed']")
exec(compile(s,str(S),'exec'),{'__file__':str(Path(__file__).resolve()),'__name__':'__main__'})
