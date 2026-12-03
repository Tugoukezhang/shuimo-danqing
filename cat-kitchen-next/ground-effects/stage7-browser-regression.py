"""Run the prior verified browser QA via the exact Stage7 compositor.
No old test/product/media changed; replace only the in-memory assembly call.
The original R50 and previous owner-held test layout are required."""
import argparse,hashlib,json,sys
from pathlib import Path
p=argparse.ArgumentParser()
p.add_argument('--kind',choices=['natural','terminal'],required=True)
p.add_argument('--width',type=int,choices=[320,390])
p.add_argument('--log',type=Path,required=True)
p.add_argument('--checkout',type=Path,required=True)
p.add_argument('--game',type=Path,required=True)
p.add_argument('--release',type=Path,required=True,help='Fixed Stage6 recovery')
p.add_argument('--stage7',type=Path,required=True)
p.add_argument('--entry-sha',required=True)
p.add_argument('--screen-sha',required=True)
a=p.parse_args()
r=a.release.resolve()
name='full-natural-release.py' if a.kind=='natural' else 'terminal-release-qa.py'
prior=r/name
src=prior.read_text()
lock={'natural':'b9bf3f8755271ef92568a27a8b2dad381bd6e191ac4e092435e08a37b48814c3',
      'terminal':'91f4288d53b38ed0cb5f33167e7ad418e3ec7e37087071f334de20cd7c1f6bc3'}[a.kind]
assert hashlib.sha256(prior.read_bytes()).hexdigest()==lock
def edit(x,y):
    global src
    assert src.count(x)==1,x
    src=src.replace(x,y,1)
edit("str(release/'assemble-release.py')","str(release/'assemble-ground-effects.py')")
previous=repr(str(r))
if a.kind=='natural':
    edit("['build'](base,checkout,release,game=game)","['build'](base,checkout,release,game=game,release=Path("+previous+"))")
else:
    edit("json.loads(A.manifest.read_text()) if A.manifest else None,game=game)","json.loads(A.manifest.read_text()) if A.manifest else None,game=game,release=pathlib.Path("+previous+"))")
sys.argv=[str(prior),'--release',str(a.stage7.resolve()),'--checkout',str(a.checkout.resolve()),'--game',str(a.game.resolve()),'--entry-sha',a.entry_sha,'--screen-sha',a.screen_sha,'--log',str(a.log.resolve())]
if a.width:sys.argv.extend(['--width',str(a.width)])
exec(compile(src,str(prior),'exec'),{'__name__':'__main__','__file__':str(prior)})
