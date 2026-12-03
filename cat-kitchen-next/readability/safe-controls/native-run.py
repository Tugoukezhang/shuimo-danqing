"""Run exact native source and candidate control screen in bounded fake Canvas VM."""
import runpy,re,json,subprocess,hashlib,argparse
from pathlib import Path
p=argparse.ArgumentParser();p.add_argument('--log',type=Path,required=True);a=p.parse_args()
here=Path(__file__).resolve().parent;root=here.parents[2];d=root/'kitchen-next-20261203';stage=d/'restore-git-causal-dfcf8d3'
h,m,p=runpy.run_path(str(stage/'assemble-causal-vfx.py'))['build_sources'](root/'R50-restored-clean',d/'restore-git-ui-8f2ad82',stage,game=d/'restore-git-game-22c99c9',release=d/'restore-git-release-fbe67f5',ground=d/'restore-git-ground-d1f15f9')
screen=runpy.run_path(str(here/'r50-safe-controls.py'))['adapt_screen'](p['screen'],(here/'safe-controls.js').read_text())
sha=lambda v:hashlib.sha256(v.encode()).hexdigest()
assert sha(p['native'])=='ed54f25576af07ec35a46275db41c72c14101bba7efe4b987411aaa5c14e7fa9'
assert sha(screen)=='9e90006d6bd9356576a794a4196e73dde9990312c2059e1095c77d48a1ce479d'
anchor='g.restore();env.frame(draw);\n }';assert screen.count(anchor)==1
observer="globalThis.nativeQA={page,room,scenePaused,view:{mode:mapViews.def.mode,z:mapViews.def.z,cx:mapViews.def.cx,cy:mapViews.def.cy},buttons:buttons.map(b=>({x:b.x,y:b.y,w:b.w,h:b.h}))};"
observed=screen.replace(anchor,observer+anchor,1)
fix=next(r['pre'] for r in json.loads((d/'causal-vfx-stage8/production-flow/model-result.json').read_text())['results'] if r['spec']['id']=='economy')
data={'trail':re.findall(r'<script(?:\s[^>]*)?>(.*?)</script>',h,re.S)[0],'rules':p['rules'],'screen':observed,'native':p['native'],'fixture':fix}
r=subprocess.run(['node',str(here/'safe-controls-native.js')],input=json.dumps(data),text=True,capture_output=True,check=True)
out={'nativeSHA':sha(p['native']),'screenSHA':sha(screen),'qaScreenSHA':sha(observed),'cases':json.loads(r.stdout),'method':'Exact native host with actual screen state/input dispatch, fake Canvas/assets and wx VM; not real SDK/device/rendering.'}
with a.log.open('x') as f:json.dump(out,f,ensure_ascii=False)
for x in out['cases']:print(x.get('width',x.get('args')),x.get('scale'),x['pass'],x.get('error',''))
