"""Run only in available QA slot. Exact in-memory Stage4 and geometry checks."""
from pathlib import Path
import hashlib,json,runpy,subprocess,argparse
P=argparse.ArgumentParser();P.add_argument('--log',type=Path);A=P.parse_args()
D=Path(__file__).resolve().parent;ROOT=D.parent.parent.parent
BASE=ROOT/'R50-restored-clean';CHECKOUT=ROOT/'kitchen-next-20261203/restore-git-ui-8f2ad82';GAME=ROOT/'kitchen-next-20261203/restore-git-game-22c99c9'
sha=lambda s:hashlib.sha256(s.encode() if isinstance(s,str) else s).hexdigest()
entry,meta,blocks=runpy.run_path(str(GAME/'assemble-game.py'))['build_sources'](BASE,CHECKOUT,GAME)
assert meta['screenSHA256']=='7cee8b97974abf0dd0cbe8860ad717c090483c688ba29a4fd380e1e0feacd3bd'
assert meta['rulesSHA256']=='7537a8f6e987cffa7710d91b419e00c2a67ee67d83ffef019a06b5672eff7de9'
assert meta['entrySHA256']=='8b90c281626eb13c356b8fe900c8aec272e1e6a45588e47420518321fcd1f639'
source=(D/'frame-memo.js').read_text();adapter=runpy.run_path(str(D/'r50-frame-memo.py'))
old=blocks['screen'];new=adapter['adapt_screen'](old,source);assert entry.count(old)==1
subprocess.run(['node','--check'],input=new,text=True,check=True,capture_output=True)
unit=subprocess.run(['node',str(D/'frame-memo.test.js')],text=True,check=True,capture_output=True).stdout.strip()
geometry=subprocess.run(['node',str(D/'frame-geometry.test.js')],input=json.dumps({'old':old,'new':new,'rules':blocks['rules'],'rulesFile':str(BASE/'wechat/rules.js')}),text=True,check=True,capture_output=True).stdout
result={'base':meta,'sourceSHA':sha(source),'adapterSHA':sha((D/'r50-frame-memo.py').read_bytes()),'screenSHA':sha(new),'entrySHA':sha(entry.replace(old,new,1)),'unit':unit,'geometry':json.loads(geometry)}
text=json.dumps(result,indent=2,ensure_ascii=False)+'\n'
if A.log:
 assert A.log.resolve().parent==D and A.log.suffix=='.json'
 with A.log.open('x',encoding='utf-8') as f:f.write(text)
print(text)
