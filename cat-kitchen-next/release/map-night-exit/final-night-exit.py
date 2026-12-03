"""Reuse the authored numeric route QA on a recovered exact Stage6 build.
Caller supplies all five hashes from the independently locked manifest.
No raw source/HTML/media is written or emitted by the harness."""
from pathlib import Path
import argparse,sys,json
P=argparse.ArgumentParser(add_help=False);P.add_argument('--release-dir',type=Path,required=True);P.add_argument('--expected-json',required=True)
A,rest=P.parse_known_args();D=Path(__file__).resolve().parent;release=A.release_dir.resolve();expected=json.loads(A.expected_json)
assert set(expected)=={'screenSHA256','rulesSHA256','entrySHA256','hostSHA256','nativeSHA256'} and all(len(v)==64 for v in expected.values())
source=(D/'night-exit-browser.py').read_text()
a="html,meta,components=runpy.run_path(str(G/'assemble-game.py'))['build_sources'](B,C,G)"
b="html,meta,components=runpy.run_path(str(Path("+repr(str(release))+ ")/'assemble-release.py'))['build_sources'](B,C,Path("+repr(str(release))+"),game=G)"
assert source.count(a)==1;source=source.replace(a,b,1)
begin=source.index('expected=');end=source.index('\nassert all(meta[k]',begin);source=source[:begin]+'expected='+repr(expected)+source[end:]
# Final recovered source already includes the presentation adapter.
assert '--candidate' not in rest
source=source.replace('if A.candidate:assert not out[\'railFootFrames\']','if True:assert not out[\'railFootFrames\']',1)
# Staging may load non-title assets on first real input. Bound wait once upon entering night.
source=source.replace("label('开始潜入')", "label('开始潜入');p.wait_for_function(\"Object.values(assets).every(a=>a.naturalWidth)\",timeout=20000);tick(34)",1)
sys.argv=[str(D/'night-exit-browser.py'),*rest];exec(compile(source,str(D/'night-exit-browser.py'),'exec'),{'__file__':str(D/'night-exit-browser.py'),'__name__':'__main__'})
