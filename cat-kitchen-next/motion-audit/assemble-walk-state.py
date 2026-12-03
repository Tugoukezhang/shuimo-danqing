"""Compose the optional walk-state continuity checkpoint in memory."""
from pathlib import Path
import hashlib,re,runpy,subprocess
BASE={
 'rulesSHA256':'48c27f661f37c3eb3f772796b6021c55cf27917ca00e0ad2e8265cde96f724ae',
 'screenSHA256':'055544d2c52839855fc424b7337b0401f6e9cd41b1ca2e5ac798b8cc6710f234',
 'entrySHA256':'9930dd0f062a1379860f3ab181aec8122796b5aef2f5cb795da0e6c43e92bd40',
 'hostSHA256':'4fce83a029913d0f824338d9fc5f769b606e49121b5670a50560d56d1aea41b2',
 'nativeSHA256':'ed54f25576af07ec35a46275db41c72c14101bba7efe4b987411aaa5c14e7fa9',
}
FINAL={**BASE,
 'screenSHA256':'56448ab527fa663bb540b8d5bd7963e0ce90c7dfaf519506c9590fc5bde6d01e',
 'entrySHA256':'08a7f2526b22b80e1147dfbea648d55f90354926f7eef178a2d4bc8d7d12e815',
}
ADAPTER_SHA='584be1d14f91ca6635d027c7233622cfd17471d47762c851abee8a7f3b00311b'
def sha(v):return hashlib.sha256(v if isinstance(v,bytes) else v.encode('utf-8')).hexdigest()
def build_sources(root,checkout,stage):
 root,checkout,stage=map(lambda p:Path(p).resolve(),(root,checkout,stage))
 html,meta,parts=runpy.run_path(str(checkout/'map-audit/assemble-district-rail.py'))['build_sources'](root,checkout,checkout/'map-audit')
 if set(parts)!={'rules','screen','host','native'} or sha(html)!=BASE['entrySHA256'] or any(meta[k]!=v for k,v in BASE.items()) or any(sha(v)!=BASE[k+'SHA256'] for k,v in parts.items()):
  raise ValueError('Exact 11gdrpmfr base required')
 adapter=(stage/'walk-state-adapter.py').resolve()
 if stage not in adapter.parents or sha(adapter.read_bytes())!=ADAPTER_SHA:raise ValueError('Walk adapter hash differs')
 out={**parts,'screen':runpy.run_path(str(adapter))['adapt_screen'](parts['screen'])}
 if html.count(parts['screen'])!=1:raise ValueError('Component not unique')
 subprocess.run(['node','--check'],input=out['screen'],text=True,capture_output=True,check=True)
 entry=html.replace(parts['screen'],out['screen'],1)
 media=re.compile(r"""data:[^;,\s"']+;base64,[A-Za-z0-9+/=]+""")
 if len(media.findall(html))!=45 or media.findall(entry)!=media.findall(html):raise ValueError('Original media changed')
 if sha(entry)!=FINAL['entrySHA256'] or any(sha(v)!=FINAL[k+'SHA256'] for k,v in out.items()):raise ValueError('Unexpected walk checkpoint')
 return entry,{**meta,**FINAL,'entryBytes':len(entry.encode('utf-8')),'walkStateOnly':True},out
