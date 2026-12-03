"""In-memory 11gdr + purchase-confirm ink, only existing build CTA paint."""
from pathlib import Path
import hashlib,re,runpy,subprocess
BASE={
 'rulesSHA256':'48c27f661f37c3eb3f772796b6021c55cf27917ca00e0ad2e8265cde96f724ae',
 'screenSHA256':'ed2023ca505374ddd2d9c393b0e7b97c557f9a5680538213c1c29f890b6855f5',
 'entrySHA256':'a4ab48887dab2065c46dea892e928a100f02fd0541248d954ca444dc949eacb5',
 'hostSHA256':'4fce83a029913d0f824338d9fc5f769b606e49121b5670a50560d56d1aea41b2',
 'nativeSHA256':'ed54f25576af07ec35a46275db41c72c14101bba7efe4b987411aaa5c14e7fa9',
}
FINAL={**BASE,
 'screenSHA256':'07a6297da748ba5f3562d8a92b9f8c33879ba42d2ba1d733984e0ac2d8d4e29a',
 'entrySHA256':'474301130722c1e1172320007babbde0d390e754b82dac30189d03394c8c985e',
}
FILES={
 'purchase-confirm-ink.js':'8bd10457fc11d837312a731f82247c470bb3d5a697d0905fd00e1b36c4980190',
 'purchase-confirm-ink-adapter.py':'570409ad69e6989306a7466f1f585c5e6a3d3a207a3ea3c8f220cf4bfd175345',
}
def sha(v):return hashlib.sha256(v if isinstance(v,bytes) else v.encode('utf-8')).hexdigest()
def build_sources(root,checkout,stage):
 root,checkout,stage=map(lambda p:Path(p).resolve(),(root,checkout,stage))
 prior=runpy.run_path(str(checkout/'rank-ink/assemble-rank-ink.py'))
 html,meta,parts=prior['build_sources'](root,checkout,checkout/'rank-ink')
 if set(parts)!={'rules','screen','host','native'} or sha(html)!=BASE['entrySHA256'] or any(meta[k]!=v for k,v in BASE.items()) or any(sha(v)!=BASE[k+'SHA256'] for k,v in parts.items()):
  raise ValueError('Exact 11gdr base required')
 text={}
 for name,h in FILES.items():
  p=(stage/name).resolve()
  if stage not in p.parents or not p.is_file():raise ValueError('Missing independent source: '+name)
  b=p.read_bytes()
  if sha(b)!=h:raise ValueError('Wrong independent source: '+name)
  text[name]=b.decode('utf-8')
 a=runpy.run_path(str(stage/'purchase-confirm-ink-adapter.py'))
 out={**parts,'screen':a['adapt_screen'](parts['screen'],text['purchase-confirm-ink.js'])}
 if html.count(parts['screen'])!=1:raise ValueError('Component not unique')
 subprocess.run(['node','--check'],input=out['screen'],text=True,capture_output=True,check=True)
 entry=html.replace(parts['screen'],out['screen'],1)
 media=re.compile(r"""data:[^;,\s"']+;base64,[A-Za-z0-9+/=]+""")
 if len(media.findall(html))!=45 or media.findall(entry)!=media.findall(html):raise ValueError('Original media changed')
 if sha(entry)!=FINAL['entrySHA256'] or any(sha(v)!=FINAL[k+'SHA256'] for k,v in out.items()):raise ValueError('Unexpected purchase-ink checkpoint')
 return entry,{**meta,**FINAL,'entryBytes':len(entry.encode('utf-8')),'purchaseConfirmInkOnly':True},out
