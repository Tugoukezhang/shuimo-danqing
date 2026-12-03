"""Legal-save actual title/chapters/seat/commerce/terminal touch QA. Pure observations
of Canvas text and targets; no screenshot/pixel/media output, no direct rule mutation."""
from pathlib import Path
import argparse,runpy,re,hashlib,json,traceback,subprocess
from playwright.sync_api import sync_playwright
P=argparse.ArgumentParser();P.add_argument('--candidate',action='store_true');P.add_argument('--width',type=int,choices=(320,390));P.add_argument('--case',choices=('entry','wait','deadline','self'));P.add_argument('--log',type=Path,required=True);A=P.parse_args()
D=Path(__file__).resolve().parent;ROOT=D.parents[2];C=ROOT/'kitchen-next-20261203/restore-git-ui-8f2ad82';R=ROOT/'R50-restored-clean'
sha=lambda x:hashlib.sha256(x if isinstance(x,bytes) else x.encode()).hexdigest()
html,meta,sources=runpy.run_path(str(C/'ui/assemble-ui.py'))['build_sources'](R,C,C/'ui')
assert (meta['screenSHA256'],meta['rulesSHA256'],meta['entrySHA256'])==('2c0f778033857a213b95771c6015432c5458473b77d65f5dae780d8fe0bf6f8a','a93153ecd1dfaeeec048f2a91d7c8b82a37f535b30387216c59dfeacb74f3ff5','aea443131420daed4d1aa162011468bc0ca17749cb7a9e0800b9f4e1d16fd69c')
old=sources['screen'];src=runpy.run_path(str(D/'r50-chapter-bridge.py'))['adapt_screen'](old,(D/'chapter-presenter.js').read_text()) if A.candidate else old
entry=sha(html.replace(old,src,1));mark='g.restore();env.frame(draw);';assert src.count(mark)==1
probe=src.replace(mark,"window.qaChapter={page,room,sceneTop,sceneBottom,viewH,drawer:sceneDrawer?{kind:sceneDrawer.kind,slot:sceneDrawer.slot}:null,foyer:s.foyer?{owners:s.foyer.owners,at:s.foyer.player.at,next:s.foyer.player.next,goal:s.foyer.player.goal}:null,t:s.t,status:s.status};"+mark,1)
html=html.replace(old,probe,1)
# Reuse original neutral native touch observer, no source/pixel writes.
natural=(ROOT/'kitchen-next-20261203/ui-stage3/full-natural-ui.py').read_text();HOOK=natural.split('HOOK=r"""',1)[1].split('"""',1)[0]
model=json.loads((D/'chapter-baseline-model.json').read_text());fs=model['selectedFixtures'];URL='http://stage4-chapter.invalid/play.html';chrome=ROOT/'R49-browser-test/chrome-headless-shell-linux64/chrome-headless-shell'
def run(br,w,kind):
 h=568 if w==320 else 844
 initial=fs['firstWin'] if kind=='entry' else fs['minWait']['before'] if kind=='wait' else fs['deadline']['before']
 if kind=='self':initial=fs['selfFail']['terminal'];raise ValueError('self terminal only; no supported prior fixture')
 raw0=json.dumps(initial,ensure_ascii=False,separators=(',',':'))
 p=br.new_page(viewport={'width':w,'height':h},device_scale_factor=2,has_touch=True)
 p.route('**/*',lambda r:r.fulfill(status=200,content_type='text/html;charset=utf-8',body=html) if r.request.url==URL else r.abort())
 p.add_init_script("localStorage.setItem('kitchen-room-v1',"+json.dumps(raw0)+");"+HOOK);out={'kind':'case','variant':'candidate' if A.candidate else 'baseline','viewport':[w,h],'case':kind,'fixtureSHA':sha(raw0),'actions':[],'snaps':[],'success':False};err=[];p.on('pageerror',lambda e:err.append(str(e)))
 try:
  p.goto(URL,wait_until='load');p.wait_for_function('Object.values(assets).every(v=>v.naturalWidth)');p.clock.install();p.clock.pause_at(p.evaluate('Date.now()/1000')+.25);p.clock.run_for(100)
  def raw():return p.evaluate("localStorage.getItem('kitchen-room-v1')")
  def state():return json.loads(raw())
  def frame():return p.evaluate('({labels:naturalFrame.labels,targets:naturalFrame.targets,ui:qaChapter})')
  def names():return [q['t'] for q in frame()['labels']]
  def query(expr,arg=None):return p.evaluate('(a)=>{const s=JSON.parse(localStorage.getItem("kitchen-room-v1"));'+expr+'}',arg)
  def tick(ms):
   while ms>0:
    x=min(ms,220);p.clock.fast_forward(x);ms-=x
  def tap(x,y,label):
   p.touchscreen.tap(x,y);out['actions'].append({'label':label,'xy':[x,y],'t':state()['t']});p.clock.run_for(50)
  def center(q,label):tap(q['x']+q['w']/2,q['y']+q['h']/2,label)
  def click(t,exact=True):
   f=frame();ls=[q for q in f['labels'] if (q['t']==t if exact else t in q['t'])];assert ls,(t,names());q=ls[-1];x=q['x']+q['w']/2;y=q['y']-q['h']*.36
   ts=[v for v in f['targets'] if v['x']<=x<v['x']+v['w'] and v['y']<=y<v['y']+v['h']];assert ts,('no target',t,q,f['targets']);center(min(ts,key=lambda v:v['w']*v['h']),t)
  def snap(tag):
   s=state();f=frame();r=s['rooms'][max(0,s['player'])];d=s.get('chapterRun');v=query('return s.chapterRun&&s.player>=0?Rules.missionValue(s):null');
   out['snaps'].append({'tag':tag,'t':s['t'],'status':s['status'],'player':s['player'],'chapter':d,'value':v,'food':r['food'],'hp':r['hp'],'door':r['door'],'wins':s.get('chapterWins',[]),'record':s['record'],'points':s.get('pantry',{}).get('points',0),'rawSHA':sha(raw()),'ui':f['ui'],'labels':f['labels'],'targets':f['targets']});return s
  def tile(j):
   ts=[x for x in frame()['targets'] if x['custom']];assert len(ts)==len(state()['rooms'][state()['player']]['slots']),(len(ts),names());center(ts[j],f'tile{j}')
  def buy(j,k):
   s=state();i=s['player'];r=s['rooms'][i];price=query('return Rules.constructionCost(s.rooms[s.player],a[0],a[1],1)',[j,k]);assert not r['slots'][j] and r['food']>=price
   tile(j);name=query('return Rules.devices[a].name',k)
   if name not in names():
    group=query('return Object.keys(Rules.categories).find(k=>Rules.categories[k].includes(a))',k)
    if not any('分类 · '+group in x for x in names()):click('分类 ·',False);click(group)
    for _ in range(9):
     if name in names():break
     click('下一页',False)
   assert name in names(),(name,names());click(name);s1=state()
   if not s1['rooms'][i]['slots'][j]:click('建造 '+str(price));s1=state()
   a=s1['rooms'][i]['slots'][j];assert a and a['type']==k,(a,names());out['actions'].append({'label':'actual build '+k,'price':price,'walletBefore':r['food'],'walletAfter':s1['rooms'][i]['food'],'t':s1['t']})
   if s1['t']==s['t']:assert r['food']-s1['rooms'][i]['food']==price
  def until_t(target):
   for _ in range(400):
    if state()['t']>=target or state()['status']!='live':return
    tick(220)
   raise AssertionError(('time did not reach',target,state()['t']))
  if kind=='entry':
   snap('title previous legal chapter1 win');click('章节手记');snap('actual chapter book');click('香草收成');assert state()['chapterRun']['id']==1 and state()['status']=='seat';snap('actual chapter2 selected');
   if '全览' in names():click('全览')
   f=frame();rooms=[q for q in f['targets'] if not q['custom'] and q['w']>50 and q['h']>60];assert len(rooms)==4,rooms
   nearest=query('const m=Rules.mapLayout(s.map,2);return [0,1,2,3].sort((a,b)=>m.distance(0,3+a)-m.distance(0,3+b))[0]');center(rooms[nearest],'actual nearest room')
   for _ in range(120):
    if state()['status']=='live':break
    tick(100)
   assert state()['status']=='live';p.clock.run_for(100);snap('actual seat chapter2');i=state()['player'];near=query('return s.rooms[s.player].floor.findIndex((_,j)=>Rules.nearDoor(s.rooms[s.player],j))');assert near>=0
   garden=next(j for j,v in enumerate(state()['rooms'][i]['slots']) if not v and j!=near);buy(garden,'garden');buy(near,'spray');snap('actual objective crop and first defense purchase');
   until_t(25);s=snap('actual first crop25 at 25sec');assert s['status']=='live' and query('return Rules.missionValue(s)')>=25 and s['t']<40
   until_t(33);snap('active enemy before minimum');until_t(39);s=snap('39sec before minimum');assert s['status']=='live';until_t(40)
  else:
   click('继续守厨房');s=snap('actual saved chapter resume');assert s['status']=='live' and s['chapterRun']['id']==1
   until_t(40 if kind=='wait' else 120)
  s=state();assert s['status']==('lost' if kind=='deadline' else 'won') and s['t']==(120 if kind=='deadline' else 40);assert s['credited'];tick(1300);terminal=snap('actual terminal card');terminalRaw=raw();tick(500);assert raw()==terminalRaw
  if kind=='deadline':assert terminal['rooms'][terminal['player']]['hp']>0 and query('return Rules.missionValue(s)')<25
  click('返回章节手记');s=snap('actual chapter book return');assert len(s.get('chapterWins',[]))==(1 if kind=='deadline' else 2);assert s['status']=='seat'
  out['nativeTouches']=p.evaluate('naturalTouches');assert all(v['trusted'] and v['type']=='touch' for v in out['nativeTouches']);assert len(out['nativeTouches'])==sum('xy'in a for a in out['actions']);out['success']=not err
 except Exception as e:
  out['error']=str(e)[:1800];out['traceback']=traceback.format_exc()[-1600:]
  try:out['lastFrame']=frame();out['lastState']=state()
  except Exception:pass
 finally:out['errors']=err;p.close()
 return out
assert A.log.resolve().parent==D and A.log.suffix=='.jsonl'
with A.log.open('x',encoding='utf8') as f:
 def emit(v):f.write(json.dumps(v,ensure_ascii=False)+'\n');f.flush()
 emit({'kind':'source','lock':meta,'actualScreen':sha(src),'actualEntry':entry,'probeSHA':sha(probe+HOOK),'fixtureModelSHA':sha((D/'chapter-baseline-model.json').read_bytes())})
 with sync_playwright() as pw:
  br=pw.chromium.launch(executable_path=str(chrome),args=['--no-sandbox','--disable-dev-shm-usage','--disk-cache-size=1','--media-cache-size=1'])
  try:
   for w in ([A.width] if A.width else [320,390]):
    for kind in ([A.case] if A.case else ['wait','deadline','entry']):
     q=run(br,w,kind);emit(q);print(w,kind,q['success'],q.get('error',''),flush=True)
  finally:br.close()
