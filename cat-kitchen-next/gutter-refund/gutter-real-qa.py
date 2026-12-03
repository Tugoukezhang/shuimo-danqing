"""Gutter single-mechanism paired real H5 QA; existing lawful natural initial log.
Run from the same authorized local QA workspace as stage11-combined-regression.py.
First run its natural phase to create the legal t0 fixture; do not copy private raw logs.
The V2 route uses exact tested source and optional existing local V1 model proof.
"""
from pathlib import Path
import hashlib,json,runpy,re,subprocess,traceback,sys
from playwright.sync_api import sync_playwright
sys.dont_write_bytecode=True
C=Path('stage11-regression-check').resolve();B=Path('R50-restored-clean').resolve();D=C/'gutter-refund'
sha=lambda s:hashlib.sha256(s.encode() if isinstance(s,str) else s).hexdigest()
html,meta,parts=runpy.run_path(str(C/'stage11/assemble-stage11.py'))['build_sources'](B,C,C/'stage11')
assert meta['entrySHA256']=='c1a15e78fb9e081478c8b34f79f60a550dc1bfc78d5302aef8165d0c3a988d76'
a=runpy.run_path(str(D/'gutter-adapter-v2.py'))
rr=a['adapt_rules'](parts['rules'],(D/'gutter-receipt.js').read_text());ss=a['adapt_screen'](parts['screen'],(D/'gutter-view-v2.js').read_text())
for v in (rr,ss):subprocess.run(['node','--check'],input=v,text=True,capture_output=True,check=True)
entry=html.replace(parts['rules'],rr,1).replace(parts['screen'],ss,1)
assert len(re.findall(r'data:[^;,\s"\']+;base64,[A-Za-z0-9+/=]+',html))==45
assert re.findall(r'data:[^;,\s"\']+;base64,[A-Za-z0-9+/=]+',html)==re.findall(r'data:[^;,\s"\']+;base64,[A-Za-z0-9+/=]+',entry)
print('COMPOSE',sha(rr),sha(ss),sha(entry),flush=True)
natural=list(map(json.loads,(C/'release/stage11-natural-check.jsonl').read_text().splitlines()))
init=natural[1]['steps'][1]['state'];assert init['t']==0 and init['player']==3 and init['rooms'][3]['slots'][5]['type']=='spray'
script=re.findall(r'<script(?:\s[^>]*)?>(.*?)</script>',html,re.S)[0]
vm="const fs=require('fs'),vm=require('vm');vm.runInNewContext(fs.readFileSync(0,'utf8'),{console});"
def model(r,code):
 return json.loads(subprocess.check_output(['node','-e',vm],input=script+'\n'+r+'\nconst INIT='+json.dumps(init,ensure_ascii=False)+';\n'+code,text=True))
# Pair whole legal history including miss and no-device controls, observer failure.
unit=r'''
const s=Rules.restore(INIT);if(OLD)delete s.freezeRuleVersion;
if(GUTTER&&!Rules.build(s,s.player,0,'gutter'))throw Error('legal build failed');
const raw=[],records=[],shots=[];
const cb=e=>{if(e.room===s.player&&e.miss)shots.push({t:s.t,kind:e.actor?.kind,water:e.water});};
cb.actorMeta=true;cb.gutterResultMeta=(d,e)=>{records.push({d,event:{room:e.room,miss:e.miss,water:e.water},frozen:Object.isFrozen(d)&&Object.isFrozen(d.sources)&&d.sources.every(Object.isFrozen)});throw Error('observer fault')};
for(let i=0;i<120&&s.status==='live';i++){Rules.second(s,cb);raw.push(JSON.stringify(s));}
console.log(JSON.stringify({raw,records,shots}));
'''
# Reuse numeric model proof only if present and the rule bytes are identical.
# Otherwise execute the original exact baseline/candidate model pairing.
prior_path=D/'gutter-real-check.jsonl'
if prior_path.exists():
 prior=json.loads(prior_path.read_text().splitlines()[0]);assert prior['rulesSHA']==sha(rr)
 model_results=prior['model'];assert sum(v['paired'] for v in model_results)==231 and sum(v['receipts'] for v in model_results)==10
else:
 model_results=[]
 for old,gutter in [(False,True),(True,True),(False,False)]:
  code='const OLD='+str(old).lower()+',GUTTER='+str(gutter).lower()+';\n'+unit
  x=model(parts['rules'],code);y=model(rr,code)
  assert x['raw']==y['raw'] and x['shots']==y['shots'] and bool(y['records'])==gutter
  assert all(z['frozen'] and z['d']['after']-z['d']['before']==z['d']['amount']+z['d']['perkBonus'] and z['d']['sources']==[{'slot':0,'level':1,'amount':2}] for z in y['records'])
  model_results.append({'legacy':old,'gutter':gutter,'paired':len(x['raw']),'receipts':len(y['records']),'first':y['records'][:1]})
# Independent presentation-only negative check: source identity replacement
# of same level and a crowded floor must never inherit a refund note.
viewtest=r"""
const actual={type:'gutter',level:1},r={slots:[actual]},d={t:63,room:3,targetRoom:3,kind:'gutter',miss:true,water:true,amount:2,sources:[{slot:0,level:1,amount:2}]},event={miss:true};
const v=KitchenGutterRefundView.create();v.receive(d,event,[{shotEvent:event,ice:false,miss:true,room:3,at:175,duration:170}],r);
const obs=[{id:'device:0',rect:[90,252,64,64]}],bb=[0,60,360,418],occ=[obs[0].rect],m=()=>38;
const pass=!!v.find(63,360,3,r,obs,occ,bb,m);
const crowded=v.find(63,360,3,r,obs,[[0,0,360,640]],bb,m)===null;
r.slots[0]={type:'gutter',level:1};const replaced=v.find(63,360,3,r,obs,occ,bb,m)===null;
v.clear();const cleared=v.find(63,360,3,r,obs,occ,bb,m)===null;
console.log(JSON.stringify({pass,crowded,replaced,cleared}));
"""
view_result=json.loads(subprocess.check_output(['node','-e',vm],input=(D/'gutter-view-v2.js').read_text()+'\n'+viewtest,text=True))
assert all(view_result.values());print('VIEW_NEGATIVE',view_result,flush=True)
print('MODEL',model_results,flush=True)
# Both sizes use previously observed novice t0, replay no changes to t61.
fixture=model(parts['rules'],r"""const s=Rules.restore(INIT);for(let i=0;i<61;i++)Rules.second(s);console.log(JSON.stringify(s));""")
assert fixture['t']==61 and fixture['status']=='live' and fixture['rooms'][3]['slots'][0] is None
print('FIXTURE',sha(json.dumps(fixture,ensure_ascii=False,separators=(',',':'))),fixture['rooms'][3]['food'],flush=True)
natural_source=(C/'release/full-natural-release.py').read_text()
HOOK=natural_source.split('HOOK=r"""',1)[1].split('"""',1)[0]+'''
window.qaFlow={shots:[],rule:[],frame:{flows:[],cue:null}};
'''
def one(s,a,b):
 assert s.count(a)==1,(a[:100],s.count(a));return s.replace(a,b,1)
def instrument(candidate):
 s=ss if candidate else parts['screen'];r=rr if candidate else parts['rules'];h=entry if candidate else html
 # Read actual source event; no change to rule arithmetic.
 if not candidate:
  a="if(miss&&waterLevels)r.food+=2*levels(r,'gutter')+(s.chapterRun?.perk===23&&c.room===s.player?3:0);"
  b="""if(miss&&waterLevels){const qaBefore=r.food; r.food+=2*levels(r,'gutter')+(s.chapterRun?.perk===23&&c.room===s.player?3:0);
 if(levels(r,'gutter')>0)qaFlow.rule.push({t:s.t,room:c.room,targetRoom:c.room,kind:'gutter',actorKind:c.kind,miss:true,water:true,paidFood:0,before:qaBefore,after:r.food,amount:2*levels(r,'gutter'),perkBonus:s.chapterRun?.perk===23&&c.room===s.player?3:0,sources:r.slots.flatMap((v,slot)=>v?.type==='gutter'?[{slot,level:v.level,amount:2*v.level}]:[])});}"""
  h=h.replace(r,one(r,a,b),1)
 p=s
 p=one(p,'guardianExtras.beginFrame(defenseClock.now());','guardianExtras.beginFrame(defenseClock.now());qaFlow.frame={flows:[],cue:null};')
 p=one(p,'while(flights.length>32)flights.shift();','''while(flights.length>32)flights.shift();
 qaFlow.shots.push({t:s.t,room:event.room,kind:event.actor?.kind,miss:event.miss,water:event.water,due:Math.max(-1,...flights.filter(f=>f.shotEvent===event&&!f.ice&&f.miss).map(f=>f.at+f.duration))});''')
 if candidate:
  p=one(p,'genShot.gutterResultMeta=(detail,event)=>gutterRefund11.receive(detail,event,flights,s.rooms[detail.room]);','genShot.gutterResultMeta=(detail,event)=>{qaFlow.rule.push(detail);gutterRefund11.receive(detail,event,flights,s.rooms[detail.room]);};')
  p=one(p,"if(cue){\n    const [cx,cy,cw,ch]=cue.rect;panel(cx,cy,cw,ch,'#3d5143',3);","if(cue){qaFlow.frame.cue={...cue,occupied:occupied.map(v=>v.slice())};\n    const [cx,cy,cw,ch]=cue.rect;panel(cx,cy,cw,ch,'#3d5143',3);")
 p=one(p,'productionFlowMark(detail.kind,mark.x,mark.y,size,detail.age,!!detail.shortage);','qaFlow.frame.flows.push({kind:detail.kind,x:mark.x,y:mark.y,size,age:detail.age});productionFlowMark(detail.kind,mark.x,mark.y,size,detail.age,!!detail.shortage);')
 p=one(p,'g.restore();env.frame(draw);','qaFlow.frame.ui={page,room,t:s.t,active:defenseClock.now(),paused:scenePaused,sceneTop,sceneBottom,targets:buttons.map(b=>({x:b.x,y:b.y+pageOffset,w:b.w,h:b.h,custom:!!b.hit}))};g.restore();env.frame(draw);')
 return h.replace(s,p,1)
URL='http://gutter-recovery.invalid/play.html'
chrome=Path('R49-browser-test/chrome-headless-shell-linux64/chrome-headless-shell').resolve()
def run(br,w,candidate):
 h=568 if w==320 else 844;ctx=br.new_context(viewport={'width':w,'height':h},device_scale_factor=2,has_touch=True)
 ctx.add_init_script(HOOK)
 ctx.add_init_script("if(localStorage.getItem('kitchen-room-v1')===null)localStorage.setItem('kitchen-room-v1',"+json.dumps(json.dumps(fixture,ensure_ascii=False,separators=(',',':')))+");")
 probe=instrument(candidate)
 ctx.route('**/*',lambda q:q.fulfill(status=200,content_type='text/html;charset=utf-8',body=probe) if q.request.url==URL else q.abort())
 p=ctx.new_page();err=[];p.on('pageerror',lambda e:err.append(str(e)))
 out={'w':w,'candidate':candidate,'pass':False,'steps':[],'actions':[],'trustedTouches':0}
 def raw():return p.evaluate("localStorage.getItem('kitchen-room-v1')")
 def st():return json.loads(raw())
 def f():return p.evaluate('({q:qaFlow.frame,labels:naturalFrame.labels,targets:naturalFrame.targets})')
 def tick(n):p.clock.run_for(n)
 def tap(x,y,tag):
  p.touchscreen.tap(x,y);out['actions'].append(tag);tick(45)
  assert p.evaluate('naturalTouches.at(-1)')=={'trusted':True,'type':'touch'}
 def center(q,tag):tap(q['x']+q['w']/2,q['y']+q['h']/2,tag)
 def names():return [q['t'] for q in f()['labels']]
 def click(label,exact=True):
  v=f();ls=[q for q in v['labels'] if (q['t']==label if exact else label in q['t'])]
  assert ls,(label,names());q=ls[-1];x=q['x']+q['w']/2;y=q['y']-q['h']*.35
  ts=[r for r in v['targets'] if r['x']<=x<r['x']+r['w'] and r['y']<=y<r['y']+r['h']]
  assert ts,(label,q);center(min(ts,key=lambda r:r['w']*r['h']),label)
 def snap(tag):
  x=f();v=x['q'];out['steps'].append({'tag':tag,'rawSHA':sha(raw()),'t':st()['t'],'food':st()['rooms'][3]['food'],'active':v['ui']['active'],'cue':v['cue'],'flows':v['flows'],'labels':x['labels'],'targets':x['targets'],'ui':v['ui']});return v
 def boot(reload=False):
  if reload:
   out['trustedTouches']+=p.evaluate('naturalTouches.filter(v=>v.trusted&&v.type==="touch").length')
   p.reload(wait_until='domcontentloaded')
  else:p.goto(URL,wait_until='domcontentloaded')
  p.wait_for_function('Object.values(assets).every(v=>v.naturalWidth)',timeout=25000)
  p.clock.install();p.clock.pause_at(p.evaluate('Date.now()/1000')+.2);tick(70)
 try:
  boot();assert st()==fixture;click('继续守厨房');snap('real continued')
  js=[x for x in f()['targets'] if x['custom']]
  assert len(js)==len(fixture['rooms'][3]['slots']),len(js)
  quote=p.evaluate("()=>{const s=JSON.parse(localStorage.getItem('kitchen-room-v1'));return Rules.constructionCost(s.rooms[3],0,'gutter',1)}")
  before=st()['rooms'][3]['food'];center(js[0],'actual gutter construction tile0')
  if '回水槽' not in names():
   if not any('分类 · 生产' in v for v in names()):click('分类 ·',False);click('生产')
   for _ in range(9):
    if '回水槽' in names():break
    click('下一页',False)
  click('回水槽')
  if st()['rooms'][3]['slots'][0] is None:click('建造 '+str(quote))
  q=st();assert q['t']==61 and q['rooms'][3]['slots'][0]['type']=='gutter' and before-q['rooms'][3]['food']==quote
  out['purchase']={'quote':quote,'before':before,'after':q['rooms'][3]['food'],'slot':0};snap('legal installed')
  event=None
  for _ in range(170):
   shots=p.evaluate('qaFlow.shots');event=next((v for v in shots if v['room']==3 and v['miss'] and v['water'] and v['due']>=0),None)
   if event:break
   tick(20)
  assert event and event['t']==63,event;out['miss']=event
  rule=p.evaluate('qaFlow.rule');assert len(rule)==1,rule;out['receipt']=rule[0]
  assert rule[0]['sources']==[{'slot':0,'level':1,'amount':2}] and rule[0]['after']-rule[0]['before']==2
  while f()['q']['ui']['active']<event['due']-20:tick(16)
  early=snap('before actual missed-water arrival');assert not early['cue']
  while f()['q']['ui']['active']<event['due']+30:tick(16)
  curr=snap('after exact missed-water arrival');out['cueSeen']=bool(curr['cue'])
  if candidate:
   assert curr['cue'],('no safe cue at actual source',curr)
   cue=curr['cue'];assert cue['slot']==0 and cue['room']==3 and cue['amount']==2 and 0<=cue['age']<280
   l,t,ww,hh=cue['rect'];overlap=lambda a,b:max(0,min(a[0]+a[2],b[0]+b[2])-max(a[0],b[0]))*max(0,min(a[1]+a[3],b[1]+b[3])-max(a[1],b[1]))
   assert all(overlap(cue['rect'],r)==0 for r in cue['occupied'])
   assert all(overlap(cue['rect'],[m['x']-m['size'],m['y']-m['size'],2*m['size'],2*m['size']])==0 for m in curr['flows'])
   assert t>=curr['ui']['sceneTop'] and t+hh<=curr['ui']['sceneBottom']
   assert names().count('回收+2')==1
  else:assert not curr['cue'] and '回收+2' not in names()
  click('暂停');pre=raw();p0=snap('pause');tick(600);p1=snap('pause wall600');assert raw()==pre and p0['ui']['active']==p1['ui']['active'] and not p1['cue']
  click('继续守厨房');res=snap('resume')
  if candidate:assert res['cue'] and res['cue']['amount']==2
  tick(350);end=snap('expired');assert not end['cue'] and '回收+2' not in names()
  click('暂停');click('保存并返回标题');saved=raw();boot(True);assert raw()==saved;click('继续守厨房');after=snap('hard reload and actual continue');assert not after['cue'] and not p.evaluate('qaFlow.rule') and raw()==saved
  out['trustedTouches']+=p.evaluate('naturalTouches.filter(v=>v.trusted&&v.type==="touch").length')
  out['pass']=not err and out['trustedTouches']==len(out['actions'])
 except Exception as ex:
  out.update(error=str(ex)[:700],traceback=traceback.format_exc()[-1500:])
  try:snap('failure')
  except Exception:pass
 finally:out['errors']=err;ctx.close()
 return out
log=D/'gutter-v2-real-check.jsonl'
with log.open('x',encoding='utf8') as fd:
 def emit(o):fd.write(json.dumps(o,ensure_ascii=False)+'\n');fd.flush()
 emit({'model':model_results,'fixtureSHA':sha(json.dumps(fixture,ensure_ascii=False,separators=(',',':'))),'screenSHA':sha(ss),'rulesSHA':sha(rr),'entrySHA':sha(entry)})
 with sync_playwright() as pw:
  br=pw.chromium.launch(executable_path=str(chrome),args=['--no-sandbox','--disable-cache','--disable-gpu-shader-disk-cache'])
  try:
   for w in (320,390):
    rows=[]
    for candidate in (False,True):
     row=run(br,w,candidate);emit(row);rows.append(row);print('REAL',w,candidate,row['pass'],row.get('miss'),row.get('purchase'),row.get('cueSeen'),row.get('error'),flush=True)
    a,b=rows
    if a['pass'] and b['pass']:
     assert a['receipt']==b['receipt'] and a['purchase']==b['purchase'] and a['actions']==b['actions']
     assert [(x['tag'],x['rawSHA']) for x in a['steps']]==[(x['tag'],x['rawSHA']) for x in b['steps']]
     same=0;skew=[]
     for x,y in zip(a['steps'],b['steps']):
      z=[r for r in y['labels'] if r['t']!='回收+2']
      assert x['targets']==y['targets'] and [r['t'] for r in x['labels']]==[r['t'] for r in z]
      if x['active']==y['active']:
       assert x['flows']==y['flows'] and x['labels']==z;same+=1
      else:
       skew.append((x['tag'],x['active'],y['active']))
       assert abs(x['active']-y['active'])<=16
       assert [(v['kind'],v['x'],v['y'],v['size']) for v in x['flows']]==[(v['kind'],v['x'],v['y'],v['size']) for v in y['flows']]
     print('PAIR REAL',w,len(a['steps']),a['trustedTouches'],b['trustedTouches'],'strict timing',same,'skew',skew,flush=True)
    else:raise AssertionError('actual paired gate failed')
  finally:br.close()
