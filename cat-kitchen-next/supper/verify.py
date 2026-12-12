"""Local QA against a hash-locked product. Normal local fixtures as for Studio.
From the parent directory: python3 -B -X utf8 cat-kitchen-next/supper/verify.py audit
Modes: audit, flow, entry, frames. Raw gameplay logs stay local. No pixel export."""
from pathlib import Path
import sys
sys.dont_write_bytecode=True
D=Path(__file__).resolve().parents[1]
mode=sys.argv.pop(1)
if mode=='frames':
    # Keep the exact Studio frame sampler and contrast only the adjacent versions.
    test=D/'studio/frame-sample.py'
    code=test.read_text(encoding='utf8')
    start=code.index("prior='11g")
    end=code.index("browser=Path(",start)
    code=code[:start]+"""prior='studio-20261212';next_stage='supper-20261212'
base,meta,old=runpy.run_path(str(D/'studio/assemble.py'))['build_sources'](B,D,D/'studio')
new=runpy.run_path(str(D/'supper/assemble.py'))['integrate'](old['screen'],D/'supper')
"""+code[end:]
    code=code.replace("entry=base.replace(old['screen'],renderer,1)", """entry=base.replace(old['screen'],renderer,1)
 if stage==next_stage:
  entry=entry[:entry.index('<title>')]+'<title>别让猫进厨房 · 灯火晚餐'+entry[entry.index('</title>'):]""")
elif mode in ('audit','flow','entry'):
    test=D/'studio'/('audit.py' if mode=='audit' else 'regression.py')
    if mode=='entry':
        sys.argv.append('--entry')
    code=test.read_text(encoding='utf8')
    code=code.replace('studio-20261212','supper-20261212').replace('studio/assemble.py','supper/assemble.py')
    code=code.replace("C/'studio'","C/'supper'").replace("else 'studio'","else 'supper'")
    code=code.replace('studio-','supper-verified-').replace("default=8783","default=8786")
else:
    raise SystemExit('audit | flow | entry | frames')
exec(compile(code,str(test),'exec'),dict(__name__='__main__',__file__=str(test)))
