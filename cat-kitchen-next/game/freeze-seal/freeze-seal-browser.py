"""Actual native touch entry. Controlled dense snapshots derive from actual
model API history (no assigned HP); fresh setup is truly empty storage.
Read/render in memory only; output text/log, no media or full HTML."""
from pathlib import Path
import argparse,hashlib,json,re,runpy,subprocess,traceback,sys,copy
sys.dont_write_bytecode=True
from playwright.sync_api import sync_playwright
p=argparse.ArgumentParser();p.add_argument('--log',required=True,type=Path);p.add_argument('--baseline',action='store_true');p.add_argument('--width',type=int,choices=[320,390]);p.add_argument('--case',choices=['fresh','freeze-old','freeze-new','safe']);p.add_argument('--stage4',type=Path);p.add_argument('--checkout',type=Path);p.add_argument('--expected-screen');p.add_argument('--expected-rules');p.add_argument('--expected-host');p.add_argument('--expected-native');p.add_argument('--expected-entry');p.add_argument('--final-representative',action='store_true');o=p.parse_args()
D=Path(__file__).resolve().parent;ROOT=D.parents[2];BASE=ROOT/'R50-restored-clean';C=ROOT/'kitchen-next-20261203/restore-git-ui-8f2ad82'
sha=lambda t:hashlib.sha256(t if isinstance(t,bytes) else t.encode()).hexdigest()
if o.checkout:C=o.checkout.resolve()
if o.stage4:
 assert not o.baseline and all([o.expected_screen,o.expected_rules,o.expected_host,o.expected_native,o.expected_entry])
 G=o.stage4.resolve();html,meta,out=runpy.run_path(str(G/'assemble-game.py'))['build_sources'](BASE,C,G)
 for k,v in [('screenSHA256',o.expected_screen),('rulesSHA256',o.expected_rules),('hostSHA256',o.expected_host),('nativeSHA256',o.expected_native),('entrySHA256',o.expected_entry)]:assert meta[k]==v,(k,meta[k],v)
 rules=out['rules'];screen=out['screen']
else:
 html,meta,out=runpy.run_path(str(C/'ui/assemble-ui.py'))['build_sources'](BASE,C,C/'ui')
 expected={'screenSHA256':'2c0f778033857a213b95771c6015432c5458473b77d65f5dae780d8fe0bf6f8a','rulesSHA256':'a93153ecd1dfaeeec048f2a91d7c8b82a37f535b30387216c59dfeacb74f3ff5','entrySHA256':'aea443131420daed4d1aa162011468bc0ca17749cb7a9e0800b9f4e1d16fd69c','hostSHA256':'b585f11cef74da3e4767d6585b75e080b21ab044b1d759c24c4efa1500cf92b6','nativeSHA256':'5c7c3a1a6a89bcd8fdcad10f367f4e7b7acbfe255d7c9a1c916e738bdacc699c'}
 assert all(meta[k]==v for k,v in expected.items())
 rules=out['rules'];screen=out['screen']
 if not o.baseline:
  cmd=['node','-e','const fs=require("node:fs"),P=require(process.argv[1]);process.stdout.write(P.applyFreezeSeal(fs.readFileSync(0,"utf8"),fs.readFileSync(process.argv[2],"utf8"))) ',str(D/'r50-freeze-seal-adapter.js'),str(D/'freeze-seal.js')]
  new=subprocess.run(cmd,input=rules,text=True,capture_output=True,check=True).stdout;assert sha(new)=='7537a8f6e987cffa7710d91b419e00c2a67ee67d83ffef019a06b5672eff7de9';html=html.replace(rules,new,1);rules=new
meta={**meta,'actualRulesSHA':sha(rules),'actualEntrySHA':sha(html),'baseline':o.baseline,'finalComposition':bool(o.stage4)}
def replace(a,b):
 global screen
 assert screen.count(a)==1,('probe',a);screen=screen.replace(a,b,1)
s0=screen
replace('const project=overviewCamera(),z=project.z;','const project=overviewCamera(),z=project.z;qaFreezeFrame.lobby=worlds.map(w=>project({x:w.x+w.w/2,y:w.y+w.h/2}));')
replace('const centers=r.floor.map(c=>project(world.cell(c))),cook=project(world.chef),gate=project(world.gate);','const centers=r.floor.map(c=>project(world.cell(c))),cook=project(world.chef),gate=project(world.gate);qaFreezeFrame.slots=centers;')
replace('g.restore();env.frame(draw);','window.qaFreezeState={page,room,state:JSON.parse(JSON.stringify(s))};g.restore();env.frame(draw);')
html=html.replace(s0,screen,1)
fixtures=json.loads((D/'model-results-v2.json').read_text())['fixtureForBrowser']
HOOK=r"""(()=>{
 const C=CanvasRenderingContext2D.prototype,F=C.fillRect,T=C.fillText,main=g=>g.canvas===document.querySelector('canvas');window.qaFreezeFrame={labels:[]};window.qaFreezeState=null;window.qaTouches=[];
 C.fillRect=function(x,y,w,h){if(main(this)&&x===0&&y===0&&w===this.canvas.width&&h===this.canvas.height)qaFreezeFrame={labels:[]};return F.call(this,x,y,w,h)};
 C.fillText=function(txt,x,y,...a){if(main(this)){const m=this.getTransform(),k=360/this.canvas.width,px=(m.a*x+m.c*y+m.e)*k,py=(m.b*x+m.d*y+m.f)*k,w=Math.min(this.measureText(String(txt)).width,a[0]??Infinity)*Math.abs(m.a)*k,cx=px+(this.textAlign==='center'?0:['right','end'].includes(this.textAlign)?-w/2:w/2);qaFreezeFrame.labels.push({t:String(txt),x:cx,y:py});}return T.call(this,txt,x,y,...a)};
 document.addEventListener('pointerup',e=>qaTouches.push({trusted:e.isTrusted,type:e.pointerType}),true);
})()"""
OBS=r"""()=>{const fn=Rules.second;window.qaFreezeReceipts=[];Rules.second=function(s,visual){const before={t:s.t,food:s.rooms[0].food,supply:Rules.energy(s.rooms[0]),marker:s.freezeRuleVersion??null},shots=[],cb=e=>visual?.(e);Object.assign(cb,visual);
 cb.shotResultMeta=(a,e,d)=>{shots.push({kind:a.kind,detail:d});visual?.shotResultMeta?.(a,e,d);};
 const value=fn(s,cb);qaFreezeReceipts.push({before,after:{t:s.t,food:s.rooms[0].food,marker:s.freezeRuleVersion??null,cats:s.cats.map(x=>({kind:x.kind,hp:x.hp,stun:x.stun}))},shots});return value;};}"""
URL='http://stage4-freeze.invalid/play.html';CHROME=ROOT/'R49-browser-test/chrome-headless-shell-linux64/chrome-headless-shell';KEY='kitchen-room-v1'
def run(br,w,h,case):
 ctx=br.new_context(viewport={'width':w,'height':h},device_scale_factor=2,has_touch=True);ctx.route('**/*',lambda r:r.fulfill(status=200,content_type='text/html;charset=utf-8',body=html) if r.request.url==URL else r.abort());ctx.add_init_script(HOOK)
 fixture=None
 if case=='freeze-old':fixture=copy.deepcopy(fixtures['old'])
 elif case=='freeze-new':fixture=copy.deepcopy(fixtures['marked'])
 elif case=='safe':fixture=copy.deepcopy(fixtures['safe6']);fixture.pop('freezeRuleVersion',None) if o.baseline else None
 if fixture is not None:ctx.add_init_script("if(!sessionStorage.getItem('ruleFixture')){sessionStorage.setItem('ruleFixture','1');localStorage.setItem("+json.dumps(KEY)+","+json.dumps(json.dumps(fixture,ensure_ascii=False))+");}")
 pg=ctx.new_page();err=[];pg.on('pageerror',lambda e:err.append(str(e)));result={'case':case,'viewport':[w,h],'controlledInitialOnly':fixture is not None,'seededInitialSHA':sha(json.dumps(fixture,ensure_ascii=False,sort_keys=True)) if fixture else None,'actions':[],'steps':[],'errors':err,'pass':False}
 try:
  pg.goto(URL,wait_until='domcontentloaded');pg.wait_for_function('Object.values(assets).every(v=>v.naturalWidth)',timeout=25000);pg.clock.install();pg.clock.pause_at(pg.evaluate('Date.now()/1000')+.25);pg.evaluate(OBS);pg.clock.run_for(80)
  def tick(ms):pg.clock.run_for(ms)
  def frame():return pg.evaluate('qaFreezeFrame')
  def labels():return frame()['labels']
  def names():return [a['t'] for a in labels()]
  def state():return pg.evaluate('qaFreezeState.state')
  def stored():return pg.evaluate("JSON.parse(localStorage.getItem('kitchen-room-v1'))")
  def tap(x,y,label,ms=40):
   box=pg.locator('canvas').bounding_box();k=box['width']/360;pg.touchscreen.tap(box['x']+x*k,box['y']+y*k);tick(ms);result['actions'].append({'t':label,'logical':[x,y]})
  def click(label,exact=True,ms=40):
   q=[v for v in labels() if v['t']==label or (not exact and label in v['t'])];assert q,('missing actual label',label,names());v=q[-1];tap(v['x'],v['y']-4,label,ms)
  def note(tag,**extra):
   q=state();result['steps'].append({'tag':tag,'t':q['t'],'status':q['status'],'marker':q.get('freezeRuleVersion'),'markerPresent':'freezeRuleVersion' in q,'savedMarkerPresent':bool(stored() is not None and 'freezeRuleVersion' in stored()),'labels':names(),**extra})
  if case=='fresh':
   assert stored() is None;click('开始守灶');click('追香巡灶');click('标准');click('选房入座');assert state()['status']=='seat'
   note('fresh actual committed lobby',savedMarker=stored().get('freezeRuleVersion'))
   if '全览' in names():click('全览')
   q=frame()['lobby'][0];tap(q['x'],q['y'],'real room0')
   for _ in range(80):
    if state()['status']=='live':break
    tick(80)
   q=state();assert q['status']=='live' and q['player']==0;q2=stored();assert q['freezeRuleVersion']==1 and q2['freezeRuleVersion']==1
   note('fresh actual seat has new version');result['newMarkerPersisted']=True
  else:
   assert state()['status']=='live';click('继续守厨房');note('native continue')
   assert pg.evaluate('qaFreezeState.page')=='workshop'
   j=2 if case=='safe' else 3;pt=frame()['slots'][j];tap(pt['x'],pt['y'],'real facility slot'+str(j),ms=40);note('actual effect text')
   text=''.join(names());result['renderedCopy']=text
   if case=='safe':
    assert state()['rooms'][0]['slots'][2]['type']=='safe' and state()['rooms'][0]['slots'][2]['level']==6
    if o.baseline:assert '防盗12' in text.replace(' ','')
    else:
     assert '防盗上限8' in text.replace(' ','') and '6级不增防盗' in text
     assert '防盗12' not in text.replace(' ','')
   else:
    if o.baseline:assert '满供电冰喷命中冻结' in text
    elif case=='freeze-old':assert '旧局' in text and '全投单猫' in text
    else:assert '全房冰喷满供' in text and '每个存活来客' in text
    if '关闭' in names():click('关闭')
    for _ in range(50):
     if state()['t']>=20:break
     tick(40)
    logs=pg.evaluate('qaFreezeReceipts');q=next(x for x in logs if x['after']['t']==20);result['actualRuleReceipt']=q
    assert len(q['shots'])==2 and all(x['detail']['freezeApplied'] and x['detail']['iceLevels']==1 for x in q['shots'])
    assert q['before']['supply']=={'made':3,'need':2,'ice':2} and all(c['hp']==26 and c['stun']==1 for c in q['after']['cats'])
    expectedFood=6 if case=='freeze-new' else 2
    assert q['after']['food']==expectedFood and stored()['rooms'][0]['food']==expectedFood
    assert ('freezeRuleVersion' in stored())==(case=='freeze-new')
    note('actual next beat and raw storage',food=stored()['rooms'][0]['food'])
   result['expectedEffect']=True
  result['trustedTouches']=pg.evaluate('qaTouches.filter(x=>x.trusted&&x.type==="touch").length');assert result['trustedTouches']==len(result['actions'])
  result['pass']=not err
 except Exception as e:
  result.update(error=str(e)[:1400],traceback=traceback.format_exc()[-2200:])
  try:result['lastLabels']=names();result['lastStage']=pg.evaluate('qaFreezeState');result['receipts']=pg.evaluate('qaFreezeReceipts')
  except Exception:pass
 finally:ctx.close()
 return result
log=o.log.resolve();assert log.parent==D and log.suffix=='.jsonl'
with log.open('x',encoding='utf8') as f:
 def emit(q):
  f.write(json.dumps(q,ensure_ascii=False)+'\n');f.flush();print(json.dumps({k:v for k,v in q.items() if k not in ('steps','actions','traceback','lastStage','receipts','actualRuleReceipt','renderedCopy')},ensure_ascii=False)[:1300],flush=True)
 emit({'kind':'source',**meta,'method':'Actual stage3 compose in memory, independent new versioned rules, read-only probes and native touch. Legal initial fixture explicitly controlled, no enemy HP/input state writes after boot.'})
 with sync_playwright() as pw:
  b=pw.chromium.launch(executable_path=str(CHROME),args=['--no-sandbox','--disable-cache','--disable-gpu-shader-disk-cache'])
  try:
   if o.final_representative:
    assert o.stage4 and not o.case
    w=o.width or 390;h=568 if w==320 else 844
    for case in ['freeze-old','freeze-new','safe']:emit(run(b,w,h,case))
   else:
    for w,h in [(320,568),(390,844)]:
     if not o.width or o.width==w:
      for case in ([o.case] if o.case else ['freeze-old','safe'] if o.baseline else ['fresh','freeze-old','freeze-new','safe']):emit(run(b,w,h,case))
  finally:b.close()
