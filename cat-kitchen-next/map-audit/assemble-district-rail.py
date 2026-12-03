"""Assemble optional district rail checkpoint in memory."""
from pathlib import Path
import hashlib,re,runpy,subprocess
BASE={
 'rulesSHA256':'48c27f661f37c3eb3f772796b6021c55cf27917ca00e0ad2e8265cde96f724ae',
 'screenSHA256':'b0064dc86ec53b50a5264ff61399884912573a7aa0c2fa374081fdc609d37f00',
 'entrySHA256':'67376c521f7c95c7cb188d93f347f961770e8345c3669f47d662dd769164c851',
 'hostSHA256':'4fce83a029913d0f824338d9fc5f769b606e49121b5670a50560d56d1aea41b2',
 'nativeSHA256':'ed54f25576af07ec35a46275db41c72c14101bba7efe4b987411aaa5c14e7fa9',
}
FINAL={**BASE,
 'screenSHA256':'055544d2c52839855fc424b7337b0401f6e9cd41b1ca2e5ac798b8cc6710f234',
 'entrySHA256':'9930dd0f062a1379860f3ab181aec8122796b5aef2f5cb795da0e6c43e92bd40',
}
ADAPTER_SHA='50e0c5243c2db5b4611276f9bf5321f3693222a84b19d69660c67dd19aec136e'
def sha(v):return hashlib.sha256(v if isinstance(v,bytes) else v.encode('utf-8')).hexdigest()
def build_sources(root,checkout,stage):
 root,checkout,stage=map(lambda p:Path(p).resolve(),(root,checkout,stage))
 html,meta,parts=runpy.run_path(str(checkout/'map-audit/assemble-focus-status.py'))['build_sources'](root,checkout,checkout/'map-audit')
 if set(parts)!={'rules','screen','host','native'} or sha(html)!=BASE['entrySHA256'] or any(meta[k]!=v for k,v in BASE.items()) or any(sha(v)!=BASE[k+'SHA256'] for k,v in parts.items()):
  raise ValueError('Exact 11gdrpmf base required')
 adapter=(stage/'district-rail-adapter.py').resolve()
 if stage not in adapter.parents or sha(adapter.read_bytes())!=ADAPTER_SHA:raise ValueError('Rail adapter hash differs')
 out={**parts,'screen':runpy.run_path(str(adapter))['adapt_screen'](parts['screen'])}
 if html.count(parts['screen'])!=1:raise ValueError('Component not unique')
 subprocess.run(['node','--check'],input=out['screen'],text=True,capture_output=True,check=True)
 entry=html.replace(parts['screen'],out['screen'],1)
 media=re.compile(r"""data:[^;,\s"']+;base64,[A-Za-z0-9+/=]+""")
 if len(media.findall(html))!=45 or media.findall(entry)!=media.findall(html):raise ValueError('Original media changed')
 if sha(entry)!=FINAL['entrySHA256'] or any(sha(v)!=FINAL[k+'SHA256'] for k,v in out.items()):raise ValueError('Unexpected rail checkpoint')
 return entry,{**meta,**FINAL,'entryBytes':len(entry.encode('utf-8')),'districtRailLayoutOnly':True},out
