"""Stage9 readable controls and bounded label overlays on exact Stage8.
Presentation-only source. Original art/media, rule observers, host and native
remain identical; all independent edits must merge or use exact checked links."""
import argparse,hashlib,json,re,runpy,subprocess
from pathlib import Path
BASE={
  "screenSHA256": "cac63b638232446a222f5ea40df67808646115359d0267b98820f961fe5ff03b",
  "rulesSHA256": "8e91bde3ddbf76029493b14f2ae2b2e43501c01295b762400313e3a6fe25a941",
  "entrySHA256": "888ecc169f4caa4a406e2321e9e57fb0ddebd382870059af20c6b839eae4bf88",
  "hostSHA256": "4fce83a029913d0f824338d9fc5f769b606e49121b5670a50560d56d1aea41b2",
  "nativeSHA256": "ed54f25576af07ec35a46275db41c72c14101bba7efe4b987411aaa5c14e7fa9"
}
def digest(v):return hashlib.sha256(v if isinstance(v,bytes) else v.encode()).hexdigest()
def build_sources(root,checkout,stage,manifest=None,game=None,release=None,ground=None,causal=None):
    root,checkout,stage=map(lambda x:Path(x).resolve(),(root,checkout,stage))
    release=Path(release or checkout/'release').resolve()
    game=Path(game or checkout/'game').resolve()
    ground=Path(ground or checkout/'ground-effects').resolve()
    causal=Path(causal or checkout/'causal-vfx').resolve()
    prior=runpy.run_path(str(causal/'assemble-causal-vfx.py'))
    fixed=runpy.run_path(str(checkout/'combat/assemble-combat.py'))
    entry,meta,parts=prior['build_sources'](root,checkout,causal,game=game,release=release,ground=ground)
    if any(meta[k]!=v for k,v in BASE.items()) or set(parts)!={'screen','rules','native','host'}:
        raise ValueError('Not the exact fixed Stage8 product')
    if any(digest(parts[k])!=BASE[k+'SHA256'] for k in parts) or entry.count(parts['screen'])!=1:
        raise ValueError('Stage8 component mismatch')
    plan=json.loads((stage/'manifest.json').read_text()) if manifest is None else manifest
    if plan.get('schema')!=1 or plan.get('base')!=BASE:
        raise ValueError('Incorrect Stage9 manifest')
    old=parts['screen'];variants=[];prefixes=[];seen=set()
    for m in plan['modules']:
        name=m['name']
        if m.get('kind')!='screen' or name in seen:raise ValueError('Stage9 accepts distinct screen-only overlays')
        seen.add(name)
        srcpath,src=fixed['checked_path'](stage,m['source'],m['sourceSHA256'])
        adap,_=fixed['checked_path'](stage,m['adapter'],m['adapterSHA256'])
        fn=m['function']
        if not re.fullmatch(r'[A-Za-z_$][A-Za-z0-9_$]*',fn):raise ValueError('Bad adapter function')
        if adap.suffix=='.py':
            v=runpy.run_path(str(adap))[fn](old,src)
        elif adap.suffix=='.js':
            js="const fs=require('node:fs'); const f=require(process.argv[1])[process.argv[2]]; process.stdout.write(f(fs.readFileSync(0,'utf8'),fs.readFileSync(process.argv[3],'utf8')))"
            v=subprocess.run(['node','-e',js,str(adap),fn,str(srcpath)],input=old,text=True,capture_output=True,check=True).stdout
        else:raise ValueError('Unknown adapter language')
        mode=m.get('prefix','source');p=src+'\n'
        if mode=='source':
            if not v.startswith(p):raise ValueError('Missing independent source prefix: '+name)
            v=v[len(p):];prefixes.append(p)
        elif mode!='adapter':raise ValueError('Invalid prefix')
        if v==old:raise ValueError('Empty overlay: '+name)
        variants.append((name,v))
    screen=''.join(prefixes)+fixed['merge'](old,variants)
    for m in plan.get('links',[]):
        name=m['name']
        if name in seen or m.get('kind')!='screen' or digest(screen)!=m['baseSHA256']:
            raise ValueError('Bad exact integration link: '+name)
        seen.add(name)
        _,src=fixed['checked_path'](stage,m['source'],m['sourceSHA256'])
        adap,_=fixed['checked_path'](stage,m['adapter'],m['adapterSHA256'])
        fn=m['function']
        if adap.suffix!='.py' or not re.fullmatch(r'[A-Za-z_$][A-Za-z0-9_$]*',fn):raise ValueError('Bad integration adapter')
        f=runpy.run_path(str(adap))[fn];call=m.get('call','source-sha')
        if call=='source-sha':v=f(screen,src,m['baseSHA256'])
        elif call=='sha':v=f(screen,m['baseSHA256'])
        else:raise ValueError('Invalid link signature')
        mode=m.get('prefix','source')
        if v==screen or mode not in ('source','adapter') or mode=='source' and not v.startswith(src+'\n'):
            raise ValueError('Bad explicit link result')
        screen=v
    media=re.compile(r'data:[^;,\s]+;base64,[A-Za-z0-9+/=]+')
    if media.findall(screen)!=media.findall(old):raise ValueError('Screen media changed')
    subprocess.run(['node','--check'],input=screen,text=True,capture_output=True,check=True)
    result=entry.replace(old,screen,1)
    out={**parts,'screen':screen}
    return result,{**meta,'screenSHA256':digest(screen),'entrySHA256':digest(result),'entryBytes':len(result.encode()),
        'stage9Modules':[m['name'] for m in plan['modules']]+[m['name'] for m in plan.get('links',[])],
        'stage8Base':BASE,'savedMedia':False},out
def build(root,checkout,stage,manifest=None,game=None,release=None,ground=None,causal=None):
    h,m,_=build_sources(root,checkout,stage,manifest,game,release,ground,causal)
    return h,m
if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('--base',type=Path,required=True)
    p.add_argument('--checkout',type=Path,required=True)
    p.add_argument('--stage9',type=Path)
    p.add_argument('--game',type=Path)
    p.add_argument('--release',type=Path)
    p.add_argument('--ground',type=Path)
    p.add_argument('--causal',type=Path)
    a=p.parse_args()
    _,m=build(a.base,a.checkout,a.stage9 or a.checkout/'readability',game=a.game,release=a.release,ground=a.ground,causal=a.causal)
    print(json.dumps(m,indent=2))
