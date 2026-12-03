"""Exact numerical before/after quick action and role identity comparison."""
from pathlib import Path
import json
D=Path(__file__).resolve().parent
def rows(n):return list(map(json.loads,(D/n).read_text().splitlines()))
a,b=rows('quick-before.jsonl'),rows('quick-after.jsonl')
assert a[0]['screenSHA']=='3b47a2870a8de858092d2f02fe522ee06d57e7b4e13fa7f810c8d3b4024e22e0'
assert b[0]['screenSHA']=='774296774544a58e57e9de8e2b8dcec275c56ba8a0ee88b68d61f86168062232'
result=[]
for x,y in zip(a[1:],b[1:]):
 assert x['viewport']==y['viewport'] and x['pass'] and y['pass'] and x['trustedTouches']==y['trustedTouches']==32
 for k in ('cards','initial','pawRule','skillRule','paw'):assert x[k]==y[k],k
 assert all(x['reload'][k]==y['reload'][k] for k in ('raid','savedSHA','sameStore'))
 assert x['reload']['main']['age']>=480 and y['reload']['main']['age']>=480
 assert all(x['reload']['main'][k]==y['reload']['main'][k] for k in x['reload']['main'] if k!='age')
 count=0
 for old,new in zip(x['skill'],y['skill']):
  assert all(old[k]==new[k] for k in ('kind','pose','rulePose','age','x','y','hitTurn','t'))
  assert old['draw']['rect']==new['draw']['rect'] and old['draw']['alpha']==new['draw']['alpha']
  if new['pose']==2:
   assert old['draw']['key']=='catMotion41' and new['draw']['key']=='founders' and new['draw']['source']==[352,0,176,176];count+=1
  else:assert old['draw']==new['draw']
 assert count==2
 result.append({'viewport':y['viewport'],'exactSelectedCards':len(y['cards']),'ordinaryFramesSame':len(y['paw']),'skillWrongSheetReplaced':count,'hurtFramesSame':len(y['skill'])-count,'sameDestRect':len(y['skill']),'stateSHAs':[y['initial']['stateSHA'],y['pawRule']['stateSHA'],y['skillRule']['stateSHA']],'saveSHA':y['reload']['savedSHA'],'trusted':y['trustedTouches']})
assert len(result)==2
w=rows('wardrobe-current.jsonl')
assert w[0]['screenSHA']==a[0]['screenSHA']
wardrobe=[]
for v in w[1:]:
 assert v['pass'] and v['trustedTouches']==69
 assert [r['i'] for r in v['cards']]==list(range(13)) and all(len(r['heroPoses'])==4 and r['selectedSaved'] for r in v['cards'])
 wardrobe.append({'viewport':v['viewport'],'styles':13,'previewPoses':52,'trusted':v['trustedTouches'],'reloadSHA':v['reload']['savedSHA']})
assert len(wardrobe)==2
print(json.dumps({'pass':True,'quick':result,'wardrobe':wardrobe},ensure_ascii=False,indent=2))
