"""Actual legacy R50 legal initial save (marker absent), no state changes
post-entry except actual user touches; begin from old built facility."""
from pathlib import Path
D=Path(__file__).resolve().parent;h=D/'purchase-browser.py';s=h.read_text()
def change(a,b):
 global s
 assert s.count(a)==1,a[:100];s=s.replace(a,b,1)
change("ctx.add_init_script(HOOK)\n pg=ctx.new_page()",'''ctx.add_init_script(HOOK)
 code="const R=require(process.argv[1]),s=R.create(0,false,{wins:0,rounds:0,firstGuide:'skipped',muted:true});R.seat(s,3);s.workshop=true;s.sceneUIVersion=42;s.rooms.forEach((r,i)=>r.worldRoom=i);if(!R.build(s,3,1,'dynamo'))throw Error('legal purchase');console.log(JSON.stringify(s));";oldRaw=json.loads(subprocess.check_output(['node','-e',code,str(BASE/'wechat/rules.js')],text=True));assert 'freezeRuleVersion' not in oldRaw;ctx.add_init_script('localStorage.setItem("kitchen-room-v1",'+json.dumps(json.dumps(oldRaw,ensure_ascii=False))+')')
 pg=ctx.new_page()''')
change("if o.candidate and name=='390':","if False:")
a=s.index("  assert st()['status']=='seat';click('开始守灶')");b=s.index("  res['pass']=not err\n except Exception",a)
s=s[:a]+'''  click('继续守厨房');tick(70);assert frame()['ui']['page']=='workshop' and st()['player']==3 and 'freezeRuleVersion' not in st();assert st()['rooms'][3]['slots'][1]['type']=='dynamo';snap('actual old marker-absent continue')
  before=st();tile(1);assert frame()['drawer']['kind']=='device';snap('old actual installed left')
  control('效果详情');snap('old current/next actual effect');control('返回');control('回收',False);snap('old actual refund confirm');confirm=next(x for x in frame()['tray'] if x['label']=='确认回收');control('取消',ms=0);tap(confirm['x']+confirm['w']/2,confirm['y']+confirm['h']/2,'old stale confirm',ms=18);assert st()==before;control('关闭');after=st();assert after==before and 'freezeRuleVersion' not in after;assert 'freezeRuleVersion' not in pg.evaluate('JSON.parse(localStorage.getItem("kitchen-room-v1"))');snap('old inspection and cancel exact state')
  res['oldStateExact']=True
'''+s[b:]
exec(compile(s,str(h),'exec'),{'__file__':str(h),'__name__':'__main__'})
