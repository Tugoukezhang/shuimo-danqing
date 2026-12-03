"""Read-only R50 native packaging inventory, exact Stage4 source projection,
and verification of two separate asset-only subpackage entry additions.
Only textual metadata is emitted. No asset decoding (headers only), compilation,
archive generation, installation, external access, credentials or source edits.
"""
from pathlib import Path
import argparse,ast,hashlib,json,re,runpy,shutil,subprocess,wave
from PIL import Image

OWN=Path(__file__).resolve().parent
ROOT=OWN.parents[2]
BASE=ROOT/'R50-restored-clean'
WX=BASE/'wechat'
CHECKOUT=OWN.parents[1]/'restore-git-ui-8f2ad82'
GAME=OWN.parents[1]/'restore-git-game-22c99c9'
EXPECTED={
 'screenSHA256':'7cee8b97974abf0dd0cbe8860ad717c090483c688ba29a4fd380e1e0feacd3bd',
 'rulesSHA256':'7537a8f6e987cffa7710d91b419e00c2a67ee67d83ffef019a06b5672eff7de9',
 'entrySHA256':'8b90c281626eb13c356b8fe900c8aec272e1e6a45588e47420518321fcd1f639',
 'hostSHA256':'70d902fdb745b0a5f9c6cdb092fca52fe9e0f4ef49479030eb92c3bcef203fe8',
 'nativeSHA256':'85e25247a37aec1f8192cada95454fbfa60b1cf58ac8bcedd0dd4c235812e881'
}
sha=lambda b:hashlib.sha256(b if isinstance(b,bytes) else b.encode()).hexdigest()
def file_sha(p):
 h=hashlib.sha256()
 with p.open('rb')as f:
  for data in iter(lambda:f.read(65536),b''):h.update(data)
 return h.hexdigest()

def group_declarations(src):
 matches=re.findall(r'const groups=(\[\s*\n.*?\n\]);',src,re.S)
 assert len(matches)==1,'Unexpected native load group declaration'
 return ast.literal_eval(matches[0])
def exact_path(root,rel):
 # Path.exists on case-insensitive hosts would not catch a case mismatch.
 p=root
 for part in Path(rel).parts:
  assert part not in ('','..','.')
  assert p.is_dir() and part in {x.name for x in p.iterdir()},('missing exact-case path',rel,part)
  p=p/part
 return p

def image_key(name):
 return re.sub(r'-([a-z])',lambda m:m.group(1).upper(),name.split('.')[0])
def inventory():
 cfg=json.loads((WX/'game.json').read_text())
 assert set(cfg)=={'deviceOrientation','subpackages'}
 declarations=cfg['subpackages'];assert len(declarations)==8
 named={q['name']:q['root']for q in declarations};assert len(named)==8
 roots={d['root'].rstrip('/'):d['name']for d in declarations};assert len(roots)==8
 assert all(not d.get('independent')for d in declarations)
 assert all('/' not in k and exact_path(WX,k).is_dir()for k in roots)
 # Only one native game root. No project or credentials are printed.
 project=json.loads((WX/'project.config.json').read_text())
 aid=project.get('appid')
 project_summary={
  'compileType':project.get('compileType'),
  'appidPresent':bool(aid),
  'appidIsPlaceholder':aid in ('touristappid','wxsomeappid','testappid','wx0000000000000000',''),
  'appidLooksLikeRealFormat':bool(isinstance(aid,str)and re.fullmatch(r'wx[0-9a-fA-F]{16}',aid)),
  'projectPrivateConfigPresent':(WX/'project.private.config.json').is_file(),
  'libVersionConfigured':'libVersion'in project,
  'packOptionsConfigured':'packOptions'in project,
  'nativeRootOverrideConfigured':bool(project.get('miniprogramRoot'))
 }
 assert project_summary['compileType']=='game'
 # The package inventory includes config size/hash only without revealing values.
 original=(WX/'game.js').read_text()
 groups=group_declarations(original)
 assert {a:b for a,b,_ in groups if b}==named
 assert sum(n=='core'and not d for n,d,_ in groups)==1
 expected={}
 for name,dir,files in groups:
  for f in files:
   k=image_key(f);rel=dir+f+('.png'if dir and '.'not in f else '')
   assert k not in expected
   assert exact_path(WX,rel).is_file()
   expected[k]={'path':rel,'group':name,'packet':name if dir else 'main','when':'startup'if name in ('core','kitchenSkin')else 'first-touch'}
 assert len(expected)==36 and len({v['path']for v in expected.values()})==36
 packets={'main':{'root':'','files':[]}}|{d['name']:{'root':d['root'],'files':[]}for d in declarations}
 for p in sorted(WX.rglob('*'),key=lambda p:p.relative_to(WX).as_posix()):
  assert not p.is_symlink(),('symlink not allowed in package audit',p.relative_to(WX).as_posix())
  if not p.is_file():continue
  rel=p.relative_to(WX).as_posix()
  pack=roots.get(p.relative_to(WX).parts[0],'main')
  row={'path':rel,'bytes':p.stat().st_size,'sha256':file_sha(p)}
  if p.suffix.lower() in ('.jpg','.jpeg','.png'):
   with Image.open(p)as im:
    row.update(kind='image',format=im.format,size=list(im.size),decodedRGBAUpperBound=im.size[0]*im.size[1]*4)
   hit=[(k,v)for k,v in expected.items()if v['path']==rel]
   assert len(hit)==1,('unlisted/duplicated image',rel)
   row.update(runtimeKey=hit[0][0],load=hit[0][1]['when'])
  elif p.suffix.lower()=='.wav':
   with wave.open(str(p),'rb')as w:
    row.update(kind='sound',channels=w.getnchannels(),bits=w.getsampwidth()*8,rate=w.getframerate(),frames=w.getnframes(),durationSeconds=w.getnframes()/w.getframerate())
   row.update(runtimeKey=p.stem,load='on first cue')
  elif p.suffix=='.js':row['kind']='script'
  else:row['kind']='config'
  packets[pack]['files'].append(row)
 all_rows=[row for v in packets.values()for row in v['files']]
 images=[row for row in all_rows if row['kind']=='image'];sounds=[row for row in all_rows if row['kind']=='sound']
 assert len(images)==36 and len(sounds)==9 and len(all_rows)==57
 assert len({row['path'].casefold()for row in all_rows})==len(all_rows),'Casefold-collision in source files'
 image_rows={v['runtimeKey']:v for v in images}
 assert len(image_rows)==len(images)
 # R50 core sound cue paths in H5 are explicit; native constructs same paths.
 assert {v['runtimeKey']for v in sounds}=={'seat','buy','hit','alarm','freeze','break','reward','shield','net'}
 for k,v in packets.items():
  v['rawSourceBytes']=sum(row['bytes']for row in v['files'])
  v['imageCount']=sum(row.get('kind')=='image'for row in v['files'])
  v['imageDecodedRGBAUpperBound']=sum(row.get('decodedRGBAUpperBound',0)for row in v['files'])
  v['fileCount']=len(v['files'])
  v['directoryGameJsPresent']=exact_path(WX,v['root']).is_dir()and (WX/v['root']/'game.js').is_file() if v['root'] else (WX/'game.js').is_file()
 tree=sorted((row['path'],row['bytes'],row['sha256'])for row in all_rows)
 tree_sha=sha(json.dumps(tree,separators=(',',':'),ensure_ascii=False))
 return cfg,project_summary,groups,named,expected,packets,all_rows,image_rows,sounds,tree_sha

def read_sdk_presence():
 # No module execution, scans of secret/key paths, or installs. Only command
 # availability and Node's resolver in project/workspace search locations.
 tools={n:bool(shutil.which(n))for n in ['wechat-devtools','wechatwebdevtools','miniprogram-ci','cli']}
 node_code="""const p=process.argv[1];for(const k of ['miniprogram-ci','@wechat-miniprogram/minigame-api-typings','minigame-api-typings']){let ok=false;try{require.resolve(k,{paths:[p,process.cwd()]});ok=true}catch{};console.log(k+':'+ok)}"""
 sub=subprocess.check_output(['node','-e',node_code,str(WX)],text=True)
 return {'commandsAvailable':tools,'nodeResolution':dict((k,v=='true')for k,v in (line.rsplit(':',1)for line in sub.splitlines())),
         'scope':'PATH and project/workspace Node resolution only; no credential access',
         'formalCompilePerformed':False,'uploadPerformed':False,'installationPerformed':False}

def main():
 p=argparse.ArgumentParser();p.add_argument('--inventory',type=Path);p.add_argument('--additions',type=Path)
 p.add_argument('--verify-additions',type=Path)
 p.add_argument('--checkout',type=Path,default=CHECKOUT)
 p.add_argument('--game',type=Path,default=GAME)
 p.add_argument('--release',type=Path)
 for field in ('screen','rules','entry','host','native'):p.add_argument('--'+field+'-sha')
 a=p.parse_args()
 cfg,project,groups,named,expected,packets,all_rows,ims,sounds,tree_sha=inventory()
 initial=[name for name,_,_ in groups if name in ('core','kitchenSkin')]
 missing=[v['root']+'game.js'for k,v in packets.items()if k!='main'and not v['directoryGameJsPresent']]
 assert set(missing)=={'map-art/game.js','motion-art/game.js'}
 # Verify exact combined bytes in memory. Release mode loads the final
 # assembler only after all five independent expected SHA values are supplied.
 if a.release:
  expected_hash={field+'SHA256':getattr(a,field+'_sha')for field in ('screen','rules','entry','host','native')}
  assert all(isinstance(v,str)and re.fullmatch(r'[0-9a-f]{64}',v)for v in expected_hash.values())
  entry,meta,src=runpy.run_path(str(a.release/'assemble-release.py'))['build_sources'](BASE,a.checkout,a.release,game=a.game)
 else:
  expected_hash=EXPECTED
  assert all(getattr(a,field+'_sha')is None for field in ('screen','rules','entry','host','native'))
  entry,meta,src=runpy.run_path(str(a.game/'assemble-game.py'))['build_sources'](BASE,a.checkout,a.game)
 assert all(meta.get(k)==v for k,v in expected_hash.items())and meta['embeddedMediaChecked']==45 and meta['savedMedia']is False
 assert sha(entry)==expected_hash['entrySHA256']
 assert all(sha(src[field])==expected_hash[field+'SHA256']for field in ('screen','rules','host','native'))
 assert group_declarations(src['native'])==groups
 # All CommonJS dependencies are main-package JS; no undeclared case changes.
 deps=sorted(set(re.findall(r"\brequire\(\s*['\"](\./[A-Za-z0-9_-]+)['\"]\s*\)",src['native']+'\n'+src['rules']+'\n'+src['screen'])))
 assert set(deps)=={'./rules','./screen','./trail'},deps
 assert all(exact_path(WX,d[2:]+'.js').is_file()for d in deps)
 # Screen direct/dynamic keys and real existing atlas dimensions.
 screen=src['screen']
 direct_cues=sorted(set(re.findall(r"\bsound\(\s*['\"]([A-Za-z0-9_-]+)['\"]\s*\)",screen)))
 assert set(direct_cues)<={v['runtimeKey']for v in sounds}
 direct=sorted(set(re.findall(r'\bimages\.([A-Za-z][A-Za-z0-9]*)',screen)))
 assert set(direct)<=set(ims),('screen has unknown image key',set(direct)-set(ims))
 # Dynamic lookup keys from atlasFor, skin, fixtureGround.
 grid={
  'scenes':(2,2),'rooms29':(2,2),'clocktower':(2,2),'greenhouse':(2,2),'r43Rooms':(2,2),'r43Environment':(2,2),'endings':(2,2),
  'cats':(4,4),'icons':(4,4),'actors':(4,4),'guardian':(2,2),
  'catMotion41':(4,2),'chefMotion41':(4,2),'gateArt':(2,2),'hudIcons':(4,3),'vfx34':(3,3),
  'garments':(4,8),'finalGarments':(4,4),'founders':(4,3),'flight':(4,3),'pantry':(4,4),'visitors':(4,3),'kitchenVisitors':(4,3),'stoveVisitors':(4,3),
  'devices25':(3,4),'devices23':(3,3),'finalMachines':(3,4),'machines':(3,10),'facilityArt':(3,2)
 }
 for k,(cols,rows)in grid.items():
  w,h=ims[k]['size'];assert w%cols==0 and h%rows==0
  ims[k].update(atlasGrid=[cols,rows],cellPixels=[w//cols,h//rows])
 for k in ('greenTab','creamTab','hudStrip','paperPanel','redBadge','disabledTab'):ims[k]['atlasUse']='nine-slice source (variable edges)'
 ims['skin']['atlasUse']='legacy loaded image, no identified direct draw in locked screen'
 a0=screen.index('function deviceArt(');a1=screen.index('const idx=types.indexOf(type);',a0)
 facility=screen[a0:a1]
 maps=[]
 for names,key in re.findall(r'const\s+\w+=(\[[^\n]+?\])\.indexOf\(type\);\s*if\([^\n]+?images\.(\w+)\?\.width\)',facility):
  ids=ast.literal_eval(names);assert len(ids)==len(set(ids))
  cols,rows=grid[key];assert len(ids)<=cols*rows
  maps.append({'asset':key,'facilityIds':ids})
 # Rule VM exposes actual authoritative catalog and cats for coverage checking.
 parts=re.findall(r'<script(?:\s[^>]*)?>(.*?)</script>',entry,re.S);assert len(parts)==4
 q="""const fs=require('fs'),vm=require('vm');const v=JSON.parse(fs.readFileSync(0,'utf8'));process.stdout.write(vm.runInNewContext(v.trail+'\\n'+v.rules+'\\nJSON.stringify({devices:Object.keys(Rules.devices),cats:Rules.cats})',{}));"""
 catalogs=json.loads(subprocess.check_output(['node','-e',q],input=json.dumps({'trail':parts[0],'rules':src['rules']}),text=True))
 assert len(catalogs['devices'])==68 and len(catalogs['cats'])==19
 assigned=[i for v in maps for i in v['facilityIds']]
 assert len(assigned)==len(set(assigned))==68 and set(assigned)==set(catalogs['devices']),('facility atlas coverage',len(assigned),set(catalogs['devices'])-set(assigned))
 catmap={'founders':['橘猫','掘地猫','灵巧猫'],'pantry':['纸鸢猫','米袋猫','回声猫','雪团猫'],'flight':['穿堂猫','焖锅猫','长舌猫'],'stoveVisitors':['熄火猫','尝汤猫','锅盖猫'],'kitchenVisitors':['蒸汽猫','擀面猫','口袋猫'],'visitors':catalogs['cats'][8:11]}
 cats=[i for v in catmap.values()for i in v];assert len(cats)==len(set(cats))==19 and set(cats)==set(catalogs['cats'])
 mediaRGBA=sum(row['decodedRGBAUpperBound']for row in ims.values())
 # R50 and exact projected Stage4 native source raw sizes, not compiler output.
 new_main_replace={'game.js':len(src['native'].encode()),'rules.js':len(src['rules'].encode()),'screen.js':len(src['screen'].encode())}
 originalMain=packets['main']['rawSourceBytes'];delta=sum(new_main_replace[k]-(WX/k).stat().st_size for k in new_main_replace)
 additions=[]
 for path in sorted(missing):
  stub=OWN/'entries'/path;assert stub.is_file()and not (WX/path).exists()
  assert stub.read_text().startswith('//')and len(stub.read_text().splitlines())==1
  subprocess.run(['node','--check',str(stub)],check=True,capture_output=True,text=True)
  additions.append({'path':path,'source':'entries/'+path,'sha256':file_sha(stub),'bytes':stub.stat().st_size,'mustBeAbsentInBaseline':True})
 # Validate all directory entries via a virtual union, not an output package.
 paths={row['path']for row in all_rows}
 assert not paths.intersection(x['path']for x in additions)
 view=paths|{x['path']for x in additions}
 assert all(v+'game.js'in view for v in named.values())
 assert all(v['path']in paths for v in expected.values())
 if a.release:
  projected=[{'path':x['path'],'sourceSHA256':x['sha256'],'bytes':x['bytes']}for x in additions]
  assert sorted(meta.get('packageAdditions',[]),key=lambda x:x['path'])==projected,'Final composer omitted/changed a required text entry'
 # No file in original package is modified. Projected raw bytes only.
 final_total=sum(row['bytes']for row in all_rows)+delta+sum(x['bytes']for x in additions)
 addon={'schema':1,'base':{'r50WeChatTreeSHA256':tree_sha,'r50GameJsonSHA256':file_sha(WX/'game.json'),'r50FileCount':len(all_rows),'stage4':EXPECTED},'additions':additions}
 if a.verify_additions:
  assert json.loads(a.verify_additions.read_text())==addon,'Package additions base/source hash mismatch'
 out={'schema':1,'stage4':EXPECTED,'auditedExactSource':expected_hash,'releaseMode':bool(a.release),
      'commonJSMainDependencies':deps,'directSoundCues':direct_cues,'projectedAllEightEntriesPresent':True,'originalTreeSHA256':tree_sha,'originalGameJsonSHA256':file_sha(WX/'game.json'),'orientation':cfg['deviceOrientation'],'project':project,'groups':groups,'startupGroups':initial,
      'packets':packets,'totalFiles':len(all_rows),'rawSourceBytes':sum(row['bytes']for row in all_rows),
      'imageCount':len(ims),'audioCount':len(sounds),'decodedRGBAUpperBound':mediaRGBA,
      'missingDirectoryEntrypoints':missing,'directScreenImageKeys':direct,'dynamicKeysVerified':['greenTab','creamTab','hudStrip','paperPanel','redBadge','disabledTab','r43Rooms','greenhouse','clocktower','machines','devices23'],
      'facilityAtlasCoverage':maps,'catAtlasCoverage':catmap,
      'projectedNativeReplacements':new_main_replace,'projectedMainRawBytes':originalMain+delta,'projectedFullRawBytesWithEntries':final_total,
      'formalTools':read_sdk_presence(),'notes':['Source byte counts and numeric headers only; not compiler package sizes','Root/name match verified exactly, loadSubpackage official behavior not executed here','No artwork changed, no media exported or media archive built','Decoded RGBA upper bound does not measure true platform GPU/CPU resident memory']}
 for dest,obj in ((a.inventory,out),(a.additions,addon)):
  if dest:
   assert dest.resolve().parent==OWN and dest.suffix=='.json'
   with dest.open('x',encoding='utf-8')as f:json.dump(obj,f,ensure_ascii=False,indent=2);f.write('\n')
 print(json.dumps({'originalTreeSHA256':tree_sha,'originalGameJsonSHA256':out['originalGameJsonSHA256'],'packets':{k:{'files':v['fileCount'],'bytes':v['rawSourceBytes'],'directoryGameJsPresent':v['directoryGameJsPresent']}for k,v in packets.items()},'imageCount':len(ims),'audioCount':len(sounds),'totalFiles':len(all_rows),'rawSourceBytes':out['rawSourceBytes'],'decodedRGBAUpperBound':mediaRGBA,'missingDirectoryEntrypoints':missing,'auditedExactSource':expected_hash,'releaseMode':bool(a.release),'projectedMainRawBytes':out['projectedMainRawBytes'],'projectedFullRawBytesWithEntries':final_total,'projectedAllEightEntriesPresent':True,'commonJSMainDependencies':deps,'directSoundCues':direct_cues,'facilityAtlasCount':len(assigned),'catAtlasCount':len(cats),'formalTools':out['formalTools'],'project':project,'additions':additions},ensure_ascii=False,indent=2))

if __name__=='__main__':main()
