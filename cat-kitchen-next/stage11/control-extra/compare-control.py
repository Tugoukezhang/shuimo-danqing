"""Text only exact rule/visual subset comparison of preserved current probe."""
from pathlib import Path
import hashlib,json
D=Path(__file__).resolve().parent
def rows(n):return list(map(json.loads,(D/n).read_text().splitlines()))
meta,*after=rows('control-after.jsonl')
assert meta['screen']=='d3edc6648d7d926dcf27195aebddd289b75a72c8442e59587ba806053003b408'
results=[]
for f,new in zip(['control-before-pilot.jsonl','control-before-390.jsonl'],after):
 oldmeta,old=rows(f);assert oldmeta['screen']=='75e192607a29e953570ecad333a9190b51198891e5beb634abe1eada147fc897'
 assert oldmeta['fixture']==meta['fixture'] and old['pass'] and new['pass'] and old['width']==new['width'] and old['trustedTouches']==new['trustedTouches']==10
 assert old['savedSHA']==new['savedSHA']
 for x,y in zip(old['events'],new['events']):
  assert all(x[k]==y[k] for k in ('name','room','ok','beforeSHA','afterSHA'))
 for x,y in zip(old['samples'],new['samples']):assert x['tag']==y['tag'] and x['stateSHA']==y['stateSHA'] and x['frost']==y['frost']
 ids=meta['fixture']['chillIds'];net=meta['fixture']['netId'];no,nw=old['samples'][0],new['samples'][0];lateO,lateN=old['samples'][4],new['samples'][4];chO,chN=old['samples'][5],new['samples'][5]
 hurt=lambda q:{v['id'] for v in q['bodies'] if v['pose']==3}
 assert net not in hurt(no) and hurt(nw)=={net} and net in hurt(lateO) and net not in hurt(lateN)
 assert hurt(chO)==set(ids+[net]) and hurt(chN)==set(ids)
 assert len(nw['netCues'])==1 and nw['netCues'][0]['id']==net and len(nw['repairs'])==2 and not lateN['netCues'] and not lateN['repairs']
 for j,k in [(1,2),(7,8)]:
  p,q=new['samples'][j],new['samples'][k];assert p['now']==q['now'] and p['bodies']==q['bodies'] and p['netCues']==q['netCues'] and p['repairs']==q['repairs'] and p['frost']==q['frost']
 assert not new['samples'][-1]['netCues'] and not new['samples'][-1]['repairs'] and not new['samples'][-1]['frost']
 results.append({'width':new['width'],'trusted':new['trustedTouches'],'exactRuleOperations':len(new['events']),'exactSampleStates':len(new['samples']),'frostMarksUnchanged':True,'netId':net,'chillIds':ids,'cueRoot':nw['netCues'][0]['root'],'cueRect':nw['netCues'][0]['rect'],'gains':[(e['target'],e['receipts'][0]['gain'],e['source']['slot']) for e in nw['repairs']],'savedSHA':new['savedSHA']})
print(json.dumps({'pass':True,'cases':results},ensure_ascii=False,indent=2))
