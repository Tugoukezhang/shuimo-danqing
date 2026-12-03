"""Exact Stage7 rule + source adapter, numeric model result only."""
import runpy,re,json,subprocess,hashlib,argparse
from pathlib import Path
p=argparse.ArgumentParser();p.add_argument('--log',type=Path,required=True);a=p.parse_args()
here=Path(__file__).resolve().parent;root=here.parents[2];d=root/'kitchen-next-20261203';stage=d/'restore-git-ground-d1f15f9'
h,m,p=runpy.run_path(str(stage/'assemble-ground-effects.py'))['build_sources'](root/'R50-restored-clean',d/'restore-git-ui-8f2ad82',stage,game=d/'restore-git-game-22c99c9',release=d/'restore-git-release-fbe67f5')
rules=runpy.run_path(str(here/'r50-production-rules.py'))['adapt_rules'](p['rules'],(here/'production-receipt.js').read_text())
trail=re.findall(r'<script(?:\s[^>]*)?>(.*?)</script>',h,re.S)[0]
r=subprocess.run(['node',str(here/'production-model.js')],input=json.dumps({'trail':trail,'baseline':p['rules'],'rules':rules}),text=True,capture_output=True)
if r.returncode:raise SystemExit(r.stderr[:3000])
v=json.loads(r.stdout);v.update(assembly=m,candidateRulesSHA=hashlib.sha256(rules.encode()).hexdigest())
with a.log.open('x') as f:json.dump(v,f,ensure_ascii=False)
print('pairedBeats',v['pairedBeats'],'events',v['count'])
for x in v['results']:print(x['spec']['id'],x['pre']['t'],x['post']['t'],x['pre']['rooms'][3]['food'],x['post']['rooms'][3]['food'],[r for r in x['lastReceipts'] if r['room']==3])
