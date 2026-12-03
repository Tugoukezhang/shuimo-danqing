"""One real-input case: held press cancelled across equal-size safe inset shift.
Uses the new independent QA harness, all result output is text/numeric only."""
from pathlib import Path
import sys
D=Path(__file__).resolve().parent
source=(D/'h5-safe-area.py').read_text()
needle="act=p.evaluate(\"safeLabels.filter(a=>a.t==='猫咪夜访').at(-1)\");b=case['before']['canvas'];x=b[0]+act['x']*b[2]/360;y=b[1]+(act['y']-4)*b[2]/360;p.touchscreen.tap(x,y);"
assert source.count(needle)==1
source=source.replace('for w,h in [(320,568),(390,844)]:','for w,h in [(320,568)]:').replace('for insets in [(0,0,0,0),(44,4,34,4),(74,12,48,12)]:','for insets in [(44,4,34,4)]:')
# Keep target within same visible card even when safe rect shifts horizontally.
new="""act=p.evaluate("safeLabels.filter(a=>a.t==='猫咪夜访').at(-1)");b=case['before']['canvas'];x=b[0]+act['x']*b[2]/360;y=b[1]+(act['y']-4)*b[2]/360
    sess.send('Input.dispatchTouchEvent',{'type':'touchStart','touchPoints':[{'x':x,'y':y,'id':0}]});p.wait_for_timeout(40)
    sess.send('Emulation.setSafeAreaInsetsOverride',{'insets':{'top':44,'right':8,'bottom':34,'left':0}});p.wait_for_timeout(80);case['shifted']=p.evaluate(MEASURE)
    assert abs(case['shifted']['canvas'][0]-b[0])>3 and case['shifted']['canvas'][2:]==b[2:],(b,case['shifted']['canvas'])
    sess.send('Input.dispatchTouchEvent',{'type':'touchEnd','touchPoints':[]});p.wait_for_timeout(100);case['afterOldRelease']=p.evaluate(MEASURE);assert '猫咪夜访' in case['afterOldRelease']['labels'] and '实时潜入' not in case['afterOldRelease']['labels']
    act=p.evaluate("safeLabels.filter(a=>a.t==='猫咪夜访').at(-1)");b=case['shifted']['canvas'];x=b[0]+act['x']*b[2]/360;y=b[1]+(act['y']-4)*b[2]/360;p.touchscreen.tap(x,y);"""
source=source.replace(needle,new).replace("p.touchscreen.tap(x,y);p.wait_for_function", "p.touchscreen.tap(x,y);p.wait_for_function")
assert "case['afterOldRelease']" in source
exec(compile(source,str(D/'h5-safe-area.py'),'exec'),{'__file__':str(D/'h5-safe-area.py'),'__name__':'__main__'})
