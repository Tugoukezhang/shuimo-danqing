"""Stage10 exact combined severe-safe representative, not a repeated model.

Reuses the immutable independent real upgrade QA in memory; changes only QA
source lock, severe inset setup and checks, and disables redundant model pass.
Does not write any product sources, complete entry, pixels or assets.
"""
from pathlib import Path
import argparse,sys,hashlib
sys.dont_write_bytecode=True
D=Path(__file__).resolve().parent;h=D/'upgrade-browser.py';s=h.read_text()
assert hashlib.sha256(s.encode()).hexdigest()=='115f11bae607ba538e3e3a9c168513251b441cf6016c13ec3251e28c3010f129'
p=argparse.ArgumentParser(add_help=False)
p.add_argument('--stage10',type=Path,required=True);p.add_argument('--commit',required=True);p.add_argument('--screen-sha',required=True);p.add_argument('--entry-sha',required=True)
opt,args=p.parse_known_args()
locked={'screenSHA256':opt.screen_sha,'rulesSHA256':'8e91bde3ddbf76029493b14f2ae2b2e43501c01295b762400313e3a6fe25a941','entrySHA256':opt.entry_sha,'hostSHA256':'4fce83a029913d0f824338d9fc5f769b606e49121b5670a50560d56d1aea41b2','nativeSHA256':'ed54f25576af07ec35a46275db41c72c14101bba7efe4b987411aaa5c14e7fa9'}
assert all(len(v)==64 for v in locked.values()) and not any(x in ('--candidate','--case') for x in args)
a=s.index('expected={');b=s.index('actual_screen=sha(screen);actual_entry=sha(html)',a)
s=s[:a]+'''S10=Path(stage10_dir).resolve();expected=locked
assert not o.candidate and o.case=='320'
html,meta,out=runpy.run_path(str(S10/'assemble-stage10.py'))['build_sources'](BASE,C,S10,game=G,release=R,ground=S7,causal=S8,readability=S9)
assert all(meta[k]==v for k,v in expected.items()),meta
assert all(sha(out[k])==expected[k+'SHA256'] for k in ('screen','rules','host','native')) and sha(html)==expected['entrySHA256']
screen=out['screen'];original=screen;o.candidate=True
fixtures=json.loads(subprocess.check_output(['node',str(D/'upgrade-fixtures.js'),str(BASE/'wechat/rules.js')],input=out['rules'],text=True));assert fixtures['rulesSHA']==expected['rulesSHA256']
'''+s[b:]
def edit(a,b):
 global s
 assert s.count(a)==1,a[:100];s=s.replace(a,b,1)
edit("  pg.goto(URL,wait_until='domcontentloaded');","  cdp=ctx.new_cdp_session(pg);insets=[72,24,64,24];cdp.send('Emulation.setSafeAreaInsetsOverride',{'insets':dict(zip(('top','right','bottom','left'),insets))});res['safeRequested']=insets\n  pg.goto(URL,wait_until='domcontentloaded');")
anchor="  def frame():return pg.evaluate('qaCatalogFrame')"
edit(anchor,"""  res['safeObserved']=pg.evaluate("(()=>{let d=document.createElement('div');d.style.cssText='position:fixed;visibility:hidden;padding:env(safe-area-inset-top,0px) env(safe-area-inset-right,0px) env(safe-area-inset-bottom,0px) env(safe-area-inset-left,0px)';document.body.appendChild(d);let a=getComputedStyle(d),env=[a.paddingTop,a.paddingRight,a.paddingBottom,a.paddingLeft].map(parseFloat);d.remove();return env})()")
  assert res['safeObserved']==insets,res['safeObserved']
"""+anchor)
edit("  if o.candidate and not legacy:", "  if False:") # no additional full matrix
edit("'kind':'source',**expected,'candidate':o.candidate","'kind':'source',**expected,'candidate':False,'lockedCommit':lockedCommit,'acceptedForecastModule':True")
anchor="   res['steps'].append(q);return q"
edit(anchor,"""   if q.get('drawer'):
    q['actualControlCSS']=[{'label':z['label'],'width':z['w']*sc,'height':z['h']*sc,'disabled':z['disabled'],'primary':z['primary']} for z in q['tray']]
    for z in q['actualControlCSS']:
     if not z['disabled'] and (z['primary'] or z['label'] in ('返回','关闭','取消')):assert min(z['width'],z['height'])>=43.9,z
"""+anchor)
sys.argv=[str(h),'--case','320',*args]
exec(compile(s,str(h),'exec'),{'__file__':str(h),'__name__':'__main__','stage10_dir':opt.stage10,'locked':locked,'lockedCommit':opt.commit})
