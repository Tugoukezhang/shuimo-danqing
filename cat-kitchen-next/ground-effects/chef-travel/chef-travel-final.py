"""Narrow final Stage7 A1+A2 actual left+vertical+hurt representative.
Call only after parent supplies exact final composer and component hashes."""
from pathlib import Path
import sys,argparse
P=argparse.ArgumentParser();P.add_argument('--builder',type=Path,required=True);P.add_argument('--builder-args-json',required=True);P.add_argument('--manifest',type=Path);P.add_argument('--game',type=Path,required=True);P.add_argument('--release',type=Path,required=True)
for k in ['screen','rules','entry','host','native']:P.add_argument('--expected-'+k,required=True)
A,rest=P.parse_known_args();config={'builder':str(A.builder),'args':A.builder_args_json,'manifest':str(A.manifest) if A.manifest else None,'game':str(A.game),'release':str(A.release),'locks':[getattr(A,'expected_'+k) for k in ('screen','rules','entry','host','native')]}
p=Path(__file__).resolve().parent/'chef-travel-browser-v2.py';s=p.read_text();a=s.index("html,meta,sources=runpy.run_path");b=s.index('def edit(',a)
s=s[:a]+'''config=FINAL_CONFIG
args=[Path(v) for v in json.loads(config['args'])]
kwargs={'game':Path(config['game']),'release':Path(config['release'])}
if config['manifest']:kwargs['manifest']=json.loads(Path(config['manifest']).read_text())
html,meta,sources=runpy.run_path(config['builder'])['build_sources'](*args,**kwargs)
assert [meta[k+'SHA256'] for k in ('screen','rules','entry','host','native')]==config['locks']
old=sources['screen'];src=old;entry=sha(html);probe=src;assert A.candidate
'''+s[b:]
sys.argv=[str(p),*rest,'--candidate','--width','320','--map','9'];exec(compile(s,str(p),'exec'),{'__file__':str(p),'__name__':'__main__','FINAL_CONFIG':config})
