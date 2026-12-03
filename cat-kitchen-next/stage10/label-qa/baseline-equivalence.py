"""No browser or product write. Exact recovered Stage8/9 source and prior
numeric native evidence justify comparable defense-label baseline reuse.
Do not claim a new direct native Stage9 six-case run."""
from pathlib import Path as P
import runpy,hashlib,json,re,difflib
D=P(__file__).resolve().parent;N=D.parents[1];B=N.parent/'R50-restored-clean';C=N/'restore-git-ui-8f2ad82';G=N/'restore-git-game-22c99c9';U=N/'restore-git-release-fbe67f5';T=N/'restore-git-ground-d1f15f9';S=N/'restore-git-causal-dfcf8d3';V=N/'restore-git-readable-e263e12';Q=N/'readability-stage9/label-qa'
sha=lambda x:hashlib.sha256(x if isinstance(x,bytes) else x.encode()).hexdigest()
_,m,b=runpy.run_path(str(S/'assemble-causal-vfx.py'))['build_sources'](B,C,S,game=G,release=U,ground=T)
_,n,c=runpy.run_path(str(V/'assemble-readability.py'))['build_sources'](B,C,V,game=G,release=U,ground=T,causal=S)
assert (m['screenSHA256'],m['entrySHA256'])==('cac63b638232446a222f5ea40df67808646115359d0267b98820f961fe5ff03b','888ecc169f4caa4a406e2321e9e57fb0ddebd382870059af20c6b839eae4bf88')
assert (n['screenSHA256'],n['entrySHA256'])==('3b47a2870a8de858092d2f02fe522ee06d57e7b4e13fa7f810c8d3b4024e22e0','3e6bc7f5fd9e1d506bf01c52732f0ac252c4bc0f7fd995a2c71192458350770a')
assert all(b[k]==c[k] for k in ('rules','host','native'))
x,y=b['screen'],c['screen'];assert sha(x)==m['screenSHA256'] and sha(y)==n['screenSHA256']
# Exact function-level evidence: original scope indent and first closing
# brace at that indent. Single-line declarations compare their exact line.
def fn(src,name):
 i=src.index('function '+name+'(');line=src[ src.rfind('\n',0,i)+1:src.find('\n',i) ];indent=src[src.rfind('\n',0,i)+1:i]
 if line.rstrip().endswith('}') and line.count('{')==line.count('}'):return src[i:src.find('\n',i)]
 match=re.search(r'\n'+re.escape(indent)+r'\}(?=\n|$)',src[i:]);assert match,name
 return src[i:i+match.end()]
names=('defenseCrowd48','combatLabelObstacles','paintCombatLabel','defenseBody','workshop','sceneHeader','sceneHint','camera','overviewCamera','mapNavigation','syncLayout','draw','worldTarget44','paintRoomProtection8','stagedFoot48','actorSize48','defenseRank48','chefMotion','fixtureGround50','gunArt')
identical={}
for name in names:
 a,z=fn(x,name),fn(y,name);assert a==z,name;identical[name]=sha(a)
# Prefix modules unchanged, including mandatory data and C1 placement.
for name in ('KitchenCombatLabels','KitchenProtectionState'):
 def mod(src):
  i=src.index('const '+name+'=');j=src.index('})();',i)+5;return src[i:j]
 a,z=mod(x),mod(y);assert a==z,name;identical[name]=sha(a)

# The only changed live district draw is exact typography guard; normalize
# these known presentation strings, then require every other byte equal.
link=json.loads((V/'label-qa/protection-status.json').read_text())
a,z=fn(x,'district'),fn(y,'district');assert z.count(link['districtAfter'])==1
assert a==z.replace(link['districtAfter'],link['districtBefore'],1)
a,z=fn(x,'mapLabel44'),fn(y,'mapLabel44')
z=z.replace(link['functionAfter'],link['functionBefore'],1).replace(link['fontAfter'],"fitText(x2+4,b-4,status,w2-8,10,'#f1e3c3',650);",1)
assert a==z
oldBranch="  if(!night&&!def)return null;const kind=night?'night':'def',top=night?54:sceneTop,bottom=night?viewH-62:sceneBottom;"
newBranch="  if(!night&&!def)return null;const nightLayout=night?nightControlLayout9(viewH):null,kind=night?'night':'def',top=night?nightLayout.top:sceneTop,bottom=night?nightLayout.footer:sceneBottom;"
assert x.count(oldBranch)==1 and y.count(newBranch)==1
# Verify exact entire touch helper once normalized; defense false night branch
# projects same sceneTop/Bottom, not changed shared path.
start=list(re.finditer(r'\n function (\w+)\(',x[:x.index(oldBranch)]))[-1].group(1)
assert fn(x,start)==fn(y,start).replace(newBranch,oldBranch,1)
# Complete change location manifest (not source contents).
a,z=x.splitlines(),y.splitlines();changes=[]
for op,i,j,k,l in difflib.SequenceMatcher(None,a,z,autojunk=False).get_opcodes():
 if op!='equal':
  f=list(re.finditer(r'function (\w+)\(', '\n'.join(a[:max(1,i+1)])))
  changes.append({'op':op,'oldLine':[i+1,j],'newLine':[k+1,l],'near':f[-1].group(1) if f else 'preamble'})
def proof(name,expected):
 p=Q/name;assert sha(p.read_bytes())==expected
 return p
p0=proof('stage8-baseline-pilot.jsonl','a0b498a84ebcfa1b56b72c5a10fbd1f6e88c0137784963d7f15304c923e30ed1')
p1=proof('stage8-baseline-rest.jsonl','d4a5e1f72850c7980eeff4a3587167f4c00750350f7d1b0a6f88e929b47f610e')
cases=[]
for p in (p0,p1):
 lines=[json.loads(l) for l in p.read_text().splitlines()];assert lines[0]['actualScreen']==m['screenSHA256'] and lines[0]['actualEntry']==m['entrySHA256']
 for q in lines[1:]:
  assert q['pass'];cases.append({'viewport':q['viewport'],'spec':q['spec'],'frames':len(q['frames']),'fixture':q['fixtureSHA'],'stateEnd':q['end']})
assert len(cases)==6 and sum(q['frames'] for q in cases)==964
salvage=proof('salvage-modal-only-analysis.json','a85d0f38072b098b5b8647ee8624a389be4a4ae6914b554f03f9b27407e47cfd')
res=json.loads(salvage.read_text());assert sum(q['paired'] for q in res['cases'])==203
for q in res['cases']:
 assert q['finalPass'] and q['baselinePass'] and not q['differences'] and not q['areaIncreaseFrames'] and not q['protectionTokensLost'] and not q['unrepresentedVisibleFinal'] and q['samePhaseProjectedDisplacement']['relative']['max']==0
p=proof('protection-status-native.json','371a011f66a5c2a1d24fbdd6a08d965a25edce13820cbc4d39ae7afc5847a00c');native=json.loads(p.read_text())
assert native['pass'] and native['screen']==n['screenSHA256'] and native['entry']==n['entrySHA256']
fit=native['samples'][-1];assert fit['tag']=='district fit' and fit['ui']['own']['shield']==5
st=[{k:v for k,v in q.items() if k in ('t','font','w','scope')} for q in fit['texts'] if q.get('scope')]
assert any(q['scope']['protectedStatus'] and '10px' in q['font'] for q in st)
assert any(not q['scope']['protectedStatus'] and '12px' in q['font'] for q in st)
assert any(v.get('inline') and any(x['kind']=='shield' for x in v['inline']) for v in fit['protection'])
print(json.dumps({'stage8':{k:m[k] for k in ('screenSHA256','entrySHA256','rulesSHA256','hostSHA256','nativeSHA256')},'stage9':{k:n[k] for k in ('screenSHA256','entrySHA256','rulesSHA256','hostSHA256','nativeSHA256')},'identicalFunctionAndModuleSHA':identical,'districtNormalizedEqual':True,'mapLabelNormalizedEqual':True,'defenseMapGestureNormalizedEqual':start,'changeRegions':changes,'priorNativeBaselineCases':cases,'priorNativeSalvageExactFrames':203,'exactStage9ProtectionFit':st,'proofScope':'Source-equivalent live paths plus matched native severe geometry and exact final shield-fit proof. Not direct Stage9 reexecution of six normal paths.'},ensure_ascii=False,separators=(',',':')))
