"""Compose optional single direct water splash anchor in memory."""
from pathlib import Path
import hashlib,re,runpy,subprocess
BASE={
 'rulesSHA256':'48c27f661f37c3eb3f772796b6021c55cf27917ca00e0ad2e8265cde96f724ae',
 'screenSHA256':'5a1ef5889b596694bb11f08f57d6afd6031d1e0e4abc5c23ffd5dc283d8a9a50',
 'entrySHA256':'ce49ac266342f5306ad696d1e4329db9bbfe5133020b827dcd7da3ac043da80b',
 'hostSHA256':'80659096dadfcbc0b545b4bb7267481e74ba34fbc2328007425b5bd050e9c4f6',
 'nativeSHA256':'bad4099f1378f4443d7e0a8e7c21e38209e701c66918b9467d2128b10705e041',
}
FINAL={**BASE,
 'screenSHA256':'0935799450215d18af70a21cfbf01096dd9f8e3791e998b81ddb97b1e895a8e7',
 'entrySHA256':'c1a06081f47721acae18eeb63c87c989a6598e8868c45eafaf1ee0e9c61192df',
}
ADAPTER_SHA='8c1e77979fed36173cdf8a7712b66caa7003ce7d50175ac64e72bdfec5cfc8c0'
def sha(v):return hashlib.sha256(v if isinstance(v,bytes) else v.encode('utf-8')).hexdigest()
def build_sources(root,checkout,stage):
 root,checkout,stage=map(lambda p:Path(p).resolve(),(root,checkout,stage))
 html,meta,parts=runpy.run_path(str(checkout/'tutorial-audit/assemble-threat-guide.py'))['build_sources'](root,checkout,checkout/'tutorial-audit')
 if set(parts)!={'rules','screen','host','native'} or sha(html)!=BASE['entrySHA256'] or any(meta[k]!=v for k,v in BASE.items()) or any(sha(v)!=BASE[k+'SHA256'] for k,v in parts.items()):
  raise ValueError('Exact 11gdrpmfrwhetmta base required')
 adapter=(stage/'water-splash-adapter.py').resolve()
 if stage not in adapter.parents or sha(adapter.read_bytes())!=ADAPTER_SHA:raise ValueError('Water splash adapter hash differs')
 out={**parts,'screen':runpy.run_path(str(adapter))['adapt_screen'](parts['screen'])}
 if html.count(parts['screen'])!=1:raise ValueError('Component not unique')
 subprocess.run(['node','--check'],input=out['screen'],text=True,capture_output=True,check=True)
 entry=html.replace(parts['screen'],out['screen'],1)
 media=re.compile(r"""data:[^;,\s"']+;base64,[A-Za-z0-9+/=]+""")
 if len(media.findall(html))!=45 or media.findall(entry)!=media.findall(html):raise ValueError('Original media changed')
 if sha(entry)!=FINAL['entrySHA256'] or any(sha(v)!=FINAL[k+'SHA256'] for k,v in out.items()):raise ValueError('Unexpected water splash checkpoint')
 return entry,{**meta,**FINAL,'entryBytes':len(entry.encode('utf-8')),'nonlethalDirectWaterSplashAnchorOnly':True},out
