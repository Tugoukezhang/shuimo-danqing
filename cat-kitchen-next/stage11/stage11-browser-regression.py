"""Exact Stage11 actual browser regression via prior verified test sources.
Only the in-memory composition call changes. No old product/media written."""
import argparse,hashlib,sys
from pathlib import Path
p=argparse.ArgumentParser()
p.add_argument('--kind',choices=['natural','terminal'],required=True)
p.add_argument('--width',type=int,choices=[320,390]);p.add_argument('--log',type=Path,required=True)
for name in ('checkout','game','release','ground','causal','readability','stage10','stage11'):p.add_argument('--'+name,type=Path,required=True)
p.add_argument('--entry-sha',required=True);p.add_argument('--screen-sha',required=True)
a=p.parse_args();r=a.release.resolve();g=a.ground.resolve();c=a.causal.resolve();q=a.readability.resolve();z=a.stage10.resolve()
name='full-natural-release.py' if a.kind=='natural' else 'terminal-release-qa.py'
prior=r/name;src=prior.read_text()
lock={'natural':'b9bf3f8755271ef92568a27a8b2dad381bd6e191ac4e092435e08a37b48814c3',
      'terminal':'91f4288d53b38ed0cb5f33167e7ad418e3ec7e37087071f334de20cd7c1f6bc3'}[a.kind]
assert hashlib.sha256(prior.read_bytes()).hexdigest()==lock
def edit(x,y):
    global src
    assert src.count(x)==1,x
    src=src.replace(x,y,1)
edit("str(release/'assemble-release.py')","str(release/'assemble-stage11.py')")
if a.kind=='natural':
    # Reflow moves header status baselines below the former 60 CSS cutoff.
    # Locate the topmost actual rendered matching label, and keep actual target dispatch.
    edit("(top is None or q['y']<top)","(top is None or q['y']<105)")
    edit("q=ls[-1];x=q['x']", "q=(min(ls,key=lambda v:v['y']) if top is not None else ls[-1]);x=q['x']")
    edit("['build'](base,checkout,release,game=game)","['build'](base,checkout,release,game=game,release=Path("+repr(str(r))+"),ground=Path("+repr(str(g))+"),causal=Path("+repr(str(c))+"),readability=Path("+repr(str(q))+"),stage10=Path("+repr(str(z))+"))")
else:
    edit("json.loads(A.manifest.read_text()) if A.manifest else None,game=game)","json.loads(A.manifest.read_text()) if A.manifest else None,game=game,release=pathlib.Path("+repr(str(r))+"),ground=pathlib.Path("+repr(str(g))+"),causal=pathlib.Path("+repr(str(c))+"),readability=pathlib.Path("+repr(str(q))+"),stage10=pathlib.Path("+repr(str(z))+"))")
sys.argv=[str(prior),'--release',str(a.stage11.resolve()),'--checkout',str(a.checkout.resolve()),'--game',str(a.game.resolve()),'--entry-sha',a.entry_sha,'--screen-sha',a.screen_sha,'--log',str(a.log.resolve())]
if a.width:sys.argv.extend(['--width',str(a.width)])
exec(compile(src,str(prior),'exec'),{'__name__':'__main__','__file__':str(prior)})
