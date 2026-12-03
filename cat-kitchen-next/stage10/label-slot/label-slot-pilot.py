"""Stage10 exact Stage9 actual touch pilot; no product/asset/full HTML writes."""
from pathlib import Path
import sys,hashlib
D=Path(__file__).resolve().parent;S=D.parents[1]/'causal-vfx-stage8/combined-qa/vfx-geometry-qa.py';s=S.read_text();assert hashlib.sha256(S.read_bytes()).hexdigest()=='bd8428726cf01e16591f417d1193dc13ed2eb577f6773a74aa0c5b07f1495493'
candidate='--candidate' in sys.argv
if candidate:sys.argv.remove('--candidate')
def edit(a,b):
 global s
 assert s.count(a)==1,a[:100];s=s.replace(a,b,1)
edit("if (stage/'assemble-causal-vfx.py').is_file():", "if (stage/'assemble-readability.py').is_file():\n fn=runpy.run_path(str(stage/'assemble-readability.py'))['build_sources'];html,meta,components=fn(B,C,stage,game=G,release=R,ground=S7,causal=K/'restore-git-causal-dfcf8d3')\nelif (stage/'assemble-causal-vfx.py').is_file():")
if candidate:
 a="old=components['screen'];assert sha(old)==expected['screenSHA256'] and sha(html)==expected['entrySHA256'];probe=old"
 b=a+"\nbaseLock=expected.copy();candidateSource=runpy.run_path(str(D/'r50-label-slot-bridge.py'))['adapt_screen'](old,(D/'label-slot.js').read_text());html=html.replace(old,candidateSource,1);old=candidateSource;probe=old;expected={**baseLock,'screenSHA256':sha(old),'entrySHA256':sha(html)};meta={**meta,**expected};print('candidate locks',expected['screenSHA256'],expected['entrySHA256'],flush=True)"
 edit(a,b)
 a=" mark='const placedProtection8=KitchenCombatLabels.layout(labels,obstacles,'+bounds+');'\n edit(mark,mark+layoutProbe('placedProtection8'))"
 b=" mark='  const placedProtection8=labelSlot10.place(';edit(mark,\"  const qaSlotStart=qa8.realNow();\\n\"+mark);\n mark='  for(const v of placedProtection8){';edit(mark,layoutProbe('placedProtection8')+\"qa8.slotWork=labelSlot10.stats();qa8.slotElapsed=qa8.realNow()-qaSlotStart;\"+mark)"
 edit(a,b)
 edit("const C=CanvasRenderingContext2D.prototype,refs=new WeakMap(),paths=new WeakMap();let next=0,tick=0;", "const C=CanvasRenderingContext2D.prototype,refs=new WeakMap(),paths=new WeakMap(),nativeWall=performance.now.bind(performance);let next=0,tick=0;")
 edit("ui:null,step:()=>tick+=20", "ui:null,realNow:()=>nativeWall(),slotElapsed:0,slotWork:null,step:()=>tick+=20")
 edit("vfx:q.vfx,layout:q.layout});", "vfx:q.vfx,layout:q.layout,slotElapsed:q.slotElapsed,slotWork:q.slotWork});")
 edit("if A.layout_input:f['layout']=v['layout']", "if A.layout_input:f['layout']=v['layout']\n if v.get('slotWork'):f['slotWork']=v['slotWork'];f['slotElapsed']=v['slotElapsed']")
exec(compile(s,str(S),'exec'),{'__file__':str(Path(__file__).resolve()),'__name__':'__main__'})
