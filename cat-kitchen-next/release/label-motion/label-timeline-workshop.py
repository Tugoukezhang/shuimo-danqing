"""Only direct twelve-cat native workshop before its actual natural loss.
Do not alter rules or extend the original continuous run."""
from pathlib import Path
import sys
p=Path(__file__).resolve().parent/'label-timeline-browser.py';s=p.read_text();a="(D/'label-motion.js').read_text()";assert s.count(a)==1;s=s.replace(a,"(D/'label-motion-v2.js').read_text()",1)
x="click('继续守厨房');assert frame()['ui']['page']=='workshop';";assert s.count(x)==1;s=s.replace(x,x+"capture('workshop direct',800);out['trustedTouch']=p.evaluate('qaTimeline.touches');assert len(out['trustedTouch'])==1 and all(q['trusted'] and q['type']=='touch' for q in out['trustedTouch']);out['pass']=not out['errors'];out['continuity']=continuity(out['frames']);return out;",1)
sys.argv.extend(['--case','twelve']);exec(compile(s,str(p),'exec'),{'__file__':str(p),'__name__':'__main__'})
