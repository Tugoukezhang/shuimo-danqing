"""Final combined Stage8 narrow 390x844/12 actual shot-kill check.
Requires independently restored commit directory and all five source locks.
Uses existing read-only numeric browser probe; no additional overlay, image,
full HTML persistence, or post-entry state injection."""
from pathlib import Path
import argparse,hashlib,sys,re
P=argparse.ArgumentParser(add_help=False)
P.add_argument('--stage-dir',required=True,type=Path);P.add_argument('--commit',required=True)
for k in ('screen','rules','entry','host','native'):P.add_argument('--'+k+'-sha',required=True)
o,rest=P.parse_known_args()
assert re.fullmatch(r'[0-9a-f]{40}',o.commit)
expected={k+'SHA256':getattr(o,k+'_sha') for k in ('screen','rules','entry','host','native')}
assert all(re.fullmatch(r'[0-9a-f]{64}',v) for v in expected.values())
D=Path(__file__).resolve().parent;N=D.parents[1];H=D/'kill-browser.py'
s=H.read_text();assert hashlib.sha256(s.encode()).hexdigest()=='7045c6a5592c85f207cb859466599cfcfc733c2090128f447fc30451125a734f'
stage=o.stage_dir.resolve();assert stage.parent==N and (stage/'assemble-causal-vfx.py').is_file(),stage
a=s.index("S7=N/'restore-git-ground-d1f15f9'");b=s.index('# B2 fixed shape assertions',a)
s=s[:a]+f"""S7=N/'restore-git-ground-d1f15f9'
S8=Path({str(stage)!r})
expected={expected!r}
html,meta,out=runpy.run_path(str(S8/'assemble-causal-vfx.py'))['build_sources'](BASE,C,S8,game=G,release=R,ground=S7)
assert all(meta[k]==v for k,v in expected.items()),meta
assert all(sha(out[k])==expected[k+'SHA256'] for k in ('screen','rules','host','native')) and sha(html)==expected['entrySHA256']
screen=out['screen'];original=screen
# Already composed exact final, no independent adapter applied here.
"""+s[b:]
s=s.replace("'remoteCommit':'d1f15f99af820ed19853431bb246c32b18e7b860'","'remoteCommit':"+repr(o.commit))
# Narrow record of actual pre-commit rule input, as well as existing exact
# receipt and post-state model verification.
a=s.index('exec(compile(s,str(H)')
addition=r'''
edit("const value=old(s,cb);window.qaShotRecord={records,after:", "const before=JSON.parse(JSON.stringify(s));const value=old(s,cb);window.qaShotRecord={records,before,after:")
edit("before=record['after'];assert before==fixture['after']", "pre=record['before'];res['actualBeforeSHA']=sha(json.dumps(pre,ensure_ascii=False,separators=(',',':')));res['initialFixtureSHA']=fixture['initialSHA'];res['actualBeforeEqualsFixture']=pre==fixture['initial'];res['preDifferentKeys']=[k for k in sorted(set(pre)|set(fixture['initial'])) if pre.get(k)!=fixture['initial'].get(k)];before=record['after'];assert before==fixture['after']")
'''
s=s[:a]+addition+s[a:]
sys.argv=[sys.argv[0],*rest,'--kill-candidate','--width','390','--density','12']
exec(compile(s,str(H),'exec'),{'__file__':str(H),'__name__':'__main__'})
