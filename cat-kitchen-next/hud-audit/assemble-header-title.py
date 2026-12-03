"""Compose optional HUD title line separation in memory."""
from pathlib import Path
import hashlib,re,runpy,subprocess
BASE={
 'rulesSHA256':'48c27f661f37c3eb3f772796b6021c55cf27917ca00e0ad2e8265cde96f724ae',
 'screenSHA256':'be8c24c6a337ab57dd7e2c4f351d327c5acf174a9decead6ce7d20e993682ef3',
 'entrySHA256':'1788b892ae656b0c70455ce4aade557a71bff29b052236ab5529e3f93318b167',
 'hostSHA256':'80659096dadfcbc0b545b4bb7267481e74ba34fbc2328007425b5bd050e9c4f6',
 'nativeSHA256':'bad4099f1378f4443d7e0a8e7c21e38209e701c66918b9467d2128b10705e041',
}
FINAL={**BASE,
 'screenSHA256':'040a31be471072d01a1f9dcc219e417b03af4de0e0a606f996e8f5d2cde4834f',
 'entrySHA256':'e8b3863971510e76240fc4c8281fd68e364b17773140c3381200b3103186637a',
}
ADAPTER_SHA='c98257c72d3bfd7aae251ddccf81a8d8f3d1871f4c1841792af1558881b3ba49'
def sha(v):return hashlib.sha256(v if isinstance(v,bytes) else v.encode('utf-8')).hexdigest()
def build_sources(root,checkout,stage):
 root,checkout,stage=map(lambda p:Path(p).resolve(),(root,checkout,stage))
 html,meta,parts=runpy.run_path(str(checkout/'motion-audit/assemble-expired-hurt.py'))['build_sources'](root,checkout,checkout/'motion-audit')
 if set(parts)!={'rules','screen','host','native'} or sha(html)!=BASE['entrySHA256'] or any(meta[k]!=v for k,v in BASE.items()) or any(sha(v)!=BASE[k+'SHA256'] for k,v in parts.items()):
  raise ValueError('Exact 11gdrpmfrwhe base required')
 adapter=(stage/'header-title-adapter.py').resolve()
 if stage not in adapter.parents or sha(adapter.read_bytes())!=ADAPTER_SHA:raise ValueError('HUD adapter hash differs')
 out={**parts,'screen':runpy.run_path(str(adapter))['adapt_screen'](parts['screen'])}
 if html.count(parts['screen'])!=1:raise ValueError('Component not unique')
 subprocess.run(['node','--check'],input=out['screen'],text=True,capture_output=True,check=True)
 entry=html.replace(parts['screen'],out['screen'],1)
 media=re.compile(r"""data:[^;,\s"']+;base64,[A-Za-z0-9+/=]+""")
 if len(media.findall(html))!=45 or media.findall(entry)!=media.findall(html):raise ValueError('Original media changed')
 if sha(entry)!=FINAL['entrySHA256'] or any(sha(v)!=FINAL[k+'SHA256'] for k,v in out.items()):raise ValueError('Unexpected HUD checkpoint')
 return entry,{**meta,**FINAL,'entryBytes':len(entry.encode('utf-8')),'headerTitleBaselineOnly':True},out
