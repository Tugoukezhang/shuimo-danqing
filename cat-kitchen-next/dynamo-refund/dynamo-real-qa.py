"""Actual 11g+single dynamo regression. Run in the authorized QA workspace described by qa/stage11-combined-regression.py; first run its natural phase to obtain real local t0. No screenshots/old asset output. Only final non-aligned old FX expiry comparison refined from the actual six-run log."""
from pathlib import Path
import runpy,hashlib,re,json,subprocess,sys
C=Path('stage11-regression-check').resolve();B=Path('R50-restored-clean').resolve();D=C/'dynamo-refund'
sha=lambda x:hashlib.sha256(x.encode() if isinstance(x,str) else x).hexdigest()
html,meta,parts=runpy.run_path(str(C/'gutter-refund/assemble-gutter.py'))['build_sources'](B,C,C/'gutter-refund')
a=runpy.run_path(str(D/'dynamo-adapter.py'))
rr=a['adapt_rules'](parts['rules'],(D/'dynamo-receipt.js').read_text());ss=a['adapt_screen'](parts['screen'],(D/'dynamo-view.js').read_text())
for q in (rr,ss):subprocess.run(['node','--check'],input=q,text=True,capture_output=True,check=True)
entry=html.replace(parts['rules'],rr,1).replace(parts['screen'],ss,1);print('COMPOSE',sha(rr),sha(ss),sha(entry),len(entry.encode()),flush=True)
media=re.compile(r"""data:[^;,\s"']+;base64,[A-Za-z0-9+/=]+""")
assert len(media.findall(html))==45 and media.findall(entry)==media.findall(html)
script=re.findall(r'<script(?:\s[^>]*)?>(.*?)</script>',html,re.S)[0]
natural=list(map(json.loads,(C/'release/stage11-natural-check.jsonl').read_text().splitlines()))
inits=[q['steps'][1]['state'] for q in natural[1:]]
vm="const fs=require('fs'),vm=require('vm');vm.runInNewContext(fs.readFileSync(0,'utf8'),{console});"
def model(r,code):
 return json.loads(subprocess.check_output(['node','-e',vm],input=script+'\n'+r+'\nconst INITS='+json.dumps(inits,ensure_ascii=False)+';\n'+code,text=True))
search=r"""
const cp=s=>JSON.parse(JSON.stringify(s));
const paths=[],found=[];
for(const idx of [0,1]){
 const s=Rules.restore(INITS[idx]),i=s.player,r=s.rooms[i],history=[];
 const legal=(tag,fn)=>{const f=r.food,ok=fn();if(ok)history.push({t:s.t,tag,before:f,after:r.food});return ok};
 legal('borrow',()=>Rules.finance(s,false));
 function policy(){
  if(!r.door&&legal('door',()=>Rules.action(s,i,'door')))return;
  if(r.hp<42)legal('heal',()=>Rules.invokeGuardian(s,i,'heal'));
  if(r.door<45)legal('mend',()=>Rules.invokeGuardian(s,i,'mend'));
  if(s.t<25&&r.stove<3&&legal('stove',()=>Rules.action(s,i,'stove')))return;
  const build=(j,k)=>!r.slots[j]&&legal(k,()=>Rules.build(s,i,j,k));
  if(build(1,'power')||build(2,'ice')||build(3,'ice')||build(4,'repair')||build(6,'gutter'))return;
  if(r.slots[5]?.type==='spray'&&r.slots[5].level<3)legal('spray upgrade',()=>Rules.build(s,i,5,'spray'));
 }
 for(let z=0;z<110&&s.status==='live';z++){
  policy();
  if(r.slots[1]?.type==='power'&&Rules.levels(r,'ice')>=2&&Rules.levels(r,'gutter')&&r.food>=Rules.constructionCost(r,0,'dynamo',1)&&s.t%4===2){
   const p=cp(s);if(!Rules.build(p,i,0,'dynamo'))throw Error('legal build failed');
   const dyn=[],gut=[],shots=[],cb=()=>{};
   cb.actorMeta=true;cb.dynamoResultMeta=(d,e)=>dyn.push(d);cb.gutterResultMeta=(d,e)=>gut.push(d);cb.shotResultMeta=(c,e,d)=>{if(c.room===i)shots.push({kind:c.kind,detail:d})};
   for(let k=0;k<2&&p.status==='live';k++)Rules.second(p,cb);
   if(dyn.length){
     const item={idx,t:s.t,fixture:cp(s),history:cp(history),dyn,gut,shots:shots.map(v=>({kind:v.kind,freeze:v.detail.freezeApplied,miss:v.detail.miss,ice:v.detail.iceLevels})),power:Rules.energy(r)};
     found.push(item);
     if(gut.length&&dyn.some(d=>gut.some(g=>g.t===d.t)))break;
     // One representative per actual input unless a co-event is later found.
     if(found.filter(v=>v.idx===idx).length>=3)break;
   }
  }
  Rules.second(s);
 }
 paths.push({idx,t:s.t,status:s.status,food:r.food,slots:r.slots.map(v=>v?.type),history:history.length});
}
console.log(JSON.stringify({paths,found}));
"""
f=model(rr,search)
assert f['found']
primary=next(x for x in f['found'] if x['idx']==1 and x['t']==66 and len(x['dyn'])==2)
coevent=next(x for x in f['found'] if x['idx']==1 and x['t']==94 and x['gut'] and x['dyn'])
single=next(x for x in f['found'] if x['idx']==1 and x['t']==50)
print('LEGAL FIXTURES',[(v['t'],v['fixture']['rooms'][3]['food'],v['power'],len(v['dyn']),len(v['gut'])) for v in (primary,coevent,single)],flush=True)
# Reuse exact real natural policy input. The only legacy treatment is remove the
# existing version marker; the partial supply case actually sells its generator.
paircode=r"""
const s=Rules.restore(FIXTURE),i=s.player,r=s.rooms[i];if(MODE==='legacy')delete s.freezeRuleVersion;
if(MODE==='partial'){if(!Rules.sell(s,i,1))throw Error('legal power sale');}
if(MODE!=='none'&&!Rules.build(s,i,0,'dynamo'))throw Error('legal dynamo build');
const supply=Rules.energy(r),raw=[],dyn=[],gut=[],shots=[],power=[],cb=()=>{};
cb.actorMeta=true;cb.dynamoResultMeta=(d,e)=>{dyn.push({d,frozen:Object.isFrozen(d)&&Object.isFrozen(d.sources)&&d.sources.every(Object.isFrozen),event:{room:e.room,ice:e.ice,miss:e.miss,frozen:e.frozen}});throw Error('observer fault')};
cb.gutterResultMeta=d=>gut.push(d);cb.shotResultMeta=(c,e,d)=>shots.push({kind:c.kind,d});cb.productionResultMeta=d=>power.push(d);
for(let n=0;n<8&&s.status==='live';n++){Rules.second(s,cb);raw.push(JSON.stringify(s));}
console.log(JSON.stringify({supply,raw,dyn,gut,shots,power}));
"""
model_results=[]
for tag,item,mode,want in [('split',primary,'new',2),('legacy-split',primary,'legacy',0),('partial',primary,'partial',0),('no-dynamo',primary,'none',0),('co-event',coevent,'new',1),('single',single,'new',1)]:
 c='const FIXTURE='+json.dumps(item['fixture'],ensure_ascii=False)+',MODE='+json.dumps(mode)+';\n'+paircode
 x=model(parts['rules'],c);y=model(rr,c)
 assert x['raw']==y['raw'] and x['gut']==y['gut'] and x['shots']==y['shots'] and x['power']==y['power']
 target=item['t']+2;got=[v for v in y['dyn'] if v['d']['t']==target];assert len(got)==want,(tag,len(got),got)
 assert all(v['frozen'] and v['event']['frozen'] and not v['event']['miss'] and v['d']['after']-v['d']['before']==v['d']['amount'] and v['d']['sources']==[{'slot':0,'level':1,'amount':2}] for v in y['dyn'])
 if mode=='partial':assert y['supply']['ice']<y['supply']['need']
 if tag=='co-event':assert any(v['t']==target for v in y['gut'])
 model_results.append({'case':tag,'paired':len(y['raw']),'target':target,'receiptCount':len(got),'allReceipts':len(y['dyn']),'targetReceipts':got,'supply':y['supply']})
print('MODEL',[(v['case'],v['paired'],v['receiptCount'],v['allReceipts'],v['supply']) for v in model_results],flush=True)
# Independent view unit negative cases; no claimed real screenshot.
viewtest=r"""
const actual={type:'dynamo',level:1},r={slots:[actual]},d={t:68,room:3,targetRoom:3,kind:'dynamo',frozen:true,iceLevels:1,amount:2,sources:[{slot:0,level:1,amount:2}]},e1={frozen:true,miss:false},e2={frozen:true,miss:false};
const v=KitchenDynamoRefundView.create(),f=(e,t)=>[{shotEvent:e,ice:true,miss:false,room:3,at:t,duration:170}];
v.receive(d,e1,f(e1,175),r);v.receive(d,e2,f(e2,195),r);
const obs=[{id:'device:0',rect:[90,252,64,64]}],bb=[0,60,360,418],occ=[obs[0].rect],m=()=>38;
const early=v.find(68,350,3,r,obs,occ,bb,m)===null,p=v.find(68,380,3,r,obs,occ,bb,m),gutter=v.find(68,380,3,r,obs,occ,bb,m,true)===null;
const crowded=v.find(68,380,3,r,obs,[[0,0,360,640]],bb,m)===null;
r.slots[0]={type:'dynamo',level:1};const replaced=v.find(68,380,3,r,obs,occ,bb,m)===null;
const u=KitchenDynamoRefundView.create();u.receive(d,e1,f(e1,175),r);u.receive(d,e2,[],r);
const incomplete=u.find(68,380,3,r,obs,occ,bb,m)===null;
v.clear();const cleared=v.find(68,380,3,r,obs,occ,bb,m)===null;
console.log(JSON.stringify({early,aggregate:p?.amount===4,gutter,crowded,replaced,incomplete,cleared}));
"""
view_result=json.loads(subprocess.check_output(['node','-e',vm],input=(D/'dynamo-view.js').read_text()+'\n'+viewtest,text=True));assert all(view_result.values());print('VIEW',view_result,flush=True)
from playwright.sync_api import sync_playwright
import traceback
natural_source=(C/'release/full-natural-release.py').read_text()
HOOK=natural_source.split('HOOK=r"""',1)[1].split('"""',1)[0]+'''
window.qaFlow={shots:[],rule:[],gutRule:[],frame:{flows:[],cue:null,gutter:null}};
'''
def one(s,a,b):
 assert s.count(a)==1,(a[:100],s.count(a));return s.replace(a,b,1)
def instrument(candidate):
 s=ss if candidate else parts['screen'];r=rr if candidate else parts['rules'];h=entry if candidate else html
 if not candidate:
  a="if(KitchenFreezeSealV1.qualifies({hp:c.hp,iceOnTarget:ice,totalIce:levels(r,'ice'),fullAtDispatch:freezeFullAtDispatchV1===null?null:freezeFullAtDispatchV1[c.room]}))r.food+=2*levels(r,'dynamo');"
  b="""if(KitchenFreezeSealV1.qualifies({hp:c.hp,iceOnTarget:ice,totalIce:levels(r,'ice'),fullAtDispatch:freezeFullAtDispatchV1===null?null:freezeFullAtDispatchV1[c.room]})){const qaBefore=r.food;r.food+=2*levels(r,'dynamo');
 if(levels(r,'dynamo')>0)qaFlow.rule.push({t:s.t,room:c.room,targetRoom:c.room,kind:'dynamo',actorKind:c.kind,frozen:true,iceLevels:ice,fullAtDispatch:freezeFullAtDispatchV1===null?null:freezeFullAtDispatchV1[c.room],paidFood:0,before:qaBefore,after:r.food,amount:2*levels(r,'dynamo'),sources:r.slots.flatMap((v,slot)=>v?.type==='dynamo'?[{slot,level:v.level,amount:2*v.level}]:[])});}"""
  h=h.replace(r,one(r,a,b),1)
 p=s
 p=one(p,'guardianExtras.beginFrame(defenseClock.now());','guardianExtras.beginFrame(defenseClock.now());qaFlow.frame={flows:[],cue:null,gutter:null};')
 p=one(p,'while(flights.length>32)flights.shift();','''while(flights.length>32)flights.shift();
 qaFlow.shots.push({t:s.t,room:event.room,kind:event.actor?.kind,miss:event.miss,frozen:event.frozen,ice:event.ice,due:Math.max(-1,...flights.filter(f=>f.shotEvent===event&&f.ice&&!f.miss).map(f=>f.at+f.duration))});''')
 p=one(p,'genShot.gutterResultMeta=(detail,event)=>gutterRefund11.receive(detail,event,flights,s.rooms[detail.room]);','genShot.gutterResultMeta=(detail,event)=>{qaFlow.gutRule.push(detail);gutterRefund11.receive(detail,event,flights,s.rooms[detail.room]);};')
 p=one(p,"if(cue){\n    const [cx,cy,cw,ch]=cue.rect;panel(cx,cy,cw,ch,'#3d5143',3);","if(cue){qaFlow.frame.gutter={...cue};\n    const [cx,cy,cw,ch]=cue.rect;panel(cx,cy,cw,ch,'#3d5143',3);")
 if candidate:
  p=one(p,'genShot.dynamoResultMeta=(detail,event)=>dynamoRefund11.receive(detail,event,flights,s.rooms[detail.room]);','genShot.dynamoResultMeta=(detail,event)=>{qaFlow.rule.push(detail);dynamoRefund11.receive(detail,event,flights,s.rooms[detail.room]);};')
  p=one(p,"if(dcue){\n    const [cx,cy,cw,ch]=dcue.rect;panel(cx,cy,cw,ch,'#354d4b',3);","if(dcue){qaFlow.frame.cue={...dcue,occupied:occupied.map(v=>v.slice())};\n    const [cx,cy,cw,ch]=dcue.rect;panel(cx,cy,cw,ch,'#354d4b',3);")
 p=one(p,'productionFlowMark(detail.kind,mark.x,mark.y,size,detail.age,!!detail.shortage);','qaFlow.frame.flows.push({kind:detail.kind,x:mark.x,y:mark.y,size,age:detail.age});productionFlowMark(detail.kind,mark.x,mark.y,size,detail.age,!!detail.shortage);')
 p=one(p,'g.restore();env.frame(draw);','qaFlow.frame.ui={page,room,t:s.t,active:defenseClock.now(),paused:scenePaused,sceneTop,sceneBottom,targets:buttons.map(b=>({x:b.x,y:b.y+pageOffset,w:b.w,h:b.h,custom:!!b.hit}))};g.restore();env.frame(draw);')
 return h.replace(s,p,1)
URL='http://dynamo-recovery.invalid/play.html'
chrome=Path('R49-browser-test/chrome-headless-shell-linux64/chrome-headless-shell').resolve()
def run(br,w,candidate,case):
 source=primary if case=='primary' else coevent;fixture=source['fixture'];targetT=source['t']+2;want=4 if case=='primary' else 2;wantRecords=2 if case=='primary' else 1
 h=568 if w==320 else 844;ctx=br.new_context(viewport={'width':w,'height':h},device_scale_factor=2,has_touch=True)
 ctx.add_init_script(HOOK)
 ctx.add_init_script("if(localStorage.getItem('kitchen-room-v1')===null)localStorage.setItem('kitchen-room-v1',"+json.dumps(json.dumps(fixture,ensure_ascii=False,separators=(',',':')))+");")
 probe=instrument(candidate)
 ctx.route('**/*',lambda q:q.fulfill(status=200,content_type='text/html;charset=utf-8',body=probe) if q.request.url==URL else q.abort())
 p=ctx.new_page();err=[];p.on('pageerror',lambda e:err.append(str(e)))
 out={'case':case,'w':w,'candidate':candidate,'pass':False,'steps':[],'actions':[],'trustedTouches':0}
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
  x=f();v=x['q'];out['steps'].append({'tag':tag,'rawSHA':sha(raw()),'t':st()['t'],'food':st()['rooms'][3]['food'],'active':v['ui']['active'],'cue':v['cue'],'gutter':v['gutter'],'flows':v['flows'],'labels':x['labels'],'targets':x['targets'],'ui':v['ui']});return v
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
  quote=p.evaluate("()=>{const s=JSON.parse(localStorage.getItem('kitchen-room-v1'));return Rules.constructionCost(s.rooms[3],0,'dynamo',1)}")
  before=st()['rooms'][3]['food'];center(js[0],'actual dynamo construction tile0')
  if '冻水轮' not in names():
   if not any('分类 · 生产' in v for v in names()):click('分类 ·',False);click('生产')
   for _ in range(9):
    if '冻水轮' in names():break
    click('下一页',False)
  click('冻水轮')
  if st()['rooms'][3]['slots'][0] is None:click('建造 '+str(quote))
  q=st();assert q['t']==source['t'] and q['rooms'][3]['slots'][0]['type']=='dynamo' and before-q['rooms'][3]['food']==quote
  out['purchase']={'quote':quote,'before':before,'after':q['rooms'][3]['food'],'slot':0};snap('legal installed')
  event=None
  for _ in range(170):
   shots=p.evaluate('qaFlow.shots');eligible=[v for v in shots if v['room']==3 and v['t']==targetT and v['frozen'] and not v['miss'] and v['due']>=0]
   rule=[v for v in p.evaluate('qaFlow.rule') if v['t']==targetT]
   if len(rule)==wantRecords and eligible:
    event=max(eligible,key=lambda v:v['due']);break
   tick(20)
  assert event and event['t']==targetT,event;out['freeze']=event
  out['receipt']=rule;assert all(v['sources']==[{'slot':0,'level':1,'amount':2}] and v['after']-v['before']==2 and v['fullAtDispatch'] is True for v in rule)
  out['gutReceipt']=[v for v in p.evaluate('qaFlow.gutRule') if v['t']==targetT]
  assert len(out['gutReceipt'])==(0 if case=='primary' else 1)
  while f()['q']['ui']['active']<event['due']-20:tick(16)
  early=snap('before actual freeze-flight arrival');assert not early['cue']
  while f()['q']['ui']['active']<event['due']+30:tick(16)
  curr=snap('after exact freeze-flight arrival');out['cueSeen']=bool(curr['cue'])
  def check(v):
   assert not (v['cue'] and v['gutter'])
   if v['cue']:
    cue=v['cue'];assert candidate and cue['slot']==0 and cue['room']==3 and cue['amount']==want and 0<=cue['age']<280
    l,t,ww,hh=cue['rect'];overlap=lambda a,b:max(0,min(a[0]+a[2],b[0]+b[2])-max(a[0],b[0]))*max(0,min(a[1]+a[3],b[1]+b[3])-max(a[1],b[1]))
    assert all(overlap(cue['rect'],r)==0 for r in cue['occupied'])
    assert all(overlap(cue['rect'],[m['x']-m['size'],m['y']-m['size'],2*m['size'],2*m['size']])==0 for m in v['flows'])
    assert t>=v['ui']['sceneTop'] and t+hh<=v['ui']['sceneBottom']
    assert names().count('冻返+'+str(want))==1
  check(curr)
  if not candidate:assert not curr['cue'] and '冻返+'+str(want) not in names()
  if case=='primary':
   if candidate:assert curr['cue'],('no safe cue at actual source',curr)
   click('暂停');pre=raw();p0=snap('pause');tick(600);p1=snap('pause wall600');assert raw()==pre and p0['ui']['active']==p1['ui']['active'] and not p1['cue']
   click('继续守厨房');res=snap('resume')
   if candidate:assert res['cue'] and res['cue']['amount']==want
   tick(350);end=snap('expired');assert not end['cue'] and '冻返+'+str(want) not in names()
   click('暂停');click('保存并返回标题');saved=raw();boot(True);assert raw()==saved;click('继续守厨房');after=snap('hard reload and actual continue');assert not after['cue'] and not p.evaluate('qaFlow.rule') and raw()==saved
  else:
   # Actual t96 co-event: observe the short shared cue window, not another full run.
   for k in range(12):
    tick(20);v=snap('co-event sample '+str(k));check(v)
   out['gutterSeen']=sum(bool(x['gutter']) for x in out['steps']);out['dynSeen']=sum(bool(x['cue']) for x in out['steps'])
  out['trustedTouches']+=p.evaluate('naturalTouches.filter(v=>v.trusted&&v.type==="touch").length')
  out['pass']=not err and out['trustedTouches']==len(out['actions'])
 except Exception as ex:
  out.update(error=str(ex)[:700],traceback=traceback.format_exc()[-1500:])
  try:snap('failure')
  except Exception:pass
 finally:out['errors']=err;ctx.close()
 return out
log=D/'dynamo-real-check.jsonl'
with log.open('x',encoding='utf8') as fd:
 def emit(o):fd.write(json.dumps(o,ensure_ascii=False)+'\n');fd.flush()
 emit({'model':model_results,'fixtureSHA':sha(json.dumps(primary['fixture'],ensure_ascii=False,separators=(',',':'))),'coFixtureSHA':sha(json.dumps(coevent['fixture'],ensure_ascii=False,separators=(',',':'))),'view':view_result,'screenSHA':sha(ss),'rulesSHA':sha(rr),'entrySHA':sha(entry)})
 with sync_playwright() as pw:
  br=pw.chromium.launch(executable_path=str(chrome),args=['--no-sandbox','--disable-cache','--disable-gpu-shader-disk-cache'])
  try:
   for w,case in ((320,'primary'),(390,'primary'),(390,'coevent')):
    rows=[]
    for candidate in (False,True):
     row=run(br,w,candidate,case);emit(row);rows.append(row);print('REAL',w,candidate,row['pass'],row.get('freeze'),row.get('purchase'),row.get('cueSeen'),row.get('gutterSeen'),row.get('dynSeen'),row.get('error'),flush=True)
    a,b=rows
    if a['pass'] and b['pass']:
     assert a['receipt']==b['receipt'] and a['gutReceipt']==b['gutReceipt'] and a['purchase']==b['purchase'] and a['actions']==b['actions']
     assert [(x['tag'],x['rawSHA']) for x in a['steps']]==[(x['tag'],x['rawSHA']) for x in b['steps']]
     same=0;skew=[]
     for x,y in zip(a['steps'],b['steps']):
      z=[r for r in y['labels'] if not r['t'].startswith('冻返+')]
      assert x['targets']==y['targets'] and [r['t'] for r in x['labels']]==[r['t'] for r in z]
      if x['active']==y['active']:
       assert x['flows']==y['flows'] and x['labels']==z and x['gutter']==y['gutter'];same+=1
      else:
       skew.append((x['tag'],x['active'],y['active']))
       assert abs(x['active']-y['active'])<=16
       sig=lambda f:[(v['kind'],v['x'],v['y'],v['size']) for v in f]
       if sig(x['flows'])!=sig(y['flows']):
        # Only permit the old production mark's actual 420ms expiry when
        # sampled one rAF apart. Same-phase pairs remain fully strict.
        older,newer=(x,y) if x['active']<y['active'] else (y,x)
        dt=newer['active']-older['active']
        assert sig([v for v in older['flows'] if v['age']+dt/420<1])==sig(newer['flows'])
       assert bool(x['gutter'])==bool(y['gutter'])
     print('PAIR REAL',w,case,len(a['steps']),a['trustedTouches'],b['trustedTouches'],'strict timing',same,'skew',skew,flush=True)
    else:raise AssertionError('actual paired gate failed')
  finally:br.close()
