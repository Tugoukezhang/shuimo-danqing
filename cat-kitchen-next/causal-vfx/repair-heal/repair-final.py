"""One exact integrated Stage8 representative on 390x844, opposing gains.
Reuses the locked independent probe; substitutes only exact source assembly
and test lock, observes genuine trusted touch, no new product overlay/media.
"""
from pathlib import Path
import argparse,sys,hashlib
D=Path(__file__).resolve().parent;h=D/'repair-browser.py';s=h.read_text()
assert hashlib.sha256(s.encode()).hexdigest()=='651c92b8d8b8411418392fe0b1df3bc8beb8b398b940ddc7e6e99bda958f035d'
p=argparse.ArgumentParser(add_help=False);p.add_argument('--stage8-dir',type=Path,required=True);p.add_argument('--commit',required=True);p.add_argument('--screen-sha',required=True);p.add_argument('--rules-sha',required=True);p.add_argument('--entry-sha',required=True);p.add_argument('--host-sha',required=True);p.add_argument('--native-sha',required=True);opt,args=p.parse_known_args()
locked={'screenSHA256':opt.screen_sha,'rulesSHA256':opt.rules_sha,'entrySHA256':opt.entry_sha,'hostSHA256':opt.host_sha,'nativeSHA256':opt.native_sha};assert all(len(v)==64 for v in locked.values());assert len(opt.commit)==40
start=s.index('expected={');end=s.index('actual_screen=sha(screen);actual_rules=sha(rules);actual_entry=sha(html)',start)
s=s[:start]+'''S8=Path(stage8_dir).resolve()
expected=locked
assert not o.candidate and o.width==390 and o.case=='opposing'
html,meta,out=runpy.run_path(str(S8/'assemble-causal-vfx.py'))['build_sources'](BASE,C,S8,game=G,release=R,ground=S7)
assert all(meta[k]==v for k,v in expected.items()),meta
assert all(sha(out[k])==expected[k+'SHA256'] for k in ('screen','rules','host','native')) and sha(html)==expected['entrySHA256']
screen=out['screen'];rules=out['rules'];original=screen
# Only semantics of the probe candidate flag: expect implemented feedback.
o.candidate=True
'''+s[end:]
a="'kind':'source',**expected,'candidate':o.candidate";b="'kind':'source',**expected,'candidate':False,'remoteCommit':remote_commit";assert s.count(a)==1;s=s.replace(a,b,1)
sys.argv=[str(h),*args,'--width','390','--case','opposing']
exec(compile(s,str(h),'exec'),{'__file__':str(h),'__name__':'__main__','stage8_dir':str(opt.stage8_dir),'remote_commit':opt.commit,'locked':locked})
