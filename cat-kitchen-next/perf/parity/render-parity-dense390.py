"""Approved *only* two representative 390 twelve-cat local workshop frames.
Reuses frozen parity runner; no new scene route or production changes."""
from pathlib import Path
import sys
p=Path(__file__).resolve().parent/'render-parity.py';code=p.read_text();a="click('继续守厨房');assert f()['ui']['page']=='workshop';snap('workshop')";assert code.count(a)==1
code=code.replace(a,"""click('继续守厨房');assert f()['ui']['page']=='workshop';snap('workshop',(165,500));out['trustedTouch']=p.evaluate('qaParity.touches');assert len(out['trustedTouch'])==1 and all(q['trusted'] and q['type']=='touch' for q in out['trustedTouch']);out['success']=not out['errors'];return out""",1)
sys.argv.extend(['--width','390','--case','twelve'])
exec(compile(code,str(p),'exec'),{'__file__':str(p),'__name__':'__main__'})
