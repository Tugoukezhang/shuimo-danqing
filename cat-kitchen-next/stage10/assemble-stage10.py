"""Exact Stage10 screen-only independent overlays on the fixed Stage9 source.
The prior source is loaded in memory; original media, host, rules and native remain
byte-identical. Every adapter has its own source hash and checked anchors."""
import argparse,hashlib,json,re,runpy,subprocess
from pathlib import Path
BASE={
  "screenSHA256": "3b47a2870a8de858092d2f02fe522ee06d57e7b4e13fa7f810c8d3b4024e22e0",
  "rulesSHA256": "8e91bde3ddbf76029493b14f2ae2b2e43501c01295b762400313e3a6fe25a941",
  "entrySHA256": "3e6bc7f5fd9e1d506bf01c52732f0ac252c4bc0f7fd995a2c71192458350770a",
  "hostSHA256": "4fce83a029913d0f824338d9fc5f769b606e49121b5670a50560d56d1aea41b2",
  "nativeSHA256": "ed54f25576af07ec35a46275db41c72c14101bba7efe4b987411aaa5c14e7fa9"
}
def digest(v):return hashlib.sha256(v if isinstance(v,bytes) else v.encode()).hexdigest()
def build_sources(root,checkout,stage,manifest=None,game=None,release=None,ground=None,causal=None,readability=None):
    root,checkout,stage=map(lambda x:Path(x).resolve(),(root,checkout,stage))
    game=Path(game or checkout/'game').resolve()
    release=Path(release or checkout/'release').resolve()
    ground=Path(ground or checkout/'ground-effects').resolve()
    causal=Path(causal or checkout/'causal-vfx').resolve()
    readability=Path(readability or checkout/'readability').resolve()
    prior=runpy.run_path(str(readability/'assemble-readability.py'))
    fixed=runpy.run_path(str(checkout/'combat/assemble-combat.py'))
    html,meta,parts=prior['build_sources'](root,checkout,readability,game=game,release=release,ground=ground,causal=causal)
    if any(meta[k]!=v for k,v in BASE.items()) or set(parts)!={'screen','rules','native','host'}:
        raise ValueError('Not the exact Stage9 product')
    if any(digest(parts[k])!=BASE[k+'SHA256'] for k in parts) or html.count(parts['screen'])!=1:
        raise ValueError('Stage9 component mismatch')
    plan=json.loads((stage/'manifest.json').read_text()) if manifest is None else manifest
    if plan.get('schema')!=1 or plan.get('base')!=BASE:raise ValueError('Wrong Stage10 manifest')
    old=parts['screen'];variants=[];prefixes=[];seen=set()
    for m in plan['modules']:
        name=m['name']
        if m.get('kind')!='screen' or name in seen:raise ValueError('Stage10 accepts distinct presentation overlays')
        seen.add(name)
        srcpath,src=fixed['checked_path'](stage,m['source'],m['sourceSHA256'])
        adap,_=fixed['checked_path'](stage,m['adapter'],m['adapterSHA256'])
        fn=m['function']
        if not re.fullmatch(r'[A-Za-z_$][A-Za-z0-9_$]*',fn):raise ValueError('Bad function')
        if adap.suffix=='.py':v=runpy.run_path(str(adap))[fn](old,src)
        elif adap.suffix=='.js':
            js="const f=require(process.argv[1])[process.argv[2]],fs=require('node:fs');process.stdout.write(f(fs.readFileSync(0,'utf8'),fs.readFileSync(process.argv[3],'utf8')))"
            v=subprocess.run(['node','-e',js,str(adap),fn,str(srcpath)],input=old,text=True,capture_output=True,check=True).stdout
        else:raise ValueError('Unknown adapter language')
        mode=m.get('prefix','source');p=src+'\n'
        if mode=='source':
            if not v.startswith(p):raise ValueError('Missing exact module prefix')
            v=v[len(p):];prefixes.append(p)
        elif mode!='adapter':raise ValueError('Invalid prefix')
        if v==old:raise ValueError('Empty overlay '+name)
        variants.append((name,v))
    screen=''.join(prefixes)+fixed['merge'](old,variants)
    for m in plan.get('links',[]):
        name=m['name']
        if name in seen or m.get('kind')!='screen' or digest(screen)!=m['baseSHA256']:raise ValueError('Unexpected exact link base '+name)
        seen.add(name)
        _,src=fixed['checked_path'](stage,m['source'],m['sourceSHA256'])
        adap,_=fixed['checked_path'](stage,m['adapter'],m['adapterSHA256'])
        fn=m['function']
        if adap.suffix!='.py' or not re.fullmatch(r'[A-Za-z_$][A-Za-z0-9_$]*',fn):raise ValueError('Bad linked adapter')
        f=runpy.run_path(str(adap))[fn];call=m.get('call','source-sha')
        if call=='source-sha':v=f(screen,src,m['baseSHA256'])
        elif call=='sha':v=f(screen,m['baseSHA256'])
        else:raise ValueError('Bad link signature')
        mode=m.get('prefix','source')
        if v==screen or mode not in ('source','adapter') or mode=='source' and not v.startswith(src+'\n'):raise ValueError('Invalid link output')
        screen=v
    media=re.compile(r'data:[^;,\s]+;base64,[A-Za-z0-9+/=]+')
    if media.findall(screen)!=media.findall(old):raise ValueError('Changed media')
    subprocess.run(['node','--check'],input=screen,text=True,capture_output=True,check=True)
    entry=html.replace(old,screen,1);out={**parts,'screen':screen}
    return entry,{**meta,'screenSHA256':digest(screen),'entrySHA256':digest(entry),'entryBytes':len(entry.encode()),
        'stage10Modules':[m['name'] for m in plan['modules']]+[m['name'] for m in plan.get('links',[])],
        'stage9Base':BASE,'savedMedia':False},out
def build(root,checkout,stage,manifest=None,game=None,release=None,ground=None,causal=None,readability=None):
    h,m,_=build_sources(root,checkout,stage,manifest,game,release,ground,causal,readability);return h,m
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--base',type=Path,required=True);p.add_argument('--checkout',type=Path,required=True)
    for k in ('stage10','game','release','ground','causal','readability'):p.add_argument('--'+k,type=Path)
    a=p.parse_args();_,m=build(a.base,a.checkout,a.stage10 or a.checkout/'stage10',game=a.game,release=a.release,ground=a.ground,causal=a.causal,readability=a.readability)
    print(json.dumps(m,indent=2))
