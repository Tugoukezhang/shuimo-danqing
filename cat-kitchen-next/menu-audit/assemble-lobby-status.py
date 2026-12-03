"""Compose optional first-entry lobby status grouping in memory."""
from pathlib import Path
import hashlib,re,runpy,subprocess
BASE={
 'rulesSHA256':'48c27f661f37c3eb3f772796b6021c55cf27917ca00e0ad2e8265cde96f724ae',
 'screenSHA256':'040a31be471072d01a1f9dcc219e417b03af4de0e0a606f996e8f5d2cde4834f',
 'entrySHA256':'e8b3863971510e76240fc4c8281fd68e364b17773140c3381200b3103186637a',
 'hostSHA256':'80659096dadfcbc0b545b4bb7267481e74ba34fbc2328007425b5bd050e9c4f6',
 'nativeSHA256':'bad4099f1378f4443d7e0a8e7c21e38209e701c66918b9467d2128b10705e041',
}
FINAL={**BASE,
 'screenSHA256':'05f17a818bc92123809320ea7d6a6d10a271c2f20977b9fab07d0aaafab3c9fc',
 'entrySHA256':'869371887e9ed12ec6d4f1875a54a23457c4fc3d3221b94f0a8935cd0855af36',
}
ADAPTER_SHA='cf74db5a8af847d35210fbf33e7293f183c6964e1abb8a3ecfad8f4063327365'
def sha(v):return hashlib.sha256(v if isinstance(v,bytes) else v.encode('utf-8')).hexdigest()
def build_sources(root,checkout,stage):
 root,checkout,stage=map(lambda p:Path(p).resolve(),(root,checkout,stage))
 html,meta,parts=runpy.run_path(str(checkout/'hud-audit/assemble-header-title.py'))['build_sources'](root,checkout,checkout/'hud-audit')
 if set(parts)!={'rules','screen','host','native'} or sha(html)!=BASE['entrySHA256'] or any(meta[k]!=v for k,v in BASE.items()) or any(sha(v)!=BASE[k+'SHA256'] for k,v in parts.items()):
  raise ValueError('Exact 11gdrpmfrwhet base required')
 adapter=(stage/'lobby-status-adapter.py').resolve()
 if stage not in adapter.parents or sha(adapter.read_bytes())!=ADAPTER_SHA:raise ValueError('Lobby adapter hash differs')
 out={**parts,'screen':runpy.run_path(str(adapter))['adapt_screen'](parts['screen'])}
 if html.count(parts['screen'])!=1:raise ValueError('Component not unique')
 subprocess.run(['node','--check'],input=out['screen'],text=True,capture_output=True,check=True)
 entry=html.replace(parts['screen'],out['screen'],1)
 media=re.compile(r"""data:[^;,\s"']+;base64,[A-Za-z0-9+/=]+""")
 if len(media.findall(html))!=45 or media.findall(entry)!=media.findall(html):raise ValueError('Original media changed')
 if sha(entry)!=FINAL['entrySHA256'] or any(sha(v)!=FINAL[k+'SHA256'] for k,v in out.items()):raise ValueError('Unexpected lobby checkpoint')
 return entry,{**meta,**FINAL,'entryBytes':len(entry.encode('utf-8')),'lobbyRoomStatusGroupingOnly':True},out
