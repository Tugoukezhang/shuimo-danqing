"""Compose optional expired-hurt proof, with the original gameplay save unchanged."""
from pathlib import Path
import hashlib,re,runpy,subprocess
BASE={
 'rulesSHA256':'48c27f661f37c3eb3f772796b6021c55cf27917ca00e0ad2e8265cde96f724ae',
 'screenSHA256':'782341805dc7b8ff42041a619a7e0f93990492db4ec03a4a87d39ae6fdd06a92',
 'entrySHA256':'b4b6df0a39b70a006fac24a696ed76fd205a28da77da79b93bad8d4f33b0c93d',
 'hostSHA256':'4fce83a029913d0f824338d9fc5f769b606e49121b5670a50560d56d1aea41b2',
 'nativeSHA256':'ed54f25576af07ec35a46275db41c72c14101bba7efe4b987411aaa5c14e7fa9',
}
FINAL={**BASE,
 'screenSHA256':'be8c24c6a337ab57dd7e2c4f351d327c5acf174a9decead6ce7d20e993682ef3',
 'entrySHA256':'1788b892ae656b0c70455ce4aade557a71bff29b052236ab5529e3f93318b167',
 'hostSHA256':'80659096dadfcbc0b545b4bb7267481e74ba34fbc2328007425b5bd050e9c4f6',
 'nativeSHA256':'bad4099f1378f4443d7e0a8e7c21e38209e701c66918b9467d2128b10705e041',
}
ADAPTER_SHA='d2edee387c479352c16b15ee1c048552e6f334710d0666a537f77427134acdff'
def sha(v):return hashlib.sha256(v if isinstance(v,bytes) else v.encode('utf-8')).hexdigest()
def build_sources(root,checkout,stage):
 root,checkout,stage=map(lambda p:Path(p).resolve(),(root,checkout,stage))
 html,meta,parts=runpy.run_path(str(checkout/'motion-audit/assemble-direct-hurt.py'))['build_sources'](root,checkout,checkout/'motion-audit')
 if set(parts)!={'rules','screen','host','native'} or sha(html)!=BASE['entrySHA256'] or any(meta[k]!=v for k,v in BASE.items()) or any(sha(v)!=BASE[k+'SHA256'] for k,v in parts.items()):
  raise ValueError('Exact 11gdrpmfrwh base required')
 adapter=(stage/'expired-hurt-adapter.py').resolve()
 if stage not in adapter.parents or sha(adapter.read_bytes())!=ADAPTER_SHA:raise ValueError('Expiry adapter hash differs')
 step=runpy.run_path(str(adapter));out=dict(parts)
 for kind in ('screen','host','native'):
  out[kind]=step['adapt_component'](kind,parts[kind])
  subprocess.run(['node','--check'],input=out[kind],text=True,capture_output=True,check=True)
 entry=html
 for kind in ('screen','host'):
  if entry.count(parts[kind])!=1:raise ValueError('Component not unique: '+kind)
  entry=entry.replace(parts[kind],out[kind],1)
 media=re.compile(r"""data:[^;,\s"']+;base64,[A-Za-z0-9+/=]+""")
 if len(media.findall(html))!=45 or media.findall(entry)!=media.findall(html):raise ValueError('Original media changed')
 if sha(entry)!=FINAL['entrySHA256'] or any(sha(v)!=FINAL[k+'SHA256'] for k,v in out.items()):raise ValueError('Unexpected expiry checkpoint')
 return entry,{**meta,**FINAL,'entryBytes':len(entry.encode('utf-8')),'expiredHurtProofOnly':True},out
