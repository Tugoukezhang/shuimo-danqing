"""In-memory 11g + dynamo candidate. One observation-only resource cue."""
from pathlib import Path
import hashlib,re,runpy,subprocess
BASE={
 'rulesSHA256':'d7f890ec54368b5842496e54df6995101983599eb7b604c6edfd53269b076e6e',
 'screenSHA256':'684b3c0b84c198b360b16cb6572f65ed9cca680894e990b5705e0e633caad124',
 'entrySHA256':'7f5eb5c3b8b921211f3514a3816ec7d46c2462cac2897c5fdca68d7a70361ebf',
 'hostSHA256':'4fce83a029913d0f824338d9fc5f769b606e49121b5670a50560d56d1aea41b2',
 'nativeSHA256':'ed54f25576af07ec35a46275db41c72c14101bba7efe4b987411aaa5c14e7fa9',
}
FINAL={**BASE,
 'rulesSHA256':'48c27f661f37c3eb3f772796b6021c55cf27917ca00e0ad2e8265cde96f724ae',
 'screenSHA256':'b775cc1ce576b3567c6bba7a2ecade2329ed928fd59eca3d28f5e82be0272035',
 'entrySHA256':'ca3776a61be5dace79548f27cc895b44a2e30d9edf018b37170eabe925a62835',
}
FILES={
 'dynamo-receipt.js':'6fb4cc750273782563d56c1a112fcca876558e87f1513a02df5a1f69f0e66cb2',
 'dynamo-view.js':'613159ca83c62ee482f7b61312a4a68350f456adc4fbd41fad85f2fb7f5446de',
 'dynamo-adapter.py':'518688061f0b54b8cefd5adbbba3ca04c89fb5b9e9889b10d314e0b245194ed0',
}
def sha(v):return hashlib.sha256(v if isinstance(v,bytes) else v.encode('utf-8')).hexdigest()
def build_sources(root,checkout,stage):
 root,checkout,stage=map(lambda p:Path(p).resolve(),(root,checkout,stage))
 prior=runpy.run_path(str(checkout/'gutter-refund/assemble-gutter.py'))
 html,meta,parts=prior['build_sources'](root,checkout,checkout/'gutter-refund')
 if set(parts)!={'rules','screen','host','native'} or sha(html)!=BASE['entrySHA256'] or any(meta[k]!=v for k,v in BASE.items()) or any(sha(v)!=BASE[k+'SHA256'] for k,v in parts.items()):
  raise ValueError('Exact 11g base required')
 text={}
 for name,h in FILES.items():
  p=(stage/name).resolve()
  if stage not in p.parents or not p.is_file():raise ValueError('Missing independent source: '+name)
  b=p.read_bytes()
  if sha(b)!=h:raise ValueError('Wrong independent source: '+name)
  text[name]=b.decode('utf-8')
 a=runpy.run_path(str(stage/'dynamo-adapter.py'))
 out={**parts,'rules':a['adapt_rules'](parts['rules'],text['dynamo-receipt.js']),
      'screen':a['adapt_screen'](parts['screen'],text['dynamo-view.js'])}
 for k in ('rules','screen'):
  if html.count(parts[k])!=1:raise ValueError('Component not unique')
  subprocess.run(['node','--check'],input=out[k],text=True,capture_output=True,check=True)
 entry=html.replace(parts['rules'],out['rules'],1).replace(parts['screen'],out['screen'],1)
 media=re.compile(r"""data:[^;,\s"']+;base64,[A-Za-z0-9+/=]+""")
 if len(media.findall(html))!=45 or media.findall(entry)!=media.findall(html):raise ValueError('Original media changed')
 if sha(entry)!=FINAL['entrySHA256'] or any(sha(v)!=FINAL[k+'SHA256'] for k,v in out.items()):raise ValueError('Unexpected dynamo checkpoint')
 return entry,{**meta,**FINAL,'entryBytes':len(entry.encode('utf-8')),'dynamoRefundOnly':True},out
