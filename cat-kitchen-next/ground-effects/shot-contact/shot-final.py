"""One exact Stage7 combined 390/12 representative; reuse independently tested
numeric canvas probe. No additional overlay, state injection after entry,
media output, asset readback, or persisted full HTML. Original probe unchanged."""
from pathlib import Path
import sys,hashlib
D=Path(__file__).resolve().parent;h=D/'shot-browser.py';s=h.read_text()
assert hashlib.sha256(s.encode()).hexdigest()=='cff586c427a5dc239d760fc7c262da8880eaa826fb7ae745505e549eaa723bfe'
a=s.index('expected={');b=s.index('actual_screen=sha(screen);actual_entry=sha(html)',a)
s=s[:a]+'''S7=N/'restore-git-ground-d1f15f9'
expected={'screenSHA256':'4c11269643c2c7ba2cf5cefc762f72925160bed9f7f5a9c681f8c265cc5e2173','rulesSHA256':'7537a8f6e987cffa7710d91b419e00c2a67ee67d83ffef019a06b5672eff7de9','entrySHA256':'167d0184ae4f6a294ee1b3a1ed7c3de0b789c425e65bf2f07766f5006907d519','hostSHA256':'4fce83a029913d0f824338d9fc5f769b606e49121b5670a50560d56d1aea41b2','nativeSHA256':'ed54f25576af07ec35a46275db41c72c14101bba7efe4b987411aaa5c14e7fa9'}
assert not o.candidate and o.width==390 and o.density==12
html,meta,out=runpy.run_path(str(S7/'assemble-ground-effects.py'))['build_sources'](BASE,C,S7,game=G,release=R)
assert all(meta[k]==v for k,v in expected.items()),meta
assert all(sha(out[k])==expected[k+'SHA256'] for k in ('screen','rules','host','native')) and sha(html)==expected['entrySHA256']
screen=out['screen'];original=screen
# Existing probe's candidate flag means fixed-behavior assertions, not another patch.
o.candidate=True
'''+s[b:]
def edit(a,b):
 global s
 assert s.count(a)==1,a[:80];s=s.replace(a,b,1)
edit("'kind':'source',**expected,'candidate':o.candidate", "'kind':'source',**expected,'candidate':False,'remoteCommit':'d1f15f99af820ed19853431bb246c32b18e7b860'")
edit("ui={page,clock,state:JSON.parse(JSON.stringify(s))}","ui={page,clock,activeShotTime:defenseClock.now(),state:JSON.parse(JSON.stringify(s))}")
edit("{'clock':q['ui']['clock']}","{'clock':q['ui']['clock'],'activeShotTime':q['ui']['activeShotTime']}")
assert '--stage7' in sys.argv;sys.argv.remove('--stage7');sys.argv.extend(['--width','390','--density','12'])
exec(compile(s,str(h),'exec'),{'__file__':str(h),'__name__':'__main__'})
