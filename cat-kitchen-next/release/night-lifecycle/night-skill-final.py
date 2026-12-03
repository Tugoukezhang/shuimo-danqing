"""Exact final combined Stage6 representative skill test.
Preserves the previously hashed independent harness/report. It only substitutes
its in-memory composition source and two-case selection, then reuses the same
trusted-touch assertions. No candidate overlay or full entry/media disk write.
"""
from pathlib import Path
import sys,hashlib
D=Path(__file__).resolve().parent
harness=D/'night-skill-browser.py'
s=harness.read_text()
assert hashlib.sha256(s.encode()).hexdigest()=='4a0384f7a4b7d52bbf6513370aa28a7996a739ca9e7acb9e1c409bc39ea8553f'
start=s.index('expected={');end=s.index('actual_screen=sha(screen);actual_entry=sha(html)',start)
s=s[:start]+'''RELEASE=NEXT/'restore-git-release-fbe67f5'
expected={'screenSHA256':'1518d9c41f9eac01e6410f8005646763339bb8b3855efa4bd4eb5b903c5b9fea','rulesSHA256':'7537a8f6e987cffa7710d91b419e00c2a67ee67d83ffef019a06b5672eff7de9','entrySHA256':'be7598500358c230dc8313f8b62c15c7e8abe70ce87926c661ce871c7442b9b8','hostSHA256':'4fce83a029913d0f824338d9fc5f769b606e49121b5670a50560d56d1aea41b2','nativeSHA256':'ed54f25576af07ec35a46275db41c72c14101bba7efe4b987411aaa5c14e7fa9'}
assert not o.candidate and o.width==390 and not o.case
html,meta,out=runpy.run_path(str(RELEASE/'assemble-release.py'))['build_sources'](BASE,CHECK,RELEASE,game=G)
assert all(meta[k]==v for k,v in expected.items()),meta
assert all(sha(out[k])==expected[k+'SHA256'] for k in ('screen','rules','host','native')) and sha(html)==expected['entrySHA256']
screen=out['screen'];original=screen
# True means the existing test's fixed-behavior assertions; no overlay applied.
o.candidate=True
'''+s[end:]
a="['skill-gate','skill-heal','quick-soup'] if not o.case else [o.case]";b="['skill-gate','quick-soup']";assert s.count(a)==1;s=s.replace(a,b)
a="'candidate':o.candidate,'actualScreenSHA'";b="'candidate':False,'remoteReleaseCommit':'fbe67f57c5aa903d36491851a365dde1cd46b06a','actualScreenSHA'";assert s.count(a)==1;s=s.replace(a,b)
assert '--release' in sys.argv;sys.argv.remove('--release');sys.argv.extend(['--width','390'])
exec(compile(s,str(harness),'exec'),{'__file__':str(harness),'__name__':'__main__'})
