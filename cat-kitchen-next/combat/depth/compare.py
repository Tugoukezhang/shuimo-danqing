"""Exact paired numeric observations; allows documented intermediate native move capture timing variation."""
from pathlib import Path
import json,math
from PIL import Image
p=Path(__file__).resolve().parent;root=p.parents[1]
read=lambda n:[json.loads(l) for l in (p/n).read_text().splitlines()]
before=read('before.jsonl');after=read('after.jsonl')
assert len(before)==len(after)==4
assert all(x['manifest']['screenSHA256']=='7615204232b7c79eeed451e47bed6df0b6851977dfbf7ec45853e200bb57f3c2' and x['manifest']['entrySHA256']=='66382ee3bba48a282bcfbd5510b2786ae509651b95712c01e324e63b1c5690a3' for x in before)
assert all(x['manifest']['screenSHA256']=='e8d912d1812425a2517afcf8d419321d7fc1c41cb0b4a5dd8224591b83e0e5f9' and x['manifest']['entrySHA256']=='f5583483f409af778745512991b053d8cbd562b23e824787a58760a3ebdcacf8' for x in after)
assert all(r['manifest']['rulesSHA256']=='1df141b57568b8bc01234e3b30d27dcba57f1091c869cf0100bc4cede1d44437' for r in before+after)
pairs=[];unique=set()
for left,right in zip(before,after):
 assert (left['map'],left['viewport'])==(right['map'],right['viewport'])
 for key in ('finalStateSHA','rulesAims','touches','finalPlayer','finalOccupancy','finalEntryFoodLost','finalEntryHpLost','helperDraws','helperBottomOffsetMax','helperCenterOffsetMax','overlapCount','maxSharedAlphaCenters'):
  assert left[key]==right[key],(key,left['map'],left['viewport'])
 assert left['inversions'] and not right['inversions']
 assert not left['wrongHorizontalFaces'] and not right['wrongHorizontalFaces']
 assert not left['pageErrors'] and not right['pageErrors']
 assert len(left['samples'])==len(right['samples'])
 route_error=0;ties=0;camera_diffs=[];matched_rect_error=0;matched_draws=0;extra=[]
 for old,new in zip(left['samples'],right['samples']):
  assert old['time']==new['time'] and old['phase']==new['phase'] and old['owners']==new['owners']
  delta=max(abs(old['camera'][k]-new['camera'][k])for k in ('z','zy','dx','dy'));matched=delta<1e-7
  if not matched:
   assert old['phase'] in ('pan','chase-pan')
   camera_diffs.append({'time':old['time'],'phase':old['phase'],'delta':delta,'oldCamera':old['camera'],'newCamera':new['camera']})
  A={q['actor']:q for q in old['actorData']};B={q['actor']:q for q in new['actorData']}
  if set(A)!=set(B):
   assert not matched and set(A)^set(B)=={'scout'}
   extra.append({'time':old['time'],'phase':old['phase'],'oldScoutCull':old['scoutCull'],'newScoutCull':new['scoutCull']})
  if matched:
   assert old['labels']==new['labels'] and old['rings']==new['rings']
  ids=sorted(set(A)&set(B))
  for k in ids:
   a,b=A[k],B[k];unique.add((a['sprite']['key'],*a['sprite']['crop']))
   assert a['world']==b['world'] and a['route']==b['route'] and a['face']==b['face']
   assert a['sprite']['crop']==b['sprite']['crop'] and a['sprite']['key']==b['sprite']['key'] and a['sprite']['mirror']==b['sprite']['mirror']
   route_error=max(route_error,*[abs(x-y)for x,y in zip(a['world'],b['world'])])
   if matched:
    err=max(abs(a['sprite'][z]-b['sprite'][z])for z in ('left','top','w','h'))
    matched_rect_error=max(matched_rect_error,err);matched_draws+=1;assert err<1e-7
  for i,k in enumerate(ids):
   for j in ids[i+1:]:
    if abs(A[k]['foot'][1]-A[j]['foot'][1])<1e-7 and abs(B[k]['foot'][1]-B[j]['foot'][1])<1e-7:
     ties+=1
     assert (A[k]['sprite']['sequence']<A[j]['sprite']['sequence'])==(B[k]['sprite']['sequence']<B[j]['sprite']['sequence'])
 pairs.append({'map':left['map'],'viewport':left['viewport'],'framesPerVersion':len(left['samples']),'nativeActionsPerVersion':len(left['touches']),'unchangedStateSHA':left['finalStateSHA'],'unchangedRulesAims':left['rulesAims'],'unchangedOccupancy':left['finalOccupancy'],'unchangedPenalties':[left['finalEntryFoodLost'],left['finalEntryHpLost']],'routeWorldDeltaMax':route_error,'matchedCameraDrawRects':matched_draws,'matchedCameraRectDeltaMax':matched_rect_error,'sameYActualPairsVerified':ties,'intermediateNativeMoveFrameDifferences':camera_diffs,'extraOffscreenCullingDifference':extra,'realBodyAlphaOverlapUnchanged':left['overlapCount'],'maxRealBodyAlphaOverlapCentersUnchanged':left['maxSharedAlphaCenters'],'wrongOrderBefore':len(left['inversions']),'wrongOrderAfter':len(right['inversions']),'worstBefore':max(left['inversions'],key=lambda x:x['sharedAlphaCenters']),'helperBottomMax':right['helperBottomOffsetMax'],'helperCenterMax':right['helperCenterOffsetMax'],'scoutFacingHorizontalSamples':right['scoutHorizontalFaces'],'scoutFacingMismatch':len(right['wrongHorizontalFaces']),'scoutCulledBeforeAfter':[left['scoutCullCount'],right['scoutCullCount']],'scoutEdgeBeforeAfter':[left['scoutEdgeCount'],right['scoutEdgeCount']]})
# Numeric source alpha bounding metadata only (no raster export).
files={'garments':'wardrobe-art/garments.png','chefMotion41':'motion-art/chefMotion41.png','catMotion41':'motion-art/catMotion41.png','founders':'visitor-art/founders.png'}
source_alpha=[]
for key,sx,sy,w,h in sorted(unique):
 with Image.open(root/'R50-restored-clean/wechat'/files[key]) as im:
  a=im.convert('RGBA').getchannel('A').crop((int(sx),int(sy),int(sx+w),int(sy+h))).point(lambda x:255 if x>=32 else 0)
  source_alpha.append({'key':key,'sheet':im.size,'sourceCell':[sx,sy,w,h],'alpha32BBox':a.getbbox()})
out={'paired':pairs,'totals':{'pages':8,'samples':sum(x['framesPerVersion']*2 for x in pairs),'nativeTouchOrDragActions':sum(x['nativeActionsPerVersion']*2 for x in pairs),'unchangedStatePairs':4,'matchedCameraActorDraws':sum(x['matchedCameraDrawRects'] for x in pairs),'sameYActualPairsVerified':sum(x['sameYActualPairsVerified']for x in pairs),'beforeWrongOrderEvents':sum(x['wrongOrderBefore']for x in pairs),'afterWrongOrderEvents':sum(x['wrongOrderAfter']for x in pairs),'nativeIntermediateSamplesWithDifferentCamera':sum(len(x['intermediateNativeMoveFrameDifferences'])for x in pairs)},'originalReadOnlyAlphaMetadata':source_alpha}
print(json.dumps(out,ensure_ascii=False,indent=2))
