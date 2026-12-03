"""Compose the optional focus-map layout checkpoint in memory."""
from pathlib import Path
import hashlib,re,runpy,subprocess
BASE={
 'rulesSHA256':'48c27f661f37c3eb3f772796b6021c55cf27917ca00e0ad2e8265cde96f724ae',
 'screenSHA256':'e965a63a06b7bbb24ba18e74399dc93b9e0e397160e610c15523d34dff8cb023',
 'entrySHA256':'95a8128e9e1dfa978be6ce8c0017240ff7de30749029d6da7a57eddcbd05ddf9',
 'hostSHA256':'4fce83a029913d0f824338d9fc5f769b606e49121b5670a50560d56d1aea41b2',
 'nativeSHA256':'ed54f25576af07ec35a46275db41c72c14101bba7efe4b987411aaa5c14e7fa9',
}
FINAL={**BASE,
 'screenSHA256':'b0064dc86ec53b50a5264ff61399884912573a7aa0c2fa374081fdc609d37f00',
 'entrySHA256':'67376c521f7c95c7cb188d93f347f961770e8345c3669f47d662dd769164c851',
}
ADAPTER_SHA='c74e3ca6144da4a9694597d4948ed969c5b8d06d40cefe99b3f9bd0dcb78ce54'
def sha(v):return hashlib.sha256(v if isinstance(v,bytes) else v.encode('utf-8')).hexdigest()
def build_sources(root,checkout,stage):
 root,checkout,stage=map(lambda p:Path(p).resolve(),(root,checkout,stage))
 html,meta,parts=runpy.run_path(str(checkout/'map-audit/assemble-map-status.py'))['build_sources'](root,checkout,checkout/'map-audit')
 if set(parts)!={'rules','screen','host','native'} or sha(html)!=BASE['entrySHA256'] or any(meta[k]!=v for k,v in BASE.items()) or any(sha(v)!=BASE[k+'SHA256'] for k,v in parts.items()):
  raise ValueError('Exact 11gdrpm base required')
 adapter=(stage/'focus-status-adapter.py').resolve()
 if stage not in adapter.parents or sha(adapter.read_bytes())!=ADAPTER_SHA:raise ValueError('Focus adapter hash differs')
 out={**parts,'screen':runpy.run_path(str(adapter))['adapt_screen'](parts['screen'])}
 if html.count(parts['screen'])!=1:raise ValueError('Component not unique')
 subprocess.run(['node','--check'],input=out['screen'],text=True,capture_output=True,check=True)
 entry=html.replace(parts['screen'],out['screen'],1)
 media=re.compile(r"""data:[^;,\s"']+;base64,[A-Za-z0-9+/=]+""")
 if len(media.findall(html))!=45 or media.findall(entry)!=media.findall(html):raise ValueError('Original media changed')
 if sha(entry)!=FINAL['entrySHA256'] or any(sha(v)!=FINAL[k+'SHA256'] for k,v in out.items()):raise ValueError('Unexpected focus map checkpoint')
 return entry,{**meta,**FINAL,'entryBytes':len(entry.encode('utf-8')),'focusStatusLayoutOnly':True},out
