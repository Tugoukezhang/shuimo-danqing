"""Stage11 bounded combined regression: exact three executed QA driver bodies.

Run in an authorized local QA workspace with:
  stage11-regression-check/  (copy of cat-kitchen-next source)
  R50-libcheck/kitchen-R50.zip and R50-restored-clean/ (existing lawful input)
  R49-browser-test/chrome-headless-shell-linux64/chrome-headless-shell
Python 3.12, Node and locally installed Playwright as in the observed test.
Run phases natural -> terminal -> night; numeric *.jsonl logs must not exist.
The launch-local.py H5 developer entry does not depend on this QA tool.
No media/screenshot/export; no product writes. The bodies are retained exactly
as run via stdin in the recorded regression.
"""
import argparse
DRIVERS = {
    "natural": r'''from pathlib import Path
import hashlib,runpy,sys,json
sys.dont_write_bytecode=True
C=Path('stage11-regression-check').resolve();BASE=Path('R50-restored-clean').resolve()
L=runpy.run_path(str(C/'tools/launch-local.py'));L['validate'](Path('R50-libcheck/kitchen-R50.zip'),BASE)
html,meta,parts=runpy.run_path(str(C/'stage11/assemble-stage11.py'))['build_sources'](BASE,C,C/'stage11')
expected={**L['EXPECTED']['11'],**L['COMMON']};assert all(meta[k]==v for k,v in expected.items())
assert all(hashlib.sha256(parts[k].encode()).hexdigest()==expected[k+'SHA256'] for k in parts)
assert hashlib.sha256(html.encode()).hexdigest()==expected['entrySHA256']
assert len(L['MEDIA'].findall(html))==45 and L['MEDIA'].findall(html)==L['MEDIA'].findall((BASE/'play.html').read_text())
print('LOCKED STAGE11', {k:meta[k] for k in expected},flush=True)
p=C/'release/full-natural-release.py';s=p.read_text()
def edit(a,b):
 global s
 assert s.count(a)==1,(a[:100],s.count(a));s=s.replace(a,b,1)
a=s.index('if A.release:');b=s.index('html=html.encode()',a)
s=s[:a]+"html,meta=locked_html,locked_meta\nassert meta['entrySHA256']==A.entry_sha and meta['screenSHA256']==A.screen_sha\n"+s[b:]
edit("src=(here.parent/'qa-terminal/terminal-controlled.py').read_text()", "src=(here.parent/'combat/terminal/terminal-controlled.py').read_text()")
log=C/'release/stage11-natural-check.jsonl'
sys.argv=[str(p),'--release',str(C/'release'),'--checkout',str(C),'--base',str(BASE),'--log',str(log),'--entry-sha',expected['entrySHA256'],'--screen-sha',expected['screenSHA256']]
exec(compile(s,str(p),'exec'),{'__file__':str(p),'__name__':'__main__','locked_html':html,'locked_meta':meta})
rows=list(map(json.loads,log.read_text().splitlines()))[1:]
print('NATURAL_RESULT',[(r['viewport'],r['passed'],r.get('terminal'),r.get('terminalT'),r.get('trustedTouches'),r.get('terminalSHA'),r.get('error')) for r in rows],flush=True)
assert len(rows)==2 and all(r['passed'] for r in rows)
''',
    "terminal": r'''from pathlib import Path
import hashlib,runpy,sys,json
sys.dont_write_bytecode=True
C=Path('stage11-regression-check').resolve();BASE=Path('R50-restored-clean').resolve()
L=runpy.run_path(str(C/'tools/launch-local.py'));L['validate'](Path('R50-libcheck/kitchen-R50.zip'),BASE)
html,meta,parts=runpy.run_path(str(C/'stage11/assemble-stage11.py'))['build_sources'](BASE,C,C/'stage11')
expected={**L['EXPECTED']['11'],**L['COMMON']};assert all(meta[k]==v for k,v in expected.items())
assert all(hashlib.sha256(parts[k].encode()).hexdigest()==expected[k+'SHA256'] for k in parts)
assert hashlib.sha256(html.encode()).hexdigest()==expected['entrySHA256']
assert len(L['MEDIA'].findall(html))==45 and L['MEDIA'].findall(html)==L['MEDIA'].findall((BASE/'play.html').read_text())
print('LOCKED STAGE11', {k:meta[k] for k in expected},flush=True)
p=C/'release/terminal-release-qa.py';s=p.read_text()
def edit(a,b):
 global s
 assert s.count(a)==1,(a[:100],s.count(a));s=s.replace(a,b,1)
a=s.index('joint=bool(');b=s.index('sha=lambda',a)
s=s[:a]+"joint=True\nhtml,meta=locked_html,locked_meta\n"+s[b:]
edit("natural=(here.parent/'qa-natural/recovered-natural.py').read_text()", "natural=(here.parent/'combat/terminal/terminal-natural.py').read_text()")
edit("hist=[json.loads(l) for l in (here.parent/'qa-natural/recovered-natural-first.jsonl').read_text().splitlines()][1:]", "hist=[json.loads(l) for l in (here/'stage11-natural-check.jsonl').read_text().splitlines()][1:]")
# Actual fresh native route state -> older schema fixture: remove only the explicit
# rule-version marker; no HP, time, state or outcome manipulation.
edit("prior=hist[0];init=prior['steps'][0 if loss else 1]['state']", "prior=hist[0];init=dict(prior['steps'][0 if loss else 1]['state']);assert init.pop('freezeRuleVersion')==1")
# Only representative old win/320 and loss/390, not repeat four previous matrices.
edit("if A.case is None or A.case==('loss' if loss else 'win'):emit(run(br,w,h,loss))","if (w==320 and not loss) or (w==390 and loss):emit(run(br,w,h,loss))")
# Earlier broad FX could include unrelated real repair. Require the actual
# fatal-chef impact sprite timing (original 240ms), plus original modal gate.
edit("assert o['firstImpactAge']>=240 and o['firstImpactAge']<280 and o['firstModalAge']>=720","fatal=[v['age'] for v in frames if any(k=='fx' and d==[0,256,128,128] for k,d in v['calls'])];o['firstFatalImpactAge']=min(fatal) if fatal else None;assert fatal and 240<=min(fatal)<280 and o['firstModalAge']>=720")
log=C/'release/stage11-terminal-check.jsonl'
sys.argv=[str(p),'--release',str(C/'release'),'--checkout',str(C),'--log',str(log),'--entry-sha',expected['entrySHA256'],'--screen-sha',expected['screenSHA256'],'--geometry-guard']
exec(compile(s,str(p),'exec'),{'__file__':str(p),'__name__':'__main__','locked_html':html,'locked_meta':meta})
rows=list(map(json.loads,log.read_text().splitlines()))[1:]
print('TERMINAL_RESULT',[{k:r.get(k) for k in ['viewport','case','passed','rawSHA','sameTerminalState','firstFlightAge','firstImpactAge','firstFatalImpactAge','firstModalAge','actualResultGuardHeld','trustedTouches','error']} for r in rows],flush=True)
assert len(rows)==2 and all(r['passed'] for r in rows)
''',
    "night": r'''from pathlib import Path
import hashlib,runpy,sys,json
sys.dont_write_bytecode=True
C=Path('stage11-regression-check').resolve();BASE=Path('R50-restored-clean').resolve()
L=runpy.run_path(str(C/'tools/launch-local.py'));L['validate'](Path('R50-libcheck/kitchen-R50.zip'),BASE)
html,meta,parts=runpy.run_path(str(C/'stage11/assemble-stage11.py'))['build_sources'](BASE,C,C/'stage11')
expected={**L['EXPECTED']['11'],**L['COMMON']};assert all(meta[k]==v for k,v in expected.items())
assert all(hashlib.sha256(parts[k].encode()).hexdigest()==expected[k+'SHA256'] for k in parts)
assert hashlib.sha256(html.encode()).hexdigest()==expected['entrySHA256']
assert len(L['MEDIA'].findall(html))==45 and L['MEDIA'].findall(html)==L['MEDIA'].findall((BASE/'play.html').read_text())
print('LOCKED STAGE11', {k:meta[k] for k in expected},flush=True)
def execute(p,s,args):
 oldargv=sys.argv
 try:
  sys.argv=[str(p),*args]
  exec(compile(s,str(p),'exec'),{'__file__':str(p),'__name__':'__main__','locked_html':html,'locked_meta':meta,'locked_parts':parts})
 finally:sys.argv=oldargv
def edit(a,b):
 global s
 assert s.count(a)==1,(a[:100],s.count(a));s=s.replace(a,b,1)
p=C/'stage10/motion-gap/quick-motion-browser.py';s=p.read_text()
for old,k in [('3b47a2870a8de858092d2f02fe522ee06d57e7b4e13fa7f810c8d3b4024e22e0','screenSHA256'),('8e91bde3ddbf76029493b14f2ae2b2e43501c01295b762400313e3a6fe25a941','rulesSHA256'),('3e6bc7f5fd9e1d506bf01c52732f0ac252c4bc0f7fd995a2c71192458350770a','entrySHA256')]:edit(old,expected[k])
a=s.index('html,meta,out=');b=s.index('assert all(meta',a)
s=s[:a]+'html,meta,out=locked_html,locked_meta,locked_parts\n'+s[b:]
a=s.index("old=out['screen'];screen=");b=s.index('entry=html.replace',a)
s=s[:a]+"old=out['screen'];screen=old;assert A.candidate and sha(screen)==EXPECTED['screenSHA256']\n"+s[b:]
a=s.index('  seen=[]\n');b=s.index("  q=f();assert q['page']=='raid'",a)
s=s[:a]+"""  c=next(v for v in f()['cards'] if v['kind']=='橘猫');tap(c['x']+c['w']/2,c['y']+c['h']/2,'橘猫')
  q=f();preview=q['preview'];assert q['selected']==preview['kind']==c['kind'] and preview['index']==c['index']
  assert [v['kind'] for v in q['cards'] if v['selected']]==[c['kind']]
  actual=preview['draw'];key,src=expected_crop(c['kind'],2,actual);assert actual['key']==key and actual['source']==src
  assert any(abs(t['x']-c['x'])<.01 and abs(t['y']-c['y'])<.01 and t['w']==c['w'] and t['h']==c['h'] for t in q['targets'])
  r['cards'].append({**c,'actualPreview':preview,'selected':q['selected'],'cardPage':q['catPage']})
  label('独行');label('开始夜访')
"""+s[b:]
qlog=p.parent/'stage11-quick-check.jsonl'
execute(p,s,['--candidate','--width','320','--log',str(qlog)])
qmeta,qrow=map(json.loads,qlog.read_text().splitlines());assert qmeta['screenSHA']==expected['screenSHA256'] and qmeta['entrySHA']==expected['entrySHA256']
print('QUICK_RESULT',qrow.get('pass'),qrow.get('trustedTouches'),qrow.get('error'),qrow.get('pawRule',{}).get('stateSHA'),qrow.get('skillRule',{}).get('stateSHA'),qrow.get('reload',{}).get('savedSHA'),flush=True)
# Real-time: reuse exact accepted Stage9 nested probe and Stage10 rail anchor.
p=C/'readability/night-controls/night-controls-browser.py';s=p.read_text()
edit('release-stage6/map-night-exit/night-exit-browser.py','release/map-night-exit/night-exit-browser.py')
for old,k in [('cac63b638232446a222f5ea40df67808646115359d0267b98820f961fe5ff03b','screenSHA256'),('8e91bde3ddbf76029493b14f2ae2b2e43501c01295b762400313e3a6fe25a941','rulesSHA256'),('888ecc169f4caa4a406e2321e9e57fb0ddebd382870059af20c6b839eae4bf88','entrySHA256')]:edit(old,expected[k])
edit("html,meta,components=runpy.run_path(str(S8/'assemble-causal-vfx.py'))['build_sources'](B,C,S8,game=G,release=N/'restore-git-release-fbe67f5',ground=N/'restore-git-ground-d1f15f9')","html,meta,components=locked_html,locked_meta,locked_parts")
edit("src=runpy.run_path(str(D/'night-controls-adapter.py'))['adapt_screen'](old,(D/'night-controls.js').read_text()) if A.candidate else old","src=old;assert A.candidate and sha(src)==expected['screenSHA256']")
edit("sub('  const nav=buttons.splice(start);',", "sub('  const nav=buttons.splice(start);buttons.unshift(...KitchenCameraTouch.railTargets(nav,203,y-2,354,bottom-1));',")
edit("const nav=buttons.splice(start);')", "const nav=buttons.splice(start);buttons.unshift(...KitchenCameraTouch.railTargets(nav,203,y-2,354,bottom-1));')")
edit("exec(compile(s,str(H),'exec'),{'__file__':str(__file__),'__name__':'__main__'})", "exec(compile(s,str(H),'exec'),{'__file__':str(__file__),'__name__':'__main__','locked_html':locked_html,'locked_meta':locked_meta,'locked_parts':locked_parts})")
nlog=p.parent/'stage11-night-check.jsonl'
execute(p,s,['--candidate','--width','390','--map','9','--log',str(nlog)])
nmeta,nrow=map(json.loads,nlog.read_text().splitlines())
print('NIGHT_RESULT',{k:nrow.get(k) for k in ['pass','viewport','map','trustedTouches','pauseStable','maxBodyRail','railFootFrames','railExitFrames','maxGateToast','toastExitFrames','winRecord','error']},'samples',len(nrow.get('samples',[])),'retreat',len(nrow.get('retreat',[])),flush=True)
assert nmeta['actualScreen']==expected['screenSHA256'] and nmeta['actualEntry']==expected['entrySHA256']
assert qrow['pass'] and nrow['pass']
''',
}
if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("phase", choices=tuple(DRIVERS))
    a = p.parse_args()
    for label, body in DRIVERS.items():
        compile(body, "<stage11-"+label+">", "exec")
    exec(compile(DRIVERS[a.phase], "<stage11-"+a.phase+">", "exec"),
         {"__name__": "__main__"})
