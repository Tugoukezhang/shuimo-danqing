"""Short actual check for the exact final all-module composition. No raster output."""
from pathlib import Path
import sys,runpy,re,json,hashlib,subprocess,traceback
from playwright.sync_api import sync_playwright
own=Path(__file__).resolve().parent;root=own.parents[1];base=root/'R50-restored-clean';checkout=own.parent/'restore-git-4a2830f';combat=own.parent/'combat-stage2-final'
saved=sys.argv;sys.argv=[str(own/'actual-depth.py')]
m=runpy.run_path(str(own/'actual-depth.py'),run_name='depth_helper');sys.argv=saved
G=m['run'].__globals__
h,meta=runpy.run_path(str(combat/'assemble-combat.py'))['build'](base,checkout,combat)
assert (meta['screenSHA256'],meta['rulesSHA256'],meta['entrySHA256'])==('864898d9a67344ad5076b1e00cccc057f96ee8ab43857efb9d82c8ac572d68d7','a93153ecd1dfaeeec048f2a91d7c8b82a37f535b30387216c59dfeacb74f3ff5','e96770c19638a7d6ee7db4ce0133747be3a6ef41747c672c18b5e53a3c3441a0')
parts=re.findall(r'<script(?:\s[^>]*)?>(.*?)</script>',h,re.S);assert len(parts)==4
rules=next(s for s in parts if hashlib.sha256(s.encode()).hexdigest()==meta['rulesSHA256'])
fixtures={v['map']:v for v in json.loads(subprocess.check_output(['node','-e',G['setup']],input=json.dumps({'trail':parts[0],'rules':rules}),text=True))}
G.update(entry=h,manifest=meta,fixtures=fixtures);G['opt'].after=True
out=own/'final-combined-depth320.jsonl'
with out.open('x',encoding='utf8') as f,sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=str(root/'R49-browser-test/chrome-headless-shell-linux64/chrome-headless-shell'),args=['--no-sandbox','--disable-gpu-shader-disk-cache','--disable-cache','--disk-cache-size=1'])
 try:
  prior={v['map']:v for v in map(json.loads,(own/'after.jsonl').read_text().splitlines()) if v['viewport'][0]==320}
  for mapid in (18,):
   try:
    d=m['run'](b,mapid,320,568);assert not d['inversions'] and not d['wrongHorizontalFaces'] and not d['pageErrors']
    o=prior[mapid];assert d['finalPlayer']==o['finalPlayer'] and d['finalOccupancy']==o['finalOccupancy'] and d['finalEntryFoodLost']==o['finalEntryFoodLost'] and d['finalEntryHpLost']==o['finalEntryHpLost']
    assert d['rulesAims']==o['rulesAims'] and d['touches']==o['touches']
    assert len(d['samples'])==len(o['samples']);different=[];rectErr=0;common=0;ties=0
    for a,c in zip(o['samples'],d['samples']):
     assert a['time']==c['time'] and a['phase']==c['phase'] and a['owners']==c['owners']
     e=max(abs(a['camera'][k]-c['camera'][k])for k in ('z','zy','dx','dy'))
     if e>1e-7:assert a['phase'] in ('pan','chase-pan');different.append({'phase':a['phase'],'time':a['time'],'cameraDelta':e})
     A={q['actor']:q for q in a['actorData']};C={q['actor']:q for q in c['actorData']}
     if e<1e-7:assert set(A)==set(C) and a['labels']==c['labels'] and a['rings']==c['rings']
     for actor in set(A)&set(C):
      x,y=A[actor],C[actor];assert x['route']==y['route'] and x['world']==y['world'] and x['face']==y['face'];assert x['sprite']['crop']==y['sprite']['crop']
      if e<1e-7:
       err=max(abs(x['sprite'][k]-y['sprite'][k])for k in ('left','top','w','h'));rectErr=max(rectErr,err);common+=1;assert err<1e-7
     for i,actor in enumerate(sorted(set(A)&set(C))):
      for mate in sorted(set(A)&set(C))[i+1:]:
       if abs(A[actor]['foot'][1]-A[mate]['foot'][1])<1e-7 and abs(C[actor]['foot'][1]-C[mate]['foot'][1])<1e-7:
        ties+=1;assert (A[actor]['sprite']['sequence']<A[mate]['sprite']['sequence'])==(C[actor]['sprite']['sequence']<C[mate]['sprite']['sequence'])
    d['comparisonToDepthIndependent320']={'sameCompleteStateSHA':d['finalStateSHA']==o['finalStateSHA'],'priorStateSHA':o['finalStateSHA'],'commonActorWorldIdentical':True,'sameAimsAndTouches':True,'matchedCameraRects':common,'maxRectDelta':rectErr,'sameYStablePairs':ties,'differentIntermediateNativeMoveSamples':different}
    f.write(json.dumps(d,ensure_ascii=False,separators=(',',':'))+'\n');f.flush()
    print(json.dumps({'map':mapid,'samples':d['samplesCount'],'actions':len(d['touches']),'wrongOrder':len(d['inversions']),'maxAlphaOverlap':d['maxSharedAlphaCenters'],'wrongFacing':len(d['wrongHorizontalFaces']),'scoutCulled':d['scoutCullCount'],'scoutEdge':d['scoutEdgeCount'],'state':d['finalStateSHA'],'comparison':d['comparisonToDepthIndependent320'],'errors':d['pageErrors']},ensure_ascii=False),flush=True)
   except Exception as e:f.write(json.dumps({'map':mapid,'error':str(e),'traceback':traceback.format_exc()},ensure_ascii=False)+'\n');f.flush();raise
 finally:b.close()
