"""Compose optional first-build wrong-slot action feedback in memory."""
from pathlib import Path
import hashlib,re,runpy,subprocess
BASE={
 'rulesSHA256':'48c27f661f37c3eb3f772796b6021c55cf27917ca00e0ad2e8265cde96f724ae',
 'screenSHA256':'05f17a818bc92123809320ea7d6a6d10a271c2f20977b9fab07d0aaafab3c9fc',
 'entrySHA256':'869371887e9ed12ec6d4f1875a54a23457c4fc3d3221b94f0a8935cd0855af36',
 'hostSHA256':'80659096dadfcbc0b545b4bb7267481e74ba34fbc2328007425b5bd050e9c4f6',
 'nativeSHA256':'bad4099f1378f4443d7e0a8e7c21e38209e701c66918b9467d2128b10705e041',
}
FINAL={**BASE,
 'screenSHA256':'509a77994caefbd8dca1b2def8911c66fa1786996666353d40ed87e1b2c2a2df',
 'entrySHA256':'710bb58f8b333435eaeec2c15b971fd80c6e9074db1aac08cbe80183d3393c64',
}
ADAPTER_SHA='096b75fc1538f4fedbf4bdd2283234d70d4b875fd842c2e40df344810475219a'
def sha(v):return hashlib.sha256(v if isinstance(v,bytes) else v.encode('utf-8')).hexdigest()
def build_sources(root,checkout,stage):
 root,checkout,stage=map(lambda p:Path(p).resolve(),(root,checkout,stage))
 html,meta,parts=runpy.run_path(str(checkout/'menu-audit/assemble-lobby-status.py'))['build_sources'](root,checkout,checkout/'menu-audit')
 if set(parts)!={'rules','screen','host','native'} or sha(html)!=BASE['entrySHA256'] or any(meta[k]!=v for k,v in BASE.items()) or any(sha(v)!=BASE[k+'SHA256'] for k,v in parts.items()):
  raise ValueError('Exact 11gdrpmfrwhetm base required')
 adapter=(stage/'wrong-slot-guide-adapter.py').resolve()
 if stage not in adapter.parents or sha(adapter.read_bytes())!=ADAPTER_SHA:raise ValueError('Tutorial adapter hash differs')
 out={**parts,'screen':runpy.run_path(str(adapter))['adapt_screen'](parts['screen'])}
 if html.count(parts['screen'])!=1:raise ValueError('Component not unique')
 subprocess.run(['node','--check'],input=out['screen'],text=True,capture_output=True,check=True)
 entry=html.replace(parts['screen'],out['screen'],1)
 media=re.compile(r"""data:[^;,\s"']+;base64,[A-Za-z0-9+/=]+""")
 if len(media.findall(html))!=45 or media.findall(entry)!=media.findall(html):raise ValueError('Original media changed')
 if sha(entry)!=FINAL['entrySHA256'] or any(sha(v)!=FINAL[k+'SHA256'] for k,v in out.items()):raise ValueError('Unexpected tutorial checkpoint')
 return entry,{**meta,**FINAL,'entryBytes':len(entry.encode('utf-8')),'wrongSlotGuideFeedbackOnly':True},out
