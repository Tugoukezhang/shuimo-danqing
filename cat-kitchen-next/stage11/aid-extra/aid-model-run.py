"""Pure text model rerun of the locked Stage10 baseline and manual aid variant."""
from pathlib import Path
import argparse,runpy,subprocess,json,sys
sys.dont_write_bytecode=True
D=Path(__file__).resolve().parent;ROOT=D.parents[2];N=D.parents[1]
p=argparse.ArgumentParser();p.add_argument('--log',required=True,type=Path);opt=p.parse_args()
D10=N/'restore-git-stage10-d6ddd4d'
_,_,out=runpy.run_path(str(D10/'assemble-stage10.py'))['build_sources'](ROOT/'R50-restored-clean',N/'restore-git-ui-8f2ad82',D10,game=N/'restore-git-game-22c99c9',release=N/'restore-git-release-fbe67f5',ground=N/'restore-git-ground-d1f15f9',causal=N/'restore-git-causal-dfcf8d3',readability=N/'restore-git-readable-e263e12')
old=out['rules'];new=runpy.run_path(str(D/'aid-extra-rules.py'))['adapt_rules'](old,(D/'aid-extra-receipt.js').read_text());host=str(ROOT/'R50-restored-clean/wechat/rules.js')
fx=json.loads(subprocess.check_output(['node',str(D/'aid-fixtures.js'),host],input=old,text=True))
subprocess.run(['node','--check'],input=new,text=True,check=True)
z=json.loads(subprocess.check_output(['node',str(D/'aid-model.js'),host],input=json.dumps({'before':old,'after':new,'fixtures':fx},ensure_ascii=False),text=True))
log=opt.log.resolve();assert log.parent==D and log.suffix=='.json'
with log.open('x',encoding='utf8') as f:json.dump(z,f,ensure_ascii=False,indent=2)
print(z['beforeRulesSHA'],z['afterRulesSHA'],z['summary'])
