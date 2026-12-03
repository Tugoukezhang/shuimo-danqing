"""Narrow final composer re-test, reusing the already frozen numeric observer.
Exactly 320 twelve-cat and 390 edge-danger-six; no source or image writes."""
from pathlib import Path
import sys
D=Path(__file__).resolve().parent
code=(D/'combat-label-browser.py').read_text()
def swap(a,b):
 global code
 assert code.count(a)==1,a[:120]
 code=code.replace(a,b,1)
a=code.index('html,meta=runpy.run_path');b=code.index('fixtureSource=',a)
code=code[:a]+'''U=D.parent
html,meta,fixed=runpy.run_path(str(U/'assemble-ui.py'))['build_sources'](R,C,U)
assert (meta['screenSHA256'],meta['rulesSHA256'],meta['entrySHA256'])==('2c0f778033857a213b95771c6015432c5458473b77d65f5dae780d8fe0bf6f8a','a93153ecd1dfaeeec048f2a91d7c8b82a37f535b30387216c59dfeacb74f3ff5','aea443131420daed4d1aa162011468bc0ca17749cb7a9e0800b9f4e1d16fd69c')
old=fixed['screen'];rules=fixed['rules'];assert A.candidate
'''+code[b:]
swap("src=runpy.run_path(str(D/'r50-label-bridge.py'))['adapt_screen'](old,(D/'combat-labels.js').read_text()) if A.candidate else old","src=old")
swap("window.qaCL={id:0,labels:[],panels:[],arts:[],seq:0};","window.qaCL={id:0,labels:[],panels:[],arts:[],seq:0};window.qaRealTouches=[];document.addEventListener('pointerup',e=>qaRealTouches.push({trusted:e.isTrusted,type:e.pointerType}),true);")
swap("out['pass']=not out['errors']","out['touches']=p.evaluate('qaRealTouches');assert len(out['touches'])>=len(out['actions']) and all(x['trusted'] and x['type']=='touch' for x in out['touches']);out['pass']=not out['errors']")
swap("for w in ([A.width] if A.width else (320,390)):\n    for fc in [x for x in fixtures if not A.case or x['spec']['id']==A.case]:","for w,case in ((320,'twelve'),(390,'edge-danger-six')):\n    for fc in [x for x in fixtures if x['spec']['id']==case]:")
sys.argv.append('--candidate')
exec(compile(code,str(D/'combat-label-browser.py'),'exec'),{'__file__':str(Path(__file__).resolve()),'__name__':'__main__'})
