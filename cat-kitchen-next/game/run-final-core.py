"""Run the owner's existing core tests against the exact recovered Stage4
rules in memory. Does not write rules, game entry, media or any actual save."""
import argparse,json,runpy,subprocess
from pathlib import Path
p=argparse.ArgumentParser()
p.add_argument('--base',required=True,type=Path)
p.add_argument('--checkout',required=True,type=Path)
p.add_argument('--stage4',type=Path)
a=p.parse_args()
base,checkout=a.base.resolve(),a.checkout.resolve()
stage=(a.stage4 or checkout/'game').resolve()
_,meta,parts=runpy.run_path(str(stage/'assemble-game.py'))['build_sources'](base,checkout,stage)
if meta['rulesSHA256']!='7537a8f6e987cffa7710d91b419e00c2a67ee67d83ffef019a06b5672eff7de9' or meta['entrySHA256']!='8b90c281626eb13c356b8fe900c8aec272e1e6a45588e47420518321fcd1f639':
    raise ValueError('Not the fixed Stage4 product checkpoint')
node="""const fs=require('node:fs'),path=require('node:path'),M=require('node:module');
const root=path.resolve(process.argv[1]),rp=path.join(root,'wechat/rules.js'),old=M._extensions['.js'],code=fs.readFileSync(0,'utf8');
M._extensions['.js']=(m,f)=>f===rp?m._compile(code,f):old(m,f);
try{require(path.join(root,'test.js'))}finally{M._extensions['.js']=old}"""
print(json.dumps(meta),flush=True)
subprocess.run(['node','-e',node,str(base)],input=parts['rules'],text=True,check=True)
