"""Bounded playtest alias combination QA; reuse already checked-in lawful routes.
Run with Python 3.10+ / Playwright / Node and local Chromium, from the workspace
containing cat-kitchen-next (or --checkout), the lawful R50 ZIP/extraction and an
R49-browser-test Chrome fixture. The local logs must be new. They may contain
test-only save states; keep them local, never upload. No screenshot / pixel or
original-resource export. Virtual RAF for gameplay only, not a performance test.
"""
from pathlib import Path
import argparse,hashlib,json,runpy,sys
sys.dont_write_bytecode=True
ap=argparse.ArgumentParser()
ap.add_argument('--checkout',type=Path,default=Path(__file__).resolve().parents[1])
ap.add_argument('--base',type=Path,default=Path('R50-restored-clean'))
ap.add_argument('--r50-zip',type=Path,default=Path('R50-libcheck/kitchen-R50.zip'))
ap.add_argument('--phase',choices=['all','natural','terminal','night','flow','remaining','realtime-flow','realtime'],default='all')
a=ap.parse_args();C=a.checkout.resolve();BASE=a.base.resolve()
L=runpy.run_path(str(C/'tools/launch-local.py'));L['validate'](a.r50_zip.resolve(),BASE)
stage='11gdrpmfrwhetmtavr';alias='playtest-20261204'
assert L['STAGE_ALIASES'][alias]==stage
html,meta,parts=runpy.run_path(str(C/'settlement-audit/assemble-chapter-reward.py'))['build_sources'](BASE,C,C/'settlement-audit')
expected={**L['COMMON'],**L['EXPECTED'][stage]}
assert all(meta[k]==v for k,v in expected.items())
assert all(hashlib.sha256(parts[k].encode()).hexdigest()==expected[k+'SHA256'] for k in parts)
assert hashlib.sha256(html.encode()).hexdigest()==expected['entrySHA256']
assert len(L['MEDIA'].findall(html))==45 and L['MEDIA'].findall(html)==L['MEDIA'].findall((BASE/'play.html').read_text())
print('LOCKED PLAYTEST',expected,flush=True)
drivers=runpy.run_path(str(C/'qa/stage11-combined-regression.py'))['DRIVERS']
def one(s,x,y):
 assert s.count(x)==1,(x[:120],s.count(x));return s.replace(x,y,1)
def run_phase(phase):
 # Reuse the exact older validated route / instrumentation bodies, only update
 # the immutable candidate and unique local logs. Keep all old assertions.
 body=drivers[phase]
 pos=body.index("\n",body.index("print('LOCKED STAGE11'"))+1
 body=body[pos:]
 for stem in ('natural','terminal','quick','night'):
  body=body.replace('stage11-'+stem+'-check.jsonl','playtest-'+stem+'-check.jsonl')
 if phase=='night':
  # The older nested probe had the Stage8 host/native locked hashes.
  for h in ('3e6bc7f5fd9e1d506bf01c52732f0ac252c4bc0f7fd995a2c71192458350770a','888ecc169f4caa4a406e2321e9e57fb0ddebd382870059af20c6b839eae4bf88'):
   key="('"+h+"','entrySHA256')"
   body=one(body,key,key+",('4fce83a029913d0f824338d9fc5f769b606e49121b5670a50560d56d1aea41b2','hostSHA256'),('ed54f25576af07ec35a46275db41c72c14101bba7efe4b987411aaa5c14e7fa9','nativeSHA256')")
  # District rail added a conditional lift; observe the true paint height without changing it.
  body=one(body,"nlog=p.parent/","edit(\"exec(compile(s,str(H),'exec'),\",\"edit(\\\"panel(203,y-2,151,42,'rgba(33,49,39,.84)',9);\\\",\\\"panel(203,y-2,151,42+lift,'rgba(33,49,39,.84)',9);\\\")\\nedit('qaExit.rail=[203,y-2,151,42]','qaExit.rail=[203,y-2,151,42+lift]')\\nexec(compile(s,str(H),'exec'),\")\nnlog=p.parent/")
  if a.phase in ('realtime','realtime-flow'):
   x=body.index("p=C/'stage10/motion-gap/quick-motion-browser.py'")
   y=body.index("# Real-time:",x)
   body=body[:x]+"qlog=C/'stage10/motion-gap/playtest-quick-check.jsonl'\nqmeta,qrow=map(json.loads,qlog.read_text().splitlines());assert qrow['pass'] and qmeta['entrySHA']==expected['entrySHA256']\n"+body[y:]

 # The derived drivers rely on their local project-relative browser fixture.
 scope=dict(__name__='__main__',Path=Path,C=C,BASE=BASE,html=html,meta=meta,parts=parts,
            expected=expected,hashlib=hashlib,runpy=runpy,sys=sys,json=json)
 old=sys.argv
 try:exec(compile(body,'<playtest-'+phase+'>','exec'),scope)
 finally:sys.argv=old

def flow():
 # A single existing legal same-tick source case, no baseline/negative matrix.
 p=C/'dynamo-refund/dynamo-real-qa.py';s=p.read_text()
 x=s.index("C=Path('stage11-regression-check')");y=s.index("script=re.findall",x)
 s=s[:x]+"""C=locked_root;B=locked_base;D=C/'dynamo-refund'
sha=lambda x:hashlib.sha256(x.encode() if isinstance(x,str) else x).hexdigest()
html,meta,parts=locked_html,locked_meta,locked_parts
rr=parts['rules'];ss=parts['screen'];entry=html
print('FLOW_LOCKED',sha(rr),sha(ss),sha(entry),flush=True)
"""+s[y:]
 s=one(s,'stage11-natural-check.jsonl','playtest-natural-check.jsonl')
 # Keep lawful deterministic fixture search; no repeated model/partial/negative
 # matrix in this acceptance. Only coevent uses actual native touch/render.
 x=s.index('# Reuse exact real natural policy input.');y=s.index('from playwright.sync_api import sync_playwright',x)
 s=s[:x]+s[y:]
 x=s.index("log=D/'dynamo-real-check.jsonl'") if "log=D/'dynamo-real-check.jsonl'" in s else s.index("log=D/'")
 s=s[:x]+"""log=D/'playtest-flow-check.jsonl'
with log.open('x',encoding='utf8') as fd:
 fd.write(json.dumps({'screenSHA':sha(ss),'rulesSHA':sha(rr),'entrySHA':sha(entry),'fixtureSHA':sha(json.dumps(coevent['fixture'],ensure_ascii=False,separators=(',',':')))},ensure_ascii=False)+'\\n');fd.flush()
 with sync_playwright() as pw:
  br=pw.chromium.launch(executable_path=str(chrome),args=['--no-sandbox','--disable-cache','--disable-gpu-shader-disk-cache'])
  try:
   row=run(br,390,True,'coevent')
   fd.write(json.dumps(row,ensure_ascii=False)+'\\n');fd.flush()
   print('FLOW_RESULT',{k:row.get(k) for k in ('pass','w','case','purchase','receipt','gutReceipt','gutterSeen','dynSeen','trustedTouches','error')},flush=True)
   assert row['pass'] and row['gutterSeen']>0 and row['dynSeen']>0
  finally:br.close()
"""
 scope=dict(__name__='__main__',__file__=str(p),locked_root=C,locked_base=BASE,locked_html=html,locked_meta=meta,locked_parts=parts)
 exec(compile(s,str(p),'exec'),scope)

for phase in ('natural','terminal','night','flow'):
 if a.phase in ('all',phase) or a.phase in ('remaining','realtime-flow') and phase in ('night','flow') or a.phase=='realtime' and phase=='night':
  if phase=='flow':flow()
  else:run_phase(phase)
