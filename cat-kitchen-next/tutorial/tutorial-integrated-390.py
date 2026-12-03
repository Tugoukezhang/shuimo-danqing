"""One actual integrated 390px repair/shortage/recovery regression.
Uses independent original browser test functions in-process, no media writes.
"""
import importlib.util
import json
from pathlib import Path
import sys
import runpy
qa=Path(__file__).resolve().parent
root=qa.parents[1]
# Load the already-tested function definitions without executing its CLI runner.
source=qa/'tutorial-browser.py'
ns={'__file__':str(source),'__name__':'guide_replay'}
original_argv=sys.argv
sys.argv=[str(source),'--log',str(qa/'unused-integrated-name.jsonl')]
try:
    pre=source.read_text().split("log=a.log.resolve();",1)[0]
    exec(compile(pre,str(source),'exec'),ns)
finally:sys.argv=original_argv
checkout=root/'kitchen-next-20261203/reconstructed'
assemble=runpy.run_path(str(checkout/'tools/assemble-r50.py'))
html,meta=assemble['build'](root/'R50-restored-clean',checkout,True)
assert meta['entrySHA256'].startswith('766dc351'),meta
assert meta['screenSHA256'].startswith('4d9d8ec6'),meta
assert meta['rulesSHA256'].startswith('1df141'),meta
observed=ns['instrument'](html).encode()
meta['observerEntrySHA256']=ns['m'].sha(observed)
meta['observerSHA256']=ns['m'].sha(ns['HOOK'])
meta['kind']='combined source'
from playwright.sync_api import sync_playwright
log=qa/'tutorial-integrated-390.jsonl'
with log.open('x') as stream:
    stream.write(json.dumps(meta)+'\n');stream.flush()
    with sync_playwright() as pw:
        b=pw.chromium.launch(executable_path=str(ns['chrome']),args=['--no-sandbox','--disable-gpu-shader-disk-cache','--disable-cache','--disk-cache-size=1','--media-cache-size=1'])
        try:result=ns['test'](b,observed,'candidate',390,844,'repair')
        finally:b.close()
    stream.write(json.dumps(result,ensure_ascii=False)+'\n')
print(json.dumps({k:result.get(k) for k in ('variant','viewport','case','ok','touches','actualTrustedTouches','error','pageErrors')},ensure_ascii=False))
assert result['ok'],result.get('error')
