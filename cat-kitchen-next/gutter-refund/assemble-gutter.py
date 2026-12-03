"""In-memory Stage11+gutter candidate: one observation-only feature.
No original game, media or artifact serialization.
"""
from pathlib import Path
import hashlib,re,runpy,subprocess
BASE={
 'rulesSHA256':'a80d659fcb334201634d6e3d0002ce22520469ca1ee176c0efdb56320209dea4',
 'screenSHA256':'c56e68fbf4edc4afbd7aa18d6272116426d7aa68fdfe4fa8ba10b41759e4e205',
 'entrySHA256':'c1a15e78fb9e081478c8b34f79f60a550dc1bfc78d5302aef8165d0c3a988d76',
 'hostSHA256':'4fce83a029913d0f824338d9fc5f769b606e49121b5670a50560d56d1aea41b2',
 'nativeSHA256':'ed54f25576af07ec35a46275db41c72c14101bba7efe4b987411aaa5c14e7fa9',
}
FINAL={**BASE,
 'rulesSHA256':'d7f890ec54368b5842496e54df6995101983599eb7b604c6edfd53269b076e6e',
 'screenSHA256':'684b3c0b84c198b360b16cb6572f65ed9cca680894e990b5705e0e633caad124',
 'entrySHA256':'7f5eb5c3b8b921211f3514a3816ec7d46c2462cac2897c5fdca68d7a70361ebf',
}
FILES={
 'gutter-receipt.js':'ea8a6511347e7e9513bb96095b886ba43578a68ae775286e06c9dc034568d01c',
 'gutter-view-v2.js':'8d763d51f73a5a5d8e47312f616a01946135c6a148d2c8a677d5a17ada7a75a1',
 'gutter-adapter-v2.py':'3577032dcbcee0cb6804a459e7fa4d8c9a56534aa52184ff5dea1b88c59e384b',
}
def sha(v):return hashlib.sha256(v if isinstance(v,bytes) else v.encode('utf-8')).hexdigest()
def build_sources(root,checkout,stage):
 root,checkout,stage=map(lambda p:Path(p).resolve(),(root,checkout,stage))
 prior=runpy.run_path(str(checkout/'stage11/assemble-stage11.py'))
 html,meta,parts=prior['build_sources'](root,checkout,checkout/'stage11')
 if set(parts)!={'rules','screen','host','native'} or sha(html)!=BASE['entrySHA256'] or any(meta[k]!=v for k,v in BASE.items()) or any(sha(v)!=BASE[k+'SHA256'] for k,v in parts.items()):
  raise ValueError('Exact Stage11 base required')
 text={}
 for name,h in FILES.items():
  p=(stage/name).resolve()
  if stage not in p.parents or not p.is_file():raise ValueError('Missing independent source: '+name)
  b=p.read_bytes()
  if sha(b)!=h:raise ValueError('Wrong independent source: '+name)
  text[name]=b.decode('utf-8')
 a=runpy.run_path(str(stage/'gutter-adapter-v2.py'))
 out={**parts,'rules':a['adapt_rules'](parts['rules'],text['gutter-receipt.js']),
      'screen':a['adapt_screen'](parts['screen'],text['gutter-view-v2.js'])}
 for k in ('rules','screen'):
  if html.count(parts[k])!=1:raise ValueError('Component not unique')
  subprocess.run(['node','--check'],input=out[k],text=True,capture_output=True,check=True)
 entry=html.replace(parts['rules'],out['rules'],1).replace(parts['screen'],out['screen'],1)
 media=re.compile(r"""data:[^;,\s"']+;base64,[A-Za-z0-9+/=]+""")
 if len(media.findall(html))!=45 or media.findall(entry)!=media.findall(html):raise ValueError('Original media changed')
 if sha(entry)!=FINAL['entrySHA256'] or any(sha(v)!=FINAL[k+'SHA256'] for k,v in out.items()):raise ValueError('Unexpected gutter checkpoint')
 return entry,{**meta,**FINAL,'entryBytes':len(entry.encode('utf-8')),'gutterRefundOnly':True},out
