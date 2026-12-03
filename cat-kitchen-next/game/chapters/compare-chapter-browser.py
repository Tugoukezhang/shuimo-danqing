"""Independent paired native path evidence checks; no images or rule edits."""
import json
from pathlib import Path
D=Path(__file__).resolve().parent
read=lambda n:[json.loads(l) for l in (D/n).read_text().splitlines()]
a=read('chapter-browser-before.jsonl')[1:]+read('chapter-browser-entry-before.jsonl')[1:];b=read('chapter-browser-after.jsonl');assert len(b)==7
count=touches=0
for d in b[1:]:
 old=next(x for x in a if x['success'] and x['case']==d['case'] and x['viewport']==d['viewport']);assert d['success'] and d['fixtureSHA']==old['fixtureSHA'];assert len(d['snaps'])==len(old['snaps']);assert len(d['nativeTouches'])==len(old['nativeTouches']);touches+=len(d['nativeTouches'])
 for x,y in zip(old['snaps'],d['snaps']):
  count+=1;assert x['tag']==y['tag'];assert all(x[k]==y[k] for k in ('t','status','player','chapter','value','food','hp','door','wins','record','points','rawSHA','targets')),(d['viewport'],d['case'],y['tag'])
  names=[v['t'] for v in y['labels']];prev=[v['t'] for v in x['labels']]
  if y['tag']=='actual terminal card':
   if d['case']=='deadline':assert prev.count('厨房失守')>=2 and names.count('章节目标未达')>=2 and any('已到120秒' in n for n in names) and y['hp']>0 and y['value']==0
   else:assert '守住厨房了' in prev and names.count('章节完成')>=2 and any('守满40秒' in n for n in names)
  if y['tag']=='actual saved chapter resume':assert any(('再守1秒' if d['case']=='wait' else '截止剩1秒') in n for n in names)
  if y['tag']=='actual first crop25 at 25sec':assert any('25/25' in n and '再守15秒' in n for n in names) and y['status']=='live'
  if y['tag']=='active enemy before minimum':assert any('再守7秒' in n for n in names) and any('正在攻击' in n for n in prev)
  if y['tag']=='39sec before minimum':assert any('再守1秒' in n for n in names)
assert count==32 and touches==34
print(json.dumps({'pairedPaths':6,'pairedSnapshots':count,'trustedTouches':touches,'allSaveBytesAndTargetsIdentical':True,'minAndDeadlineReasonProven':True},ensure_ascii=False))
