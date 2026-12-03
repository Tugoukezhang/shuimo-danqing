"""Exact candidate four secondary real 390 routes with actual causal-order
checks. Reuse independent harness in memory; no production modifications."""
from pathlib import Path
D=Path(__file__).resolve().parent;h=D/'repair-browser.py';s=h.read_text()
def change(a,b):
 global s
 assert s.count(a)==1,a[:90];s=s.replace(a,b,1)
change("if not o.case and fixture['name'] not in ('opposing','capped','full-noop','unpowered'):continue", "if not o.case and fixture['name'] not in ('cross-room','cart','bento','pears'):continue")
change("if label:click(label)","assert label;click(label);assert frame()['ui']['page']=='district'\n   if '全览' in [p['t'] for p in frame()['labels']]:click('全览')")
change("paused:scenePaused,state:JSON.parse(JSON.stringify(s))", "paused:scenePaused,arrivals:flights.filter(f=>f.receipt&&f.receipt.t===s.t&&f.receipt.shotKilled).map(f=>f.at+f.duration),state:JSON.parse(JSON.stringify(s))")
change("'active':q['ui']['active'],'paused':q['ui']['paused']", "'active':q['ui']['active'],'paused':q['ui']['paused'],'arrivals':q['ui']['arrivals']")
anchor="   if fixture['name']=='full-noop':assert not record['repairs']"
change(anchor,'''   if fixture['name'] in ('cross-room','cart'):
    target=[e for q in res['frames'] for e in q['repair'] if e['targetRoom']==1 and e['target']=='door'];assert target
    wanted='pulley' if fixture['name']=='cross-room' else 'cart'
    assert all(wanted in e['mechanisms'] and 'repair' in e['mechanisms'] and e['source'] is None for e in target)
   if fixture['name']=='bento':
    groups=[(q,e) for q in res['frames'] for e in q['repair'] if 'bento' in e['mechanisms']];assert groups
    for q,e in groups:
     assert q['arrivals'];assert abs(q['active']-e['age']*340-max(q['arrivals']))<1e-7
    res['bentoActualArrivalAligned']=True
   if fixture['name']=='pears':
    groups=[(q,e) for q in res['frames'] for e in q['repair'] if 'pears' in e['mechanisms']];assert groups
    assert all(q['clock']>=240 for q,e in groups)
    res['shieldExpiryAfterContactTime']=True
'''+anchor)
exec(compile(s,str(h),'exec'),{'__file__':str(h),'__name__':'__main__'})
