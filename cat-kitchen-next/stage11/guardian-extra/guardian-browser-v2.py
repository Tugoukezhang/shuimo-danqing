"""Exact Stage10 true guardian UI controlled legal fixtures and numeric effects.
No screenshots, image reading/saving, full HTML writes or network transfer.
"""
from pathlib import Path
import argparse,hashlib,json,runpy,subprocess,traceback,math
from playwright.sync_api import sync_playwright
D=Path(__file__).resolve().parent;N=D.parents[1];ROOT=N.parent;B=ROOT/'R50-restored-clean';S=N/'restore-git-stage10-d6ddd4d'
P=argparse.ArgumentParser();P.add_argument('--log',type=Path,required=True);P.add_argument('--candidate',action='store_true');P.add_argument('--case');P.add_argument('--width',type=int,choices=[320,390]);A=P.parse_args()
sha=lambda v:hashlib.sha256(v.encode()if isinstance(v,str)else v).hexdigest()
LOCK={'screenSHA256':'75e192607a29e953570ecad333a9190b51198891e5beb634abe1eada147fc897','rulesSHA256':'8e91bde3ddbf76029493b14f2ae2b2e43501c01295b762400313e3a6fe25a941','entrySHA256':'f45888803818722096dc8c1c2448a355921f687db8c328ce05803ea94dc62981','hostSHA256':'4fce83a029913d0f824338d9fc5f769b606e49121b5670a50560d56d1aea41b2','nativeSHA256':'ed54f25576af07ec35a46275db41c72c14101bba7efe4b987411aaa5c14e7fa9'}
html,meta,src=runpy.run_path(str(S/'assemble-stage10.py'))['build_sources'](B,N/'restore-git-ui-8f2ad82',S,game=N/'restore-git-game-22c99c9',release=N/'restore-git-release-fbe67f5',ground=N/'restore-git-ground-d1f15f9',causal=N/'restore-git-causal-dfcf8d3',readability=N/'restore-git-readable-e263e12')
assert all(meta[k]==v for k,v in LOCK.items()) and meta['embeddedMediaChecked']==45 and not meta['savedMedia']
screen=src['screen'];rules=src['rules'];assert sha(html)==LOCK['entrySHA256'] and all(sha(src[k])==LOCK[k+'SHA256'] for k in src)
fixtures=json.loads(subprocess.check_output(['node',str(D/'guardian-fixtures.js'),str(B/'wechat/rules.js')],input=rules.encode()))
if A.candidate:
 r=runpy.run_path(str(D/'guardian-extra-rules.py'))['adapt_rules'](rules,(D/'guardian-extra-receipt.js').read_text())
 s=runpy.run_path(str(D/'guardian-extra-screen-v2.py'))['adapt_screen'](screen,(D/'guardian-extra-presentation-v2.js').read_text())
 assert html.count(screen)==html.count(rules)==1
 html=html.replace(rules,r,1).replace(screen,s,1);screen=s;rules=r
actual={**LOCK,'entrySHA256':sha(html),'screenSHA256':sha(screen),'rulesSHA256':sha(rules)}
original=screen
def rep(a,b):
 global screen
 assert screen.count(a)==1,('probe anchor',a[:100],screen.count(a))
 screen=screen.replace(a,b,1)
rep('function spriteFX(cell,x,y,size,age){','function spriteFX(cell,x,y,size,age){if(qaG)qaG.fx.push({cell,x,y,size,age});')
rep('function emitLayer(domain,project,size,onlyRoom=-1){',"""function emitLayer(domain,project,size,onlyRoom=-1){
 if(domain==='def')qaG.geo=worlds.map((w,i)=>({door:project(w.gate),chef:project(w.chef),slots:s.rooms[i].floor.map(t=>project(w.cell(t))),pantry:project(activeLayout.nodes[7+i]),rect:[project(w),project({x:w.x+w.w,y:w.y+w.h})]}));""")
a="spriteFX(e.target==='door'?3:4,target.x,target.y,size*.68,e.age);"
rep(a,"qaG.repair.push({target:e.target,room:e.targetRoom,source:e.source,sourceRoom:e.sourceRoom,age:e.age,stage:e.stage,mechanisms:e.receipts.map(r=>r.mechanism),gain:e.receipts.reduce((n,v)=>n+v.gain,0),x:target.x,y:target.y,size:size*.68});"+a)
a="spriteFX(e.target==='door'?3:4,cue.x,cue.y,cue.size,e.age);"
if A.candidate:
 rep(a,"qaG.repair.push({target:e.target,room:e.targetRoom,source:e.source,sourceRoom:e.sourceRoom,age:e.age,stage:e.stage,mechanisms:e.receipts.map(r=>r.mechanism),gain:e.receipts.reduce((n,v)=>n+v.gain,0),x:target.x,y:target.y,size:cue.size,cue});"+a)
a='g.ellipse(source.x,source.y,5,3,0,0,Math.PI*2);'
rep(a,"qaG.sources.push({x:source.x,y:source.y,room:e.sourceRoom,slot:e.source.slot});"+a)
a='used.push(mark);productionFlowMark(detail.kind,mark.x,mark.y,size,detail.age,!!detail.shortage);'
rep(a,"used.push(mark);qaG.production.push({roomId,detail,mark,size,bounds,gate,anchor:project(worldAnchor)});productionFlowMark(detail.kind,mark.x,mark.y,size,detail.age,!!detail.shortage);")
a='  for(const v of placedProtection8){'
rep(a,"  qaG.obstacles=obstacles.map(v=>({id:v.id,rect:v.rect}));qaG.labelsPlaced=placedProtection8.map(v=>({id:v.label.id,rect:v.rect,room:v.label.room,role:v.label.role}));\n"+a)
a='g.translate(0,pageOffset);g.fillStyle=\'#f3eddf\';g.fillRect(0,0,360,viewH);'
rep(a,a+"qaG={fx:[],repair:[],sources:[],production:[],labels:[],geo:[],labelsPlaced:[],obstacles:[]};")
rep('g.restore();env.frame(draw);',"qaG.ui={page,room,player:s.player,clock,active:defenseClock.now(),paused:scenePaused,drawer:sceneDrawer,state:JSON.parse(JSON.stringify(s)),top:sceneTop,bottom:sceneBottom,buttons:buttons.map(b=>({x:b.x,y:b.y,w:b.w,h:b.h}))};g.restore();env.frame(draw);")
assert html.count(original)==1;entry=html.replace(original,screen,1)
HOOK=r"""(()=>{window.qaG={fx:[],repair:[],sources:[],production:[],labels:[],geo:[],labelsPlaced:[],obstacles:[]};window.qaGuardian=null;window.qaGT=[];
const C=CanvasRenderingContext2D.prototype,T=C.fillText;
C.fillText=function(t,x,y,...args){if(this.canvas===document.querySelector('canvas')){const m=this.getTransform(),k=360/this.canvas.width,px=(m.a*x+m.c*y+m.e)*k,py=(m.b*x+m.d*y+m.f)*k,w=Math.min(this.measureText(String(t)).width,args[0]??Infinity)*Math.abs(m.a)*k;qaG.labels.push({t:String(t),x:px+(this.textAlign==='center'?0:['right','end'].includes(this.textAlign)?-w/2:w/2),y:py});}return T.call(this,t,x,y,...args)};
document.addEventListener('pointerup',e=>qaGT.push({trusted:e.isTrusted,type:e.pointerType}),true);
})()"""
RECORD=r"""(()=>{const original=Rules.invokeGuardian;Rules.invokeGuardian=function(s,i,kind,visual){
 const receipts=[],before=JSON.parse(JSON.stringify(s));function frozen(v){return !v||typeof v!=='object'||Object.isFrozen(v)&&Object.values(v).every(frozen)}
 const observer={...(visual||{}),guardianExtraMeta(d){receipts.push({receipt:d,frozen:frozen(d)});visual?.guardianExtraMeta?.(d);}};
 const result=original(s,i,kind,observer);qaGuardian={i,kind,result,before,after:JSON.parse(JSON.stringify(s)),receipts};return result;
};})()"""
URL='http://stage11-guardian.invalid/play.html';chrome=ROOT/'R49-browser-test/chrome-headless-shell-linux64/chrome-headless-shell'
def pointclose(a,b):return math.hypot(a['x']-b['x'],a['y']-b['y'])<1e-8
def run(br,w,h,f):
 p=br.new_page(viewport={'width':w,'height':h},device_scale_factor=2,has_touch=True,is_mobile=True);res={'viewport':[w,h],'case':f['name'],'candidate':A.candidate,'summary':f['summary'],'frames':[],'touches':[],'errors':[],'pass':False}
 try:
  p.route('**/*',lambda r:r.fulfill(status=200,content_type='text/html;charset=utf-8',body=entry)if r.request.url==URL else r.abort())
  # Save fixture only in the isolated actual game entry localStorage in memory.
  p.add_init_script("if(!localStorage.getItem('kitchen-room-v1'))localStorage.setItem('kitchen-room-v1',"+json.dumps(json.dumps(f['pre'],ensure_ascii=False,separators=(',',':')))+");"+HOOK)
  p.on('pageerror',lambda e:res['errors'].append(str(e)))
  p.goto(URL,wait_until='load');p.wait_for_function("Object.keys(assets).length===36&&Object.values(assets).every(v=>v.naturalWidth)",timeout=20000)
  p.clock.install();p.clock.pause_at(p.evaluate('Date.now()/1000')+.18);p.clock.run_for(45);p.evaluate(RECORD)
  box=p.locator('canvas').bounding_box();k=box['width']/360
  q=lambda:p.evaluate('qaG')
  def tick(ms):p.clock.run_for(ms)
  def snap(tag):
   x=q();res['frames'].append({'tag':tag,'fx':x['fx'],'repair':x['repair'],'sources':x['sources'],'production':x['production'],'geo':x['geo'],'labelsPlaced':x['labelsPlaced'],'obstacles':x['obstacles'],'active':x['ui']['active'],'t':x['ui']['state']['t'],'page':x['ui']['page'],'paused':x['ui']['paused'],'drawer':x['ui']['drawer']});return x
  def tap(x,y,name):
   p.touchscreen.tap(box['x']+x*k,box['y']+y*k);tick(34)
   assert p.evaluate('qaGT.at(-1)')=={'trusted':True,'type':'touch'},name;res['touches'].append(name)
  def click(prefix):
   z=q();m=[v for v in z['labels']if v['t']==prefix]or[v for v in z['labels']if v['t'].startswith(prefix)]
   assert m,(prefix,z['ui']['page'],[v['t']for v in z['labels']]);a=m[-1];tap(a['x'],a['y']-4,prefix)
  click('继续守厨房');assert q()['ui']['page']=='workshop'
  if f['name'] in ('heal-glaze-bandage-pickle','chapter-bandage-plus-perk17'):
   click('总图');assert q()['ui']['page']=='district';click('全览')
   click(str(f['summary']['before'][0]['hp'])+'/65')
  elif f['kind']=='mend':
   click(str(f['summary']['before'][0]['door'])+'/90')
  else:
   g=q()['geo'][0]['chef'];tap(g['x'],g['y']-36,'actual chef')
  assert q()['ui']['drawer']['kind']==('door'if f['kind']=='mend' else 'chef')
  snap('before cast')
  click({'heal':'暖汤','mend':'补门','chill':'霜息'}[f['kind']])
  rec=p.evaluate('qaGuardian');assert rec and rec['result'] and rec['kind']==f['kind'] and rec['i']==0 and rec['before']==f['pre'] and rec['after']==f['post'],(rec and rec['before']['t'],rec and [k for k in rec['before'] if rec['before'][k]!=f['pre'].get(k)],rec and [k for k in rec['after'] if rec['after'][k]!=f['post'].get(k)])
  res['stateEqual']=True;res['postSHA']=sha(json.dumps(rec['after'],ensure_ascii=False,separators=(',',':')));res['receipts']=rec['receipts'];assert q()['ui']['drawer'] is None
  start=q()['ui']['active']
  for ms in (34,67,120,200,280,420,500):
   need=start+ms-q()['ui']['active']
   if need>0:tick(math.ceil(need))
   x=snap('cast+'+str(ms))
   assert x['ui']['state']['t']==f['pre']['t']
   if A.candidate and f['name']=='heal-glaze-bandage-pickle' and w==320 and ms==120:
    click('暂停');a=snap('paused start');tick(510);b=snap('paused held')
    for z in ('fx','repair','sources','production'):assert a[z]==b[z],z
    assert a['ui']['state']==b['ui']['state'] and a['ui']['active']==b['ui']['active'];res['pauseExact']=True;click('继续守厨房')
  # Original main effect is still visible. Repair stage is manual only.
  main='door' if f['kind']=='mend' else 'chef'
  if f['kind']!='chill':assert any(e['cell']==(3 if main=='door' else 4) and pointclose(e,z['geo'][0][main]) for z in res['frames']if z['geo'] for e in z['fx'])
  stages={'heal-glaze-bandage-pickle':{('door',0,('glaze',),3),('chef',1,('bandage',),4)},'chapter-bandage-plus-perk17':{('chef',1,('bandage','perk17'),10)},'mend-pickle':set(),'heal-full-door-no-ally':set(),'chill-pickle':set()}
  def extras(z):return [e for e in z['repair']if e.get('stage','').startswith('guardian-extra:')]
  wanted=stages[f['name']]
  if A.candidate:
   actuals={(e['target'],e['room'],tuple(e['mechanisms']),e['gain'])for z in res['frames']for e in extras(z)}
   assert actuals==wanted,(f['name'],actuals,wanted)
   for z in res['frames']:
    for e in extras(z):
     assert pointclose(e,z['geo'][e['room']][e['target']]);assert (e['room'],e['target'])!=(0,main)
     cue=e['cue'];r=cue['rect'];b=cue['body'];assert b[0]-1e-8<=r[0] and b[1]-1e-8<=r[1] and r[0]+r[2]<=b[0]+b[2]+1e-8 and r[1]+r[3]<=b[1]+b[3]+1e-8,('cue must fit actual body/leaf',cue)
     for o in z['obstacles']+z['labelsPlaced']:
      if o['id']==cue['targetId']:continue
      t=o['rect'];overlap=max(0,min(t[0]+t[2],r[0]+r[2])-max(t[0],r[0]))*max(0,min(t[1]+t[3],r[1]+r[3])-max(t[1],r[1]))
      assert overlap<=1e-8,('unexpected unrelated obstacle overlap',cue,o)

    marks=[e for e in z['production']if e['detail']['kind']=='pickle']
    assert len(marks)<=1
    for e in marks:
     assert e['roomId']==0;slot=e['detail']['slot'];assert pointclose(e['anchor'],z['geo'][0]['slots'][slot] if slot is not None else z['geo'][0]['pantry'])
   assert bool([e for z in res['frames']for e in z['production']if e['detail']['kind']=='pickle'])==(f['summary']['after'][0]['food']>f['summary']['before'][0]['food'])
   assert all(v['frozen'] for v in rec['receipts'])
   assert not extras(res['frames'][-1]) and all(e['detail']['kind']!='pickle'for e in res['frames'][-1]['production'])
   if f['name']=='heal-glaze-bandage-pickle'and w==320:
    click('暂停');click('保存并返回标题');p.reload(wait_until='load');p.wait_for_function("Object.values(assets).every(a=>a.naturalWidth)",timeout=20000);tick(70);click('继续守厨房');x=snap('reload')
    assert x['ui']['state']==f['post'] and not x['repair'] and all(e['detail']['kind']!='pickle'for e in x['production'])
    res['reloadClear']=True
  else:
   assert not rec['receipts'] and all(not extras(z) and all(e['detail']['kind']!='pickle'for e in z['production'])for z in res['frames'])
  res['pass']=not res['errors'];res['summaryFX']={'rawReceipts':len(rec['receipts']),'manualRepairFrames':sum(len(extras(z))for z in res['frames']),'pickleFrames':sum(e['detail']['kind']=='pickle'for z in res['frames']for e in z['production'])}
 except Exception as e:
  res.update(error=str(e)[:1000],trace=traceback.format_exc()[-1800:])
 finally:p.close()
 return res
assert A.log.resolve().parent==D
with A.log.open('x',encoding='utf8') as out,sync_playwright() as pw:
 out.write(json.dumps({'kind':'source','base':LOCK,'actual':actual,'probeSHA':sha(screen+HOOK+RECORD),'candidate':A.candidate},ensure_ascii=False)+'\n');out.flush()
 br=pw.chromium.launch(executable_path=str(chrome),args=['--no-sandbox','--disable-dev-shm-usage','--disable-cache','--disable-gpu-shader-disk-cache','--disk-cache-size=1'])
 try:
  for w,h in [(320,568),(390,844)]:
   if A.width and A.width!=w:continue
   for f in fixtures:
    if A.case and A.case!=f['name']:continue
    if not A.case and f['name'] not in ('heal-glaze-bandage-pickle','chapter-bandage-plus-perk17'):continue
    a=run(br,w,h,f);out.write(json.dumps(a,ensure_ascii=False,separators=(',',':'))+'\n');out.flush()
    print(w,f['name'],a['pass'],a.get('summaryFX'),a.get('error','')[:260],flush=True)
 finally:br.close()
