"""One exact combined Stage11 real historical aid upgrade and hard refresh.

Reuse the immutable independent proof code in memory, replacing only QA
composition/lock and reload seed guard. No model matrix or product edits.
"""
from pathlib import Path
import argparse,sys,hashlib
sys.dont_write_bytecode=True
D=Path(__file__).resolve().parent;h=D/'aid-browser.py';s=h.read_text()
assert hashlib.sha256(s.encode()).hexdigest()=='012b3c20ed353ed8a3c2600cea07e6b9887b76caa42b9ad5a884cb3c7eefe9bb'
p=argparse.ArgumentParser(add_help=False)
p.add_argument('--stage11',type=Path,required=True);p.add_argument('--commit',required=True);p.add_argument('--screen-sha',required=True);p.add_argument('--rules-sha',required=True);p.add_argument('--entry-sha',required=True);p.add_argument('--case',choices=['320','390'],default='390')
opt,args=p.parse_known_args()
assert '--candidate' not in args
locked={'screenSHA256':opt.screen_sha,'rulesSHA256':opt.rules_sha,'entrySHA256':opt.entry_sha,'hostSHA256':'4fce83a029913d0f824338d9fc5f769b606e49121b5670a50560d56d1aea41b2','nativeSHA256':'ed54f25576af07ec35a46275db41c72c14101bba7efe4b987411aaa5c14e7fa9'}
assert all(len(v)==64 for v in locked.values())
a=s.index('expected={');b=s.index('actual_screen=sha(screen);actual_rules=sha(rules);actual_entry=sha(html)',a)
s=s[:a]+'''S11=Path(stage11_dir).resolve();expected=locked
assert not o.candidate and o.case
# Fixture model is independently calculated from the exact prior rules.
_,meta10,out10=runpy.run_path(str(S10/'assemble-stage10.py'))['build_sources'](BASE,C,S10,game=G,release=R,ground=S7,causal=S8,readability=S9)
assert meta10['rulesSHA256']=='8e91bde3ddbf76029493b14f2ae2b2e43501c01295b762400313e3a6fe25a941'
fixtures=json.loads(subprocess.check_output(['node',str(D/'aid-fixtures.js'),str(BASE/'wechat/rules.js')],input=out10['rules'],text=True))
html,meta,out=runpy.run_path(str(S11/'assemble-stage11.py'))['build_sources'](BASE,C,S11,game=G,release=R,ground=S7,causal=S8,readability=S9,stage10=S10)
assert all(meta[k]==v for k,v in expected.items()),meta
assert all(sha(out[k])==expected[k+'SHA256'] for k in ('screen','rules','host','native')) and sha(html)==expected['entrySHA256']
screen=out['screen'];original=screen;rules=out['rules'];o.candidate=True
'''+s[b:]
def edit(a,b):
 global s
 assert s.count(a)==1,(a[:100],s.count(a));s=s.replace(a,b,1)
# Never seed a second time after actual H5 hard navigation.
edit("ctx.add_init_script('localStorage.setItem(\"kitchen-room-v1\",'+json.dumps(json.dumps(f['pre'],ensure_ascii=False))+')')","ctx.add_init_script('if(localStorage.getItem(\"kitchen-room-v1\")===null)localStorage.setItem(\"kitchen-room-v1\",'+json.dumps(json.dumps(f['pre'],ensure_ascii=False))+')')")
anchor="   click('保存并返回标题');click('继续守厨房');q=snap('reentered same save, cleared observer');assert st()==f['post'];assert not any(e['stage']=='manual-aid' for e in q['repair'])"
edit(anchor,anchor+"""
   assert pg.evaluate('JSON.parse(localStorage.getItem("kitchen-room-v1"))')==f['post']
   pg.reload(wait_until='domcontentloaded');pg.wait_for_function('Object.values(assets).every(v=>v.naturalWidth)',timeout=25000);tick(70)
   assert pg.evaluate('JSON.parse(localStorage.getItem("kitchen-room-v1"))')==f['post']
   click('继续守厨房');q=snap('hard document reload, actual continue no stale cue')
   assert st()==f['post'];assert not any(e['stage']=='manual-aid' for e in q['repair']);assert not q['sources'];res['hardReloadExact']=True
""")
edit("assert any(e['stage']=='manual-aid' and e['room']==f['ally'] and e['point']==q['geometry'][f['ally']]['gate'] for e in q['repair'])","assert any(e['stage']=='manual-aid' and e['room']==f['ally'] and e['point']==q['geometry'][f['ally']]['gate'] for e in q['repair']);assert not q['tray']")
edit("'kind':'source',**expected,'candidate':o.candidate","'kind':'source',**expected,'candidate':False,'lockedCommit':lockedCommit,'acceptedManualAidReceipt':True")
sys.argv=[str(h),'--case',opt.case,*args]
exec(compile(s,str(h),'exec'),{'__file__':str(h),'__name__':'__main__','stage11_dir':opt.stage11,'locked':locked,'lockedCommit':opt.commit})
