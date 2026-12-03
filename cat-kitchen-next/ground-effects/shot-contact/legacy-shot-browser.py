"""Reuse the exact independent trusted-touch probe for old R50 marker-absent classic save."""
from pathlib import Path
D=Path(__file__).resolve().parent;h=D/'shot-browser.py';s=h.read_text()
def change(a,b):
 global s
 assert s.count(a)==1,a[:80];s=s.replace(a,b,1)
change("D/'fixtures-v1.json'","D/'legacy-fixture.json'")
change("assert f['slot'] in detail['actualFireSlots']","assert detail['actualFireSlots'] is None and f['slot'] in (0,1)")
change("f['actualSource'] is True","f['actualSource'] is None")
change("res['ruleStateEqual']=True;res['actualReceipt']", "assert 'freezeRuleVersion' not in before;res['oldMarkerAbsent']=True;res['ruleStateEqual']=True;res['actualReceipt']")
# Classical aggregate has representative flights (one per listed type), not an
# exact slot allocation. Require them to remain present and preserve rule state.
change("assert all(v['freezeApplied']==v['frozenVisual'] for v in observations)","assert all(v['freezeApplied']==v['frozenVisual'] for v in observations);assert len({(v['actor'],v['slot']) for v in observations})==2*len(res['actualReceipt'])")
exec(compile(s,str(h),'exec'),{'__file__':str(h),'__name__':'__main__'})
