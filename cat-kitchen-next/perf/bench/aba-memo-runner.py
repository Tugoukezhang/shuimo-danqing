"""ABA-only equivalent probe placement for memo's explicit try/finally.
A's probe source remains byte-identical to locked rev2. B's same observation
is placed before main restore; memo finally still included in callback wall.
No product source modification."""
from pathlib import Path
import hashlib,sys
p=Path(__file__).with_name('perf-benchmark.py');src=p.read_text()
assert hashlib.sha256(src.encode()).hexdigest()=='1f9dc6b65db337079a7cb7f2fc69fd9fc28dae801d3306b2e68146e036ce293c'
old=''' edit("g.restore();env.frame(draw);",
      "window.__qaPerf.finish(g,buttons,page,page==='night'?nightPaused:scenePaused,room,s,clock,phase,sceneTop,sceneBottom);g.restore();env.frame(draw);")'''
new=''' finish="window.__qaPerf.finish(g,buttons,page,page==='night'?nightPaused:scenePaused,room,s,clock,phase,sceneTop,sceneBottom);"
 if screen.count("g.restore();env.frame(draw);")==1:
  edit("g.restore();env.frame(draw);",finish+"g.restore();env.frame(draw);")
 else:
  end="g.restore();\\n  }finally{renderGeometryMemo5.end();}\\n  env.frame(draw);"
  edit(end,finish+end)'''
assert src.count(old)==1;src=src.replace(old,new,1)
old="'probeRevision':'rev2-page-deadline','probeSHA':sha(PROBE),'sources'"
new="'probeRevision':'rev2-page-deadline','probePlacement':'A original; B same finish before main restore/memo finally; callback includes finally','probeSHA':sha(PROBE),'sources'"
assert src.count(old)==1;src=src.replace(old,new,1)
assert '--mode' not in sys.argv
sys.argv=[str(p),'--mode','aba',*sys.argv[1:]]
exec(compile(src,str(p),'exec'),{'__name__':'__main__','__file__':str(p)})
