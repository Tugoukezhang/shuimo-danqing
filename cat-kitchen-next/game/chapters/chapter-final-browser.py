"""Final Stage4 chapter representative re-test. Four legacy resumes + one
normal new Chapter2 entry, original native touchscreen and source locks.
No source or image writes; only the existing numeric observer is reused."""
from pathlib import Path
import sys
D=Path(__file__).resolve().parent
code=(D/'chapter-browser.py').read_text()
def swap(a,b):
 global code
 assert code.count(a)==1,a[:120]
 code=code.replace(a,b,1)
a=code.index('html,meta,sources=runpy.run_path'); b=code.index('entry=sha(',a)
code=code[:a]+'''G=D.parent
html,meta,sources=runpy.run_path(str(G/'assemble-game.py'))['build_sources'](R,C,G)
assert (meta['screenSHA256'],meta['rulesSHA256'],meta['entrySHA256'],meta['hostSHA256'],meta['nativeSHA256'])==('7cee8b97974abf0dd0cbe8860ad717c090483c688ba29a4fd380e1e0feacd3bd','7537a8f6e987cffa7710d91b419e00c2a67ee67d83ffef019a06b5672eff7de9','8b90c281626eb13c356b8fe900c8aec272e1e6a45588e47420518321fcd1f639','70d902fdb745b0a5f9c6cdb092fca52fe9e0f4ef49479030eb92c3bcef203fe8','85e25247a37aec1f8192cada95454fbfa60b1cf58ac8bcedd0dd4c235812e881')
old=sources['screen'];src=old;assert A.candidate
'''+code[b:]
swap("'rawSHA':sha(raw()),'ui':f['ui']","'rawSHA':sha(raw()),'freezeMarkerPresent':'freezeRuleVersion' in s,'freezeMarker':s.get('freezeRuleVersion'),'ui':f['ui']")
swap("assert s['status']=='seat'\n  out['nativeTouches']",'''assert s['status']=='seat'
  # Legacy old matches must stay unmarked until real newKitchen; actual
  # new selected Chapter2 and subsequent rounds carry marker1 via create.
  for q in out['snaps']:
   if kind=='entry':wanted=q['tag'] not in ('title previous legal chapter1 win','actual chapter book')
   else:wanted=q['tag']=='actual chapter book return'
   assert q['freezeMarkerPresent']==wanted and q['freezeMarker']==(1 if wanted else None),(kind,q['tag'],q['freezeMarker'])
  out['nativeTouches']''')
swap("for w in ([A.width] if A.width else [320,390]):\n    for kind in ([A.case] if A.case else ['wait','deadline','entry']):","for w,kinds in [(320,['wait','deadline','entry']),(390,['wait','deadline'])]:\n    for kind in kinds:")
sys.argv.append('--candidate')
exec(compile(code,str(D/'chapter-browser.py'),'exec'),{'__file__':str(Path(__file__).resolve()),'__name__':'__main__'})
