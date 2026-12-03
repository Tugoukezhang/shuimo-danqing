"""Stage11 causal presentation and optional read-only rule observers.
Only exact Stage10 sources are accepted. No host, native, original art or
media is written. Rule equality is a behavioral regression gate: the only
allowed rule overlays are independently reviewed observation bridges."""
import argparse,hashlib,json,re,runpy,subprocess
from pathlib import Path
BASE={
  "screenSHA256": "75e192607a29e953570ecad333a9190b51198891e5beb634abe1eada147fc897",
  "rulesSHA256": "8e91bde3ddbf76029493b14f2ae2b2e43501c01295b762400313e3a6fe25a941",
  "entrySHA256": "f45888803818722096dc8c1c2448a355921f687db8c328ce05803ea94dc62981",
  "hostSHA256": "4fce83a029913d0f824338d9fc5f769b606e49121b5670a50560d56d1aea41b2",
  "nativeSHA256": "ed54f25576af07ec35a46275db41c72c14101bba7efe4b987411aaa5c14e7fa9"
}
def digest(v):return hashlib.sha256(v if isinstance(v,bytes) else v.encode()).hexdigest()
def build_sources(root,checkout,stage,manifest=None,game=None,release=None,ground=None,causal=None,readability=None,stage10=None):
    root,checkout,stage=map(lambda x:Path(x).resolve(),(root,checkout,stage))
    release=Path(release or checkout/'release').resolve()
    game=Path(game or checkout/'game').resolve()
    ground=Path(ground or checkout/'ground-effects').resolve()
    causal=Path(causal or checkout/'causal-vfx').resolve()
    readability=Path(readability or checkout/'readability').resolve()
    stage10=Path(stage10 or checkout/'stage10').resolve()
    prior=runpy.run_path(str(stage10/'assemble-stage10.py'))
    fixed=runpy.run_path(str(checkout/'combat/assemble-combat.py'))
    entry,meta,parts=prior['build_sources'](root,checkout,stage10,game=game,release=release,ground=ground,causal=causal,readability=readability)
    if any(meta[k]!=v for k,v in BASE.items()) or set(parts)!={'screen','rules','native','host'}:
        raise ValueError('Not the exact fixed Stage10 product')
    if any(digest(parts[k])!=BASE[k+'SHA256'] for k in parts) or any(entry.count(parts[k])!=1 for k in ('screen','rules')):
        raise ValueError('Stage10 component mismatch')
    plan=json.loads((stage/'manifest.json').read_text()) if manifest is None else manifest
    if plan.get('schema')!=1 or plan.get('base')!=BASE:
        raise ValueError('Incorrect Stage11 manifest')
    allowed={'screen','rules'};seen=set()
    variants={k:[] for k in allowed};prefixes={k:[] for k in allowed}
    for m in plan['modules']:
        name,kind=m['name'],m['kind']
        if kind not in allowed or name in seen:raise ValueError('Invalid/duplicate overlay')
        if kind=='rules' and m.get('observationOnly') is not True:raise ValueError('Only explicitly reviewed observer rule overlays')
        seen.add(name)
        srcpath,src=fixed['checked_path'](stage,m['source'],m['sourceSHA256'])
        adap,_=fixed['checked_path'](stage,m['adapter'],m['adapterSHA256'])
        fn=m['function']
        if not re.fullmatch(r'[A-Za-z_$][A-Za-z0-9_$]*',fn):raise ValueError('Bad adapter function')
        old=parts[kind]
        if adap.suffix=='.py':
            v=runpy.run_path(str(adap))[fn](old,src)
        elif adap.suffix=='.js':
            js="const fs=require('node:fs'); const f=require(process.argv[1])[process.argv[2]]; process.stdout.write(f(fs.readFileSync(0,'utf8'),fs.readFileSync(process.argv[3],'utf8')))"
            v=subprocess.run(['node','-e',js,str(adap),fn,str(srcpath)],input=old,text=True,capture_output=True,check=True).stdout
        else:raise ValueError('Unknown adapter language')
        mode=m.get('prefix','source');p=src+'\n'
        if mode=='source':
            if not v.startswith(p):raise ValueError('Missing independent source prefix: '+name)
            v=v[len(p):];prefixes[kind].append(p)
        elif mode!='adapter':raise ValueError('Invalid prefix mode')
        if v==old:raise ValueError('Empty overlay: '+name)
        variants[kind].append((name,v))
    out={**parts}
    for kind in allowed:
        out[kind]=''.join(prefixes[kind])+fixed['merge'](parts[kind],variants[kind])
    for m in plan.get('links',[]):
        name,kind=m['name'],m['kind']
        if name in seen or kind not in allowed or digest(out[kind])!=m['baseSHA256']:
            raise ValueError('Bad exact integration link: '+name)
        if kind=='rules' and m.get('observationOnly') is not True:raise ValueError('Rule link must be observation-only')
        seen.add(name)
        _,src=fixed['checked_path'](stage,m['source'],m['sourceSHA256'])
        adap,_=fixed['checked_path'](stage,m['adapter'],m['adapterSHA256'])
        fn=m['function']
        if adap.suffix!='.py' or not re.fullmatch(r'[A-Za-z_$][A-Za-z0-9_$]*',fn):raise ValueError('Bad integration adapter')
        f=runpy.run_path(str(adap))[fn];call=m.get('call','source-sha')
        mode=m.get('prefix','source')
        if call=='source-sha':v=f(out[kind],src,m['baseSHA256'])
        elif call=='sha':v=f(out[kind],m['baseSHA256'])
        else:raise ValueError('Invalid link signature')
        if v==out[kind] or mode not in ('source','adapter') or mode=='source' and not v.startswith(src+'\n'):
            raise ValueError('Bad explicit link result')
        out[kind]=v
    media=re.compile(r'data:[^;,\s]+;base64,[A-Za-z0-9+/=]+')
    for kind in allowed:
        if media.findall(out[kind])!=media.findall(parts[kind]):raise ValueError('Media changed')
        subprocess.run(['node','--check'],input=out[kind],text=True,capture_output=True,check=True)
    result=entry.replace(parts['screen'],out['screen'],1).replace(parts['rules'],out['rules'],1)
    return result,{**meta,'screenSHA256':digest(out['screen']),'rulesSHA256':digest(out['rules']),'entrySHA256':digest(result),'entryBytes':len(result.encode()),
        'stage11Modules':[m['name'] for m in plan['modules']]+[m['name'] for m in plan.get('links',[])],
        'stage10Base':BASE,'savedMedia':False},out
def build(root,checkout,stage,manifest=None,game=None,release=None,ground=None,causal=None,readability=None,stage10=None):
    h,m,_=build_sources(root,checkout,stage,manifest,game,release,ground,causal,readability,stage10)
    return h,m
if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('--base',type=Path,required=True)
    p.add_argument('--checkout',type=Path,required=True)
    p.add_argument('--stage11',type=Path)
    p.add_argument('--game',type=Path)
    p.add_argument('--release',type=Path)
    p.add_argument('--ground',type=Path)
    for k in ('causal','readability','stage10'):p.add_argument('--'+k,type=Path)
    a=p.parse_args()
    _,m=build(a.base,a.checkout,a.stage11 or a.checkout/'stage11',game=a.game,release=a.release,ground=a.ground,causal=a.causal,readability=a.readability,stage10=a.stage10)
    print(json.dumps(m,indent=2))
