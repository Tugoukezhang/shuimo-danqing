"""Exact Stage3 actual H5 economy / daily / quick partner checks.
Native touch, real rule history. Controlled calendar only for daily selection.
No media outputs, no state injection."""
from pathlib import Path
import argparse,hashlib,runpy,json,traceback,datetime,re
from playwright.sync_api import sync_playwright
P=argparse.ArgumentParser();P.add_argument('--log',type=Path,required=True)
P.add_argument('--width',type=int,choices=[320,390]);P.add_argument('--case',choices=['finance','daily','partner','taste'])
P.add_argument('--game',type=Path,required=True);P.add_argument('--checkout',type=Path,required=True)
P.add_argument('--entry-sha',required=True);P.add_argument('--screen-sha',required=True);P.add_argument('--rules-sha',required=True)
P.add_argument('--host-sha');P.add_argument('--native-sha');A=P.parse_args()
here=Path(__file__).resolve().parent;root=here.parents[2];base=root/'R50-restored-clean';checkout=A.checkout.resolve();game=A.game.resolve()
html,meta,parts=runpy.run_path(str(game/'assemble-game.py'))['build_sources'](base,checkout,game)
sha=lambda x:hashlib.sha256(x.encode() if isinstance(x,str) else x).hexdigest()
for key,expected in [('entry',A.entry_sha),('screen',A.screen_sha),('rules',A.rules_sha),('host',A.host_sha),('native',A.native_sha)]:
 digest=sha(html if key=='entry' else parts[key]);assert meta[key+'SHA256']==digest and (expected is None or digest==expected),(key,digest,expected)
assert meta.get('savedMedia') is False and meta.get('embeddedMediaChecked')==45
# Only an actual remembered Stage3 legal-history snapshot, restored in-memory
# for old-format marker proof; never used to seed/write this fresh browser.
oldraw=next(z['state'] for d in map(json.loads,(here/'baseline.jsonl').read_text().splitlines()) if d.get('case')=='finance' for z in d['steps'] if z['tag']=='actual borrow +30/debt30')
assert 'freezeRuleVersion' not in oldraw
html=html.encode();URL='http://r50-economy-combined.invalid/play.html';chrome=root/'R49-browser-test/chrome-headless-shell-linux64/chrome-headless-shell'
HOOK=(root/'kitchen-next-20261203/qa-natural/recovered-natural.py').read_text().split('HOOK=r"""',1)[1].split('"""',1)[0]
def run(br,w,h,case):
 ctx=br.new_context(viewport={'width':w,'height':h},device_scale_factor=2,has_touch=True,timezone_id='UTC');ctx.add_init_script(HOOK)
 ctx.route('**/*',lambda r:r.fulfill(status=200,content_type='text/html;charset=utf-8',body=html) if r.request.url==URL else r.abort())
 p=ctx.new_page();err=[];p.on('pageerror',lambda e:err.append(str(e)));o={'viewport':[w,h],'case':case,'steps':[],'touches':0,'trustedTouches':0,'freshNoInjection':True}
 try:
  def raw():return p.evaluate("localStorage.getItem('kitchen-room-v1')")
  def state():return json.loads(raw()) if raw() else None
  def frame():return p.evaluate('({labels:naturalFrame.labels,targets:naturalFrame.targets})')
  def names():return [v['t'] for v in frame()['labels']]
  def tap(x,y,advance=45):
   p.touchscreen.tap(x,y);o['touches']+=1
   if advance:p.clock.run_for(advance)
  def center(q,advance=45):tap(q['x']+q['w']/2,q['y']+q['h']/2,advance)
  def click(label,exact=True,top=None,disabled=False):
   fr=frame();ls=[q for q in fr['labels'] if (q['t']==label if exact else label in q['t']) and (top is None or q['y']<top)]
   assert ls,('label absent',label,names());q=ls[-1];x=q['x']+q['w']/2;y=q['y']-q['h']*.35
   ts=[r for r in fr['targets'] if r['x']<=x<r['x']+r['w'] and r['y']<=y<r['y']+r['h']]
   if disabled:
    tap(x,y,16);return bool(ts)
   assert ts,('label target absent',label,q,fr['targets']);center(min(ts,key=lambda r:r['w']*r['h']))
  def snap(tag,extra={}):
   s=state();o['steps'].append({'tag':tag,'state':s,'rawSHA':sha(raw()) if raw() else None,'labels':names(),**extra})
  def tick(ms):
   while ms:
    a=min(ms,180);p.clock.fast_forward(a);ms-=a
  def seat():
   rs=[r for r in frame()['targets'] if not r['custom'] and r['w']>60 and r['h']>70];assert len(rs)==4,rs
   center(rs[3])
   for _ in range(100):
    if state()['status']=='live':break
    tick(100)
   tick(70);assert state()['status']=='live' and state()['player']==3
  def wallet():return state()['rooms'][state()['player']]['food']
  def finance():
   click(str(wallet()),top=70)
  def farm_until(predicate,maxsteps=110):
   for _ in range(maxsteps):
    if predicate(state()):return
    assert state()['status']=='live'
    tick(1000)
   assert False,('timeout',state())
  def quote(j,k):
   s=state();return p.evaluate('([r,j,k])=>Rules.constructionCost(r,j,k,1)',[s['rooms'][3],j,k])
  def buy(j,k):
   s=state();cost=quote(j,k);assert wallet()>=cost
   tiles=[q for q in frame()['targets'] if q['custom']];assert len(tiles)==len(s['rooms'][3]['slots'])
   center(tiles[j]);name=p.evaluate('k=>Rules.devices[k].name',k)
   if name not in names():
    group=p.evaluate('k=>Object.keys(Rules.categories).find(x=>Rules.categories[x].includes(k))',k)
    click(next(x for x in names() if '分类 ·' in x));click(group)
    for _ in range(9):
     if name in names():break
     click(next(x for x in names() if '下一页' in x))
   before=state();click(name);assert state()==before
   click('建造 '+str(cost));assert state()['rooms'][3]['slots'][j]['type']==k
   return cost
  # Exact controlled calendar, never overwrite or inject a user save.
  if case=='daily':
   p.clock.install(time=datetime.datetime(2026,12,4,12,0,tzinfo=datetime.timezone.utc));o['calendarFixture']='2026-12-04 UTC (daily 2/11/19)'
  p.goto(URL,wait_until='domcontentloaded');p.wait_for_function('Object.values(assets).every(v=>v.naturalWidth)',timeout=25000)
  if case!='daily':p.clock.install()
  p.clock.pause_at(p.evaluate('Date.now()/1000')+.2);p.clock.run_for(100)
  assert raw() is None
  oldRestored=p.evaluate("s=>({hasMarker:Object.prototype.hasOwnProperty.call(Rules.restore(s),'freezeRuleVersion')})",oldraw)
  assert oldRestored['hasMarker'] is False and raw() is None
  o['oldStage3ModelRestoreRetainsAbsentMarker']=True
  if case=='finance':
   click('开始守灶');click('新手');click('选房入座');seat();assert wallet()==50 and state().get('freezeRuleVersion')==1
   finance();snap('initial borrow quote');assert '可借30粮 · 还清再借' in names(),names();a=wallet();click('借用 30 食材');assert wallet()==a+30 and state()['debt']==30;snap('actual borrow +30/debt30')
   finance();a=wallet();click('归还 30 食材');assert wallet()==a-30 and state()['debt']==0;snap('actual full repay no interest')
   finance();click('借用 30 食材');assert state()['debt']==30
   j=p.evaluate('r=>r.floor.findIndex((_,j)=>Rules.nearDoor(r,j))',state()['rooms'][3]);buy(j,'spray')
   free=next(i for i,x in enumerate(state()['rooms'][3]['slots']) if x is None);buy(free,'spray')
   click(str(state()['rooms'][3]['hp'])+'/65',top=70);price=p.evaluate('r=>Rules.stoveCost(r)',state()['rooms'][3]);click('灶台升级 '+str(price))
   assert state()['debt']==30 and wallet()<30
   finance();snap('insufficient repay shown',{'shortfall':30-wallet()})
   assert '应还30粮 · 缺'+str(30-wallet())+'粮' in names(),names()
   before=state();o['blockedLabelHadTarget']=click('归还 30 食材',disabled=True);after=state()
   assert after['debt']==before['debt'] and after['rooms'][3]['slots']==before['rooms'][3]['slots']
   if after['t']==before['t']:assert after['rooms'][3]['food']==before['rooms'][3]['food']
   snap('actual disabled repay no debit')
   # Leave drawer via the actual visible close control, then wait for income.
   close=next((x for x in names() if x=='关闭'),None)
   if close:click(close)
   farm_until(lambda s:s['rooms'][3]['food']>=30,18)
   if '归还 30 食材' not in names():finance()
   a=wallet();click('归还 30 食材');assert state()['debt']==0 and wallet()==a-30;snap('repay once affordable')
  elif case=='daily':
   assert p.evaluate('Rules.localDay()')==20261204 and p.evaluate('Rules.dailyOptions(Rules.localDay())')==[2,11,19]
   click('章节手记');click('厨房备战');snap('actual fixed calendar cards before select')
   if True:
    assert any('首暖汤需1灵' in x and '不扣灵力' in x for x in names()),names()
    assert any('6秒耗3回4' in x for x in names()),names()
    for d,needle in [(2,'保20'),(6,'最多8')]:
     p.clock.set_system_time(datetime.datetime(2026,12,d,12,0,tzinfo=datetime.timezone.utc));p.clock.run_for(34)
     assert any(needle in x for x in names()),(d,names());snap('actual calendar alternate card '+str(d))
    p.clock.set_system_time(datetime.datetime(2026,12,4,12,0,tzinfo=datetime.timezone.utc));p.clock.run_for(34)
    assert p.evaluate('Rules.localDay()')==20261204
   click('回甘');assert state()['pantry']['daily']['id']==2
   before=raw();click('借温汤台',disabled=True);assert raw()==before;snap('selected daily locked')
   click('返回章节');click('窗台开灶');seat();assert state()['chapterRun']['perk']==2 and state().get('freezeRuleVersion')==1
   farm_until(lambda s:s['rooms'][3]['hp']<65,60)
   s=state();assert s['guardian']['charges']>0 and not s['chapterRun'].get('teaUsed')
   click(str(s['rooms'][3]['hp'])+'/65',top=70);label=next(x for x in names() if x.startswith('暖汤 ·'))
   snap('first free heal displayed quote',{'actualLabel':label,'actualCharges':s['guardian']['charges']})
   click(label);v=state();assert v['chapterRun']['teaUsed'] and v['guardian']['charges']==s['guardian']['charges'] and v['rooms'][3]['hp']>s['rooms'][3]['hp']
   snap('actual first free heal no deducted charge')
   assert label=='暖汤 · 0灵'
   farm_until(lambda s:s['rooms'][3]['hp']<65,20)
   s=state();click(str(s['rooms'][3]['hp'])+'/65',top=70);label=next(x for x in names() if x.startswith('暖汤 ·'))
   assert label=='暖汤 · 1灵';click(label);v=state();assert v['guardian']['charges']==s['guardian']['charges']-1 and v['rooms'][3]['hp']>s['rooms'][3]['hp'];snap('actual second warm soup costs one')
  elif case=='taste':
   click('猫咪夜访');click('十二回合');click('下页');click('尝汤猫')
   snap('actual taste skill priced picker note')
   assert '耗1份' in ''.join(names()) and '最多回3' in ''.join(names()),names()
   click('开始夜访');a=state()['raid'];assert a['kind']=='尝汤猫' and a['hp']==5
   click('舀汤或疗伤');a=state()['raid'];assert a['food']==1 and a['t']==1 and a['cooldown']==2
   assert '技能冷却 2步' in names()
   snap('actual first skill takes one snack')
   for _ in range(8):
    a=state()['raid']
    if a['hp']<5 and not a['cooldown']:break
    if a['hp']==5 and p.evaluate('a=>Rules.raidSprayIn(a)',a)==1:click('拍击门闩' if a['door'] else '偷取点心')
    else:click('贴墙躲藏')
   a=state()['raid'];assert a['food']>0 and a['hp']<5 and not a['cooldown']
   imminent=p.evaluate('a=>Rules.raidSprayIn(a)',a)==1
   click('舀汤或疗伤');b=state()['raid'];assert b['t']==a['t']+1 and b['food']==a['food']-1 and b['hp']==min(5,a['hp']+3)-(2 if imminent else 0)
   snap('actual taste skill consumes one snack; same-step spray applied',{'beforeRaid':a,'imminent':imminent})
  else:
   click('猫咪夜访');click('十二回合');partner='拆闩' if w==320 else '照料';click(partner+'搭档');snap('partner selection actual visible copy')
   click('开始夜访');a=state()['raid'];assert a['partner']==partner and a['kind']=='橘猫' and state().get('freezeRuleVersion')==1
   if partner=='照料':
    before=raw();label=next(x for x in names() if ('搭档' in x and ('照料' in x or '体力已满' in x)))
    snap('full-HP care disabled shown',{'label':label})
    assert '体力已满' in label
    click(label,disabled=True);assert raw()==before
    while state()['raid']['hp']==5:
     click('拍击门闩' if state()['raid']['door'] else '偷取点心')
   while p.evaluate('a=>Rules.raidSprayIn(a)',state()['raid'])>1:click('贴墙躲藏')
   a=state()['raid'];assert a['result']=='live' and p.evaluate('a=>Rules.raidSprayIn(a)',a)==1
   label=next(x for x in names() if ('搭档' in x and ('照料' in x or '拆闩' in x)))
   snap('one more step spray partner actual quote',{'label':label})
   assert '占1步' in label and '不耗点心' in label and not any('侧跳' in x for x in names()) and any('搭档不挡水' in x for x in names()),names()
   click(label);b=state()['raid'];assert b['t']==a['t']+1 and b['partnerUsed'] and b['food']==a['food'] and b['hitTurn']==b['t']
   assert b['door']==max(0,a['door']-2) if partner=='拆闩' else b['hp']==min(5,a['hp']+2)-2
   if partner=='拆闩':assert b['hp']==a['hp']-2
   snap('actual partner uses one step and same-step spray',{'beforeRaid':a})
   before=raw();label=next(x for x in names() if '搭档已行动' in x);click(label,disabled=True);assert raw()==before;snap('used partner locked, no second step')
  o['trustedTouches']=p.evaluate('naturalTouches.filter(v=>v.trusted&&v.type==="touch").length');assert o['trustedTouches']==o['touches'] and not err
  o['passed']=True
 except Exception as e:
  o.update(passed=False,error=str(e)[:1400],traceback=traceback.format_exc()[-2000:])
  try:o['lastLabels']=names();o['lastState']=state();o['trustedTouches']=p.evaluate('naturalTouches.filter(v=>v.trusted&&v.type==="touch").length')
  except Exception:pass
 finally:o['pageErrors']=err;ctx.close()
 return o
with A.log.open('x',encoding='utf8') as f:
 def emit(v):
  f.write(json.dumps(v,ensure_ascii=False)+'\n');f.flush();print(json.dumps({k:x for k,x in v.items() if k not in ['steps','lastState','traceback']},ensure_ascii=False)[:2000],flush=True)
 emit({'kind':'metadata','assembly':meta,'actualEntrySHA':sha(html),'method':'Exact Stage4 build_sources output, five source hashes and media parity; fresh real native touchscreen, legal calendar fixture only; separately labeled old raw pure restore marker check. Virtual rule time not performance.'})
 with sync_playwright() as pw:
  br=pw.chromium.launch(executable_path=str(chrome),args=['--no-sandbox','--disable-gpu-shader-disk-cache','--disable-cache','--disk-cache-size=1','--media-cache-size=1'])
  try:
   for w,h in [(320,568),(390,844)]:
    if A.width and w!=A.width:continue
    for case in ([A.case] if A.case else (['finance'] if w==320 else ['daily','partner'])):
     if A.case and case!=A.case:continue
     emit(run(br,w,h,case))
  finally:br.close()
