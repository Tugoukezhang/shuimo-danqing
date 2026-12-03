"""In-memory 11gd + rank-ink candidate. Only enemy plaque interior paint."""
from pathlib import Path
import hashlib,re,runpy,subprocess
BASE={
 'rulesSHA256':'48c27f661f37c3eb3f772796b6021c55cf27917ca00e0ad2e8265cde96f724ae',
 'screenSHA256':'b775cc1ce576b3567c6bba7a2ecade2329ed928fd59eca3d28f5e82be0272035',
 'entrySHA256':'ca3776a61be5dace79548f27cc895b44a2e30d9edf018b37170eabe925a62835',
 'hostSHA256':'4fce83a029913d0f824338d9fc5f769b606e49121b5670a50560d56d1aea41b2',
 'nativeSHA256':'ed54f25576af07ec35a46275db41c72c14101bba7efe4b987411aaa5c14e7fa9',
}
FINAL={**BASE,
 'screenSHA256':'ed2023ca505374ddd2d9c393b0e7b97c557f9a5680538213c1c29f890b6855f5',
 'entrySHA256':'a4ab48887dab2065c46dea892e928a100f02fd0541248d954ca444dc949eacb5',
}
FILES={
 'rank-ink.js':'978641930f368a327621d0444a9425c5143e8a465ece870406f06eaf6a17fdbd',
 'rank-ink-adapter.py':'472b41b9ed147eeaacacd0e929812235a7baf78928514f29f6eb445179ae0578',
}
def sha(v):return hashlib.sha256(v if isinstance(v,bytes) else v.encode('utf-8')).hexdigest()
def build_sources(root,checkout,stage):
 root,checkout,stage=map(lambda p:Path(p).resolve(),(root,checkout,stage))
 prior=runpy.run_path(str(checkout/'dynamo-refund/assemble-dynamo.py'))
 html,meta,parts=prior['build_sources'](root,checkout,checkout/'dynamo-refund')
 if set(parts)!={'rules','screen','host','native'} or sha(html)!=BASE['entrySHA256'] or any(meta[k]!=v for k,v in BASE.items()) or any(sha(v)!=BASE[k+'SHA256'] for k,v in parts.items()):
  raise ValueError('Exact 11gd base required')
 text={}
 for name,h in FILES.items():
  p=(stage/name).resolve()
  if stage not in p.parents or not p.is_file():raise ValueError('Missing independent source: '+name)
  b=p.read_bytes()
  if sha(b)!=h:raise ValueError('Wrong independent source: '+name)
  text[name]=b.decode('utf-8')
 a=runpy.run_path(str(stage/'rank-ink-adapter.py'))
 out={**parts,'screen':a['adapt_screen'](parts['screen'],text['rank-ink.js'])}
 if html.count(parts['screen'])!=1:raise ValueError('Component not unique')
 subprocess.run(['node','--check'],input=out['screen'],text=True,capture_output=True,check=True)
 entry=html.replace(parts['screen'],out['screen'],1)
 media=re.compile(r"""data:[^;,\s"']+;base64,[A-Za-z0-9+/=]+""")
 if len(media.findall(html))!=45 or media.findall(entry)!=media.findall(html):raise ValueError('Original media changed')
 if sha(entry)!=FINAL['entrySHA256'] or any(sha(v)!=FINAL[k+'SHA256'] for k,v in out.items()):raise ValueError('Unexpected rank-ink checkpoint')
 return entry,{**meta,**FINAL,'entryBytes':len(entry.encode('utf-8')),'rankInkOnly':True},out
