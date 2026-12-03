"""Actual Stage10 manual net/chill source-aware numeric regression.
Exact source locks, controlled legal Rule history, real native touch and rule
callbacks, no post-entry mutation, screenshots/media/full entry persistence."""
from pathlib import Path
import argparse,hashlib,json,runpy,re,subprocess,traceback,math
from datetime import datetime,timedelta,timezone
from playwright.sync_api import sync_playwright
P=argparse.ArgumentParser();P.add_argument('--candidate',action='store_true');P.add_argument('--width',type=int,choices=[320,390]);P.add_argument('--log',type=Path,required=True);A=P.parse_args()
D=Path(__file__).resolve().parent;N=D.parents[1];ROOT=D.parents[2];BASE=ROOT/'R50-restored-clean';S=N/'restore-git-stage10-d6ddd4d'
sha=lambda x:hashlib.sha256(x.encode() if isinstance(x,str) else x).hexdigest()
stateSHA=lambda x:sha(json.dumps(x,ensure_ascii=False,separators=(',',':'),sort_keys=True))
expected={'screenSHA256':'75e192607a29e953570ecad333a9190b51198891e5beb634abe1eada147fc897','rulesSHA256':'8e91bde3ddbf76029493b14f2ae2b2e43501c01295b762400313e3a6fe25a941','entrySHA256':'f45888803818722096dc8c1c2448a355921f687db8c328ce05803ea94dc62981','hostSHA256':'4fce83a029913d0f824338d9fc5f769b606e49121b5670a50560d56d1aea41b2','nativeSHA256':'ed54f25576af07ec35a46275db41c72c14101bba7efe4b987411aaa5c14e7fa9'}
html,meta,out=runpy.run_path(str(S/'assemble-stage10.py'))['build_sources'](BASE,N/'restore-git-ui-8f2ad82',S,game=N/'restore-git-game-22c99c9',release=N/'restore-git-release-fbe67f5',ground=N/'restore-git-ground-d1f15f9',causal=N/'restore-git-causal-dfcf8d3',readability=N/'restore-git-readable-e263e12')
assert all(meta[k]==v for k,v in expected.items()) and all(sha(out[k])==expected[k+'SHA256'] for k in ('screen','rules','host','native')) and sha(html)==expected['entrySHA256']
old=out['screen'];screen=runpy.run_path(str(D/'control-adapter.py'))['adapt_screen'](old,(D/'control-visual.js').read_text()) if A.candidate else old
entry=html.replace(old,screen,1);probe=screen
def sub(a,b):
 global probe
 assert probe.count(a)==1,(a[:120],probe.count(a));probe=probe.replace(a,b,1)
anchor='const r=s.rooms[room],world=worlds[room],project=camera(room);'
sub(anchor,anchor+'qaControl.gate=project(world.gate);qaControl.chef=project(world.chef);qaControl.devices=r.slots.map((v,j)=>v?{type:v.type,slot:j,point:project(world.cell(r.floor[j]))}:null);')
anchor='const pose=combatPose(c,c.walk?0:2,attack,ordinaryMarker);'
if A.candidate:anchor='const pose=manualHurt?.active?3:combatPose(c,c.walk?0:2,attack,ordinaryMarker,!!manualHurt?.sameBeat);'
sub(anchor,anchor+'qaControl.bodyActive={id:s.cats.indexOf(c),kind:c.kind,pose,root:pos,hp:c.hp,dig:c.dig,stun:c.stun,walk:c.walk,immune:c.immune,hitAt:c.hitAt??null};')
anchor='dodge,fog:!!c.fog,contactLead,shotActor:c});'
sub(anchor,anchor+'qaControl.bodyActive=null;')
anchor="for(const e of repairFeedback.visible(defenseClock.now(),onlyRoom)){"
sub(anchor,anchor+"qaControl.repairs.push({stage:e.stage,target:e.target,room:e.targetRoom,point:project(e.targetPoint),source:e.source?{room:e.source.room,slot:e.source.slot,point:project(e.source.point)}:null,age:e.age,receipts:e.receipts});")
anchor='for(const cue of KitchenFrostState8.layout(frostEntries,sceneTop,sceneBottom))KitchenFrostState8.paint(g,cue);'
if A.candidate:anchor='for(const cue of frostCues)KitchenFrostState8.paint(g,cue);'
sub(anchor,anchor.replace('KitchenFrostState8.paint(g,cue);','{KitchenFrostState8.paint(g,cue);qaControl.frost.push({id:s.cats.indexOf(cue.actor),root:cue.root,rect:cue.rect,source:cue.source});}'))
if A.candidate:
 anchor='KitchenManualControl11.paint(g,cue);'
 sub(anchor,anchor+'qaControl.netCues.push({id:s.cats.indexOf(c),root:cue.root,rect:cue.rect,alpha:cue.alpha,stroke:cue.stroke,segments:cue.segments,actual:qaControl.lastNetStroke});')
anchor="g.translate(0,pageOffset);g.fillStyle='#f3eddf';g.fillRect(0,0,360,viewH);"
sub(anchor,anchor+"qaControl={labels:[],bodies:[],frost:[],repairs:[],netCues:[]};")
sub('g.restore();env.frame(draw);',"qaControl.page=page;qaControl.room=room;qaControl.clock=clock;qaControl.now=defenseClock.now();qaControl.paused=scenePaused;qaControl.t=s.t;qaControl.state=JSON.parse(JSON.stringify(s));qaControl.targets=buttons.map(b=>({x:b.x,y:b.y+pageOffset,w:b.w,h:b.h,custom:!!b.hit}));g.restore();env.frame(draw);")
parts=re.findall(r'<script(?:\s[^>]*)?>(.*?)</script>',html,re.S)
fixture=json.loads(subprocess.check_output(['node','-e',"const fs=require('fs'),vm=require('vm');vm.runInNewContext(fs.readFileSync(0,'utf8'),{console});"],input=parts[0]+'\n'+parts[1]+'\n'+(D/'control-fixtures.js').read_text(),text=True))
probeHTML=entry.replace(screen,probe,1)
HOOK=r"""(()=>{
 const C=CanvasRenderingContext2D.prototype,ft=C.fillText,di=C.drawImage,bp=C.beginPath,mt=C.moveTo,lt=C.lineTo,st=C.stroke;let path=[];window.qaControl={labels:[],bodies:[],frost:[],repairs:[],netCues:[]};window.qaControlTouch=[];
 const main=g=>g.canvas===document.querySelector('canvas'),pos=(g,x,y)=>{const m=g.getTransform(),k=360/g.canvas.width;return [(m.a*x+m.c*y+m.e)*k,(m.b*x+m.d*y+m.f)*k]};
 C.fillText=function(t,x,y,...a){if(main(this)){const q=pos(this,x,y),m=this.getTransform(),w=Math.min(this.measureText(t).width,a[0]??Infinity)*Math.abs(m.a)*360/this.canvas.width;qaControl.labels.push({t:String(t),x:q[0]+(this.textAlign==='center'?0:['end','right'].includes(this.textAlign)?-w/2:w/2),y:q[1]})}return ft.call(this,t,x,y,...a)};
 C.drawImage=function(im,...a){if(main(this)&&a.length===8&&qaControl.bodyActive){const key=Object.keys(assets).find(k=>assets[k]===im);const q=pos(this,a[4],a[5]),r=pos(this,a[4]+a[6],a[5]+a[7]);qaControl.bodies.push({...qaControl.bodyActive,key,source:a.slice(0,4),rect:[Math.min(q[0],r[0]),Math.min(q[1],r[1]),Math.abs(r[0]-q[0]),Math.abs(r[1]-q[1])]});}return di.call(this,im,...a)};
 C.beginPath=function(...a){if(main(this))path=[];return bp.call(this,...a)};C.moveTo=function(x,y){if(main(this))path.push(['M',x,y]);return mt.call(this,x,y)};C.lineTo=function(x,y){if(main(this))path.push(['L',x,y]);return lt.call(this,x,y)};C.stroke=function(...a){if(main(this)&&this.strokeStyle==='#e4bc79')qaControl.lastNetStroke={path:path.slice(),alpha:this.globalAlpha,width:this.lineWidth,color:this.strokeStyle};return st.call(this,...a)};
 document.addEventListener('pointerup',e=>qaControlTouch.push({trusted:e.isTrusted,type:e.pointerType}),true);
})();"""
RECORD=r"""(()=>{window.qaControlEvents=[];const cp=x=>JSON.parse(JSON.stringify(x));
 for(const [name,method] of [['net','action'],['chill','invokeGuardian']]){
 const old=Rules[method];Rules[method]=function(s,i,k,...args){
 if(k!==name)return old.call(this,s,i,k,...args);const before=cp(s),clock=qaControl.clock,now=qaControl.now;
 const ok=old.call(this,s,i,k,...args);qaControlEvents.push({name,room:i,ok,before,after:cp(s),clock,now});return ok;
 };}
})();"""
URL='http://manual-controls.invalid/play.html';CHROME=ROOT/'R49-browser-test/chrome-headless-shell-linux64/chrome-headless-shell'
def run(br,w):
 h=568 if w==320 else 844;p=br.new_page(viewport={'width':w,'height':h},device_scale_factor=2,is_mobile=True,has_touch=True)
 cd=p.context.new_cdp_session(p);cd.send('Emulation.setSafeAreaInsetsOverride',{'insets':{'top':44,'right':4,'bottom':34,'left':4}})
 r={'width':w,'candidate':A.candidate,'actions':[],'samples':[],'errors':[],'pass':False}
 p.route('**/*',lambda q:q.fulfill(status=200,content_type='text/html;charset=utf-8',body=probeHTML) if q.request.url==URL else q.abort())
 p.add_init_script(HOOK);p.add_init_script("if(localStorage.getItem('kitchen-room-v1')===null)localStorage.setItem('kitchen-room-v1',"+json.dumps(json.dumps(fixture['initial'],ensure_ascii=False,separators=(',',':')))+");")
 p.on('pageerror',lambda e:r['errors'].append(str(e)))
 try:
  p.goto(URL,wait_until='domcontentloaded');p.wait_for_function('Object.values(assets).every(a=>a.naturalWidth)',timeout=25000);origin=datetime(2026,1,1,tzinfo=timezone.utc);p.clock.install(time=origin);p.clock.pause_at(origin+timedelta(seconds=1));p.clock.run_for(100);p.evaluate(RECORD)
  box=p.locator('canvas').bounding_box();scale=box['width']/360
  f=lambda:p.evaluate('qaControl')
  def tick(ms):p.clock.run_for(ms)
  def tap(x,y,name,ms=22):
   p.touchscreen.tap(box['x']+x*scale,box['y']+y*scale);r['actions'].append(name);tick(ms);assert p.evaluate('qaControlTouch.at(-1)')=={'trusted':True,'type':'touch'}
  def label(t,prefix=False,ms=22):
   q=[v for v in f()['labels'] if v['t'].startswith(t)] if prefix else [v for v in f()['labels'] if v['t']==t]
   assert q,(t,[v['t'] for v in f()['labels']]);v=q[-1];tap(v['x'],v['y']-4,t,ms)
  def gate():
   q=f()['gate'];tap(q['x'],q['y'],'actual gate control')
  def snap(tag):
   q=f();r['samples'].append({k:q[k] for k in ['clock','now','t','page','paused','bodies','frost','repairs','netCues','gate','chef','devices'] if k in q}|{'tag':tag,'stateSHA':stateSHA(q['state'])});return q
  label('继续守厨房');assert f()['page']=='workshop' and stateSHA(f()['state'])==stateSHA(fixture['initial']),('initial',f()['state']['t'])
  gate();label('兜网打断',prefix=True,ms=16);net0=snap('net immediate')
  events=p.evaluate('qaControlEvents');assert len(events)==1 and events[0]['name']=='net' and events[0]['ok']
  assert stateSHA(events[0]['before'])==stateSHA(fixture['initial']) and stateSHA(events[0]['after'])==stateSHA(fixture['afterNet']) and stateSHA(net0['state'])==stateSHA(fixture['afterNet'])
  if A.candidate:
   assert len(net0['netCues'])==1 and net0['netCues'][0]['id']==fixture['netId'],net0['netCues']
   nb=next(b for b in net0['bodies'] if b['id']==fixture['netId']);assert nb['pose']==3 and nb['root']==net0['netCues'][0]['root']
   cue=net0['netCues'][0];assert cue['actual']['path']==[[('M' if j==0 else 'L'),*pt] for seg in cue['segments'] for j,pt in enumerate(seg)] and cue['actual']['color']=='#e4bc79'
   # Existing repair ledger uses true recipient and exact unique source slots.
   netRepair=[e for e in net0['repairs'] if e['stage']=='manual-net'];assert len(netRepair)==2,netRepair
   for e in netRepair:
    want=('chef',4,0) if e['target']=='chef' else ('door',5,1)
    assert (e['target'],e['receipts'][0]['gain'],e['source']['slot'])==want
    assert e['point']==net0['chef' if e['target']=='chef' else 'gate']
    assert e['source']['point']==net0['devices'][want[2]]['point']
  else:
   assert not net0['netCues'] and not any(e['stage']=='manual-net' for e in net0['repairs'])
   assert next(b for b in net0['bodies'] if b['id']==fixture['netId'])['pose']!=3
  # Freeze actual active clock and same paint immediately after action.
  label('暂停');p0=snap('net paused');tick(650);p1=snap('net paused wall650');assert p0['now']==p1['now'] and p0['state']==p1['state'] and p0['netCues']==p1['netCues'] and p0['repairs']==p1['repairs'] and p0['bodies']==p1['bodies']
  label('继续守厨房');tick(100);net1=snap('net resumed');tick(240);late=snap('net late')
  if A.candidate:
   assert next(b for b in net1['bodies'] if b['id']==fixture['netId'])['pose']==3
   assert not late['netCues'] and not any(e['stage']=='manual-net' for e in late['repairs']) and next(b for b in late['bodies'] if b['id']==fixture['netId'])['pose']!=3
  else:assert next(b for b in late['bodies'] if b['id']==fixture['netId'])['pose']==3
  # Second actual room action in same committed beat. Net actor is now stun4.
  gate();label('霜息',prefix=True,ms=16);chill0=snap('chill immediate')
  events=p.evaluate('qaControlEvents');assert len(events)==2 and events[1]['name']=='chill' and events[1]['ok']
  assert stateSHA(events[1]['before'])==stateSHA(fixture['afterNet']) and stateSHA(events[1]['after'])==stateSHA(fixture['afterChill']) and stateSHA(chill0['state'])==stateSHA(fixture['afterChill'])
  assert {v['id'] for v in chill0['frost']}==set(fixture['chillIds']),chill0['frost']
  if A.candidate:
   assert {q['id'] for q in chill0['bodies'] if q['pose']==3}==set(fixture['chillIds']),chill0['bodies']
   assert not chill0['netCues'] and not any(e['stage']=='manual-net' for e in chill0['repairs'])
  else:assert next(b for b in chill0['bodies'] if b['id']==fixture['netId'])['pose']==3
  tick(130);snap('chill +130ms')
  label('暂停');ch0=snap('chill paused');tick(650);ch1=snap('chill paused wall650');assert ch0['now']==ch1['now'] and ch0['state']==ch1['state'] and ch0['frost']==ch1['frost'] and ch0['bodies']==ch1['bodies']
  # Save/exit/reload clears only transient new presentation; state stays exact.
  saved=p.evaluate("localStorage.getItem('kitchen-room-v1')");label('保存并返回标题');assert f()['page']=='title' and p.evaluate("localStorage.getItem('kitchen-room-v1')")==saved
  preReload=sum(v['trusted'] and v['type']=='touch' for v in p.evaluate('qaControlTouch'))
  p.reload(wait_until='domcontentloaded');p.wait_for_function('Object.values(assets).every(a=>a.naturalWidth)',timeout=25000);p.clock.install(time=origin);p.clock.pause_at(origin+timedelta(seconds=1));tick(100);assert p.evaluate("localStorage.getItem('kitchen-room-v1')")==saved
  label('继续守厨房');reloaded=snap('actual reload');assert stateSHA(reloaded['state'])==stateSHA(fixture['afterChill']) and not reloaded['netCues'] and not reloaded['repairs'] and not reloaded['frost']
  r['events']=[{'name':v['name'],'room':v['room'],'ok':v['ok'],'beforeSHA':stateSHA(v['before']),'afterSHA':stateSHA(v['after']),'clock':v['clock'],'now':v['now']} for v in events]
  r['savedSHA']=sha(saved);r['trustedTouches']=preReload+sum(v['trusted'] and v['type']=='touch' for v in p.evaluate('qaControlTouch'))
  r['pass']=r['trustedTouches']==len(r['actions']) and not r['errors']
 except Exception as e:
  r.update(error=str(e)[:1500],traceback=traceback.format_exc()[-2000:]); 
  try:r['last']={k:v for k,v in f().items() if k!='state'}
  except Exception:pass
 finally:p.close()
 return r
assert A.log.resolve().parent==D
with A.log.open('x',encoding='utf8') as log:
 def emit(v):log.write(json.dumps(v,ensure_ascii=False)+'\n');log.flush()
 emit({'kind':'source','expected':expected,'screen':sha(screen),'entry':sha(entry),'candidate':A.candidate,'fixture':fixture})
 with sync_playwright() as pw:
  br=pw.chromium.launch(executable_path=str(CHROME),args=['--no-sandbox','--disable-cache','--disable-gpu-shader-disk-cache'])
  try:
   for w in ([A.width] if A.width else [320,390]):
    r=run(br,w);emit(r);print(w,r['pass'],[(s['tag'],s['clock'],len(s['netCues']),len(s['repairs']),len(s['frost'])) for s in r['samples']],r.get('error',''),flush=True)
  finally:br.close()
