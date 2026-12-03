"""Compose optional ordinary first-threat guidance in memory."""
from pathlib import Path
import hashlib,re,runpy,subprocess
BASE={
 'rulesSHA256':'48c27f661f37c3eb3f772796b6021c55cf27917ca00e0ad2e8265cde96f724ae',
 'screenSHA256':'509a77994caefbd8dca1b2def8911c66fa1786996666353d40ed87e1b2c2a2df',
 'entrySHA256':'710bb58f8b333435eaeec2c15b971fd80c6e9074db1aac08cbe80183d3393c64',
 'hostSHA256':'80659096dadfcbc0b545b4bb7267481e74ba34fbc2328007425b5bd050e9c4f6',
 'nativeSHA256':'bad4099f1378f4443d7e0a8e7c21e38209e701c66918b9467d2128b10705e041',
}
FINAL={**BASE,
 'screenSHA256':'5a1ef5889b596694bb11f08f57d6afd6031d1e0e4abc5c23ffd5dc283d8a9a50',
 'entrySHA256':'ce49ac266342f5306ad696d1e4329db9bbfe5133020b827dcd7da3ac043da80b',
}
ADAPTER_SHA='80eecc03772e05101b8628e3e3b1d30da6d2076478510fbcbf6975487e07e33d'
def sha(v):return hashlib.sha256(v if isinstance(v,bytes) else v.encode('utf-8')).hexdigest()
def build_sources(root,checkout,stage):
 root,checkout,stage=map(lambda p:Path(p).resolve(),(root,checkout,stage))
 html,meta,parts=runpy.run_path(str(checkout/'tutorial-audit/assemble-wrong-slot-guide.py'))['build_sources'](root,checkout,checkout/'tutorial-audit')
 if set(parts)!={'rules','screen','host','native'} or sha(html)!=BASE['entrySHA256'] or any(meta[k]!=v for k,v in BASE.items()) or any(sha(v)!=BASE[k+'SHA256'] for k,v in parts.items()):
  raise ValueError('Exact 11gdrpmfrwhetmt base required')
 adapter=(stage/'threat-guide-adapter.py').resolve()
 if stage not in adapter.parents or sha(adapter.read_bytes())!=ADAPTER_SHA:raise ValueError('Threat hint adapter hash differs')
 out={**parts,'screen':runpy.run_path(str(adapter))['adapt_screen'](parts['screen'])}
 if html.count(parts['screen'])!=1:raise ValueError('Component not unique')
 subprocess.run(['node','--check'],input=out['screen'],text=True,capture_output=True,check=True)
 entry=html.replace(parts['screen'],out['screen'],1)
 media=re.compile(r"""data:[^;,\s"']+;base64,[A-Za-z0-9+/=]+""")
 if len(media.findall(html))!=45 or media.findall(entry)!=media.findall(html):raise ValueError('Original media changed')
 if sha(entry)!=FINAL['entrySHA256'] or any(sha(v)!=FINAL[k+'SHA256'] for k,v in out.items()):raise ValueError('Unexpected threat hint checkpoint')
 return entry,{**meta,**FINAL,'entryBytes':len(entry.encode('utf-8')),'ordinaryThreatGuideAdviceOnly':True},out
