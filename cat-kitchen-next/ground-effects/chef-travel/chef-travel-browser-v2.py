"""Actual fresh native pursuit/seat/migration, exact Stage6 source (no media).
Diagnostic fixed 20ms RAF timestamps; real rules continue, no direct state
mutation, forced routes, HP/wallet or outcomes. Records numeric Canvas mirror,
source frame and authoritative route trace only, not screenshots/pixel reads.
"""
from pathlib import Path
import argparse,hashlib,json,runpy,re,traceback,math,collections
from playwright.sync_api import sync_playwright
P=argparse.ArgumentParser();P.add_argument('--candidate',action='store_true');P.add_argument('--width',type=int,choices=[320,390]);P.add_argument('--map',type=int,choices=[0,9,18]);P.add_argument('--log',required=True,type=Path);A=P.parse_args()
D=Path(__file__).resolve().parent;ROOT=D.parents[2];N=ROOT/'kitchen-next-20261203';R=ROOT/'R50-restored-clean';C=N/'restore-git-ui-8f2ad82';G=N/'restore-git-game-22c99c9';U=N/'restore-git-release-fbe67f5'
sha=lambda x:hashlib.sha256(x if isinstance(x,bytes) else x.encode()).hexdigest();js=lambda x:json.dumps(x,ensure_ascii=False,separators=(',',':'));jsha=lambda x:sha(js(x))
html,meta,sources=runpy.run_path(str(U/'assemble-release.py'))['build_sources'](R,C,U,game=G)
assert (meta['screenSHA256'],meta['rulesSHA256'],meta['entrySHA256'],meta['hostSHA256'],meta['nativeSHA256'])==('1518d9c41f9eac01e6410f8005646763339bb8b3855efa4bd4eb5b903c5b9fea','7537a8f6e987cffa7710d91b419e00c2a67ee67d83ffef019a06b5672eff7de9','be7598500358c230dc8313f8b62c15c7e8abe70ce87926c661ce871c7442b9b8','4fce83a029913d0f824338d9fc5f769b606e49121b5670a50560d56d1aea41b2','ed54f25576af07ec35a46275db41c72c14101bba7efe4b987411aaa5c14e7fa9')
old=sources['screen'];src=runpy.run_path(str(D/'r50-chef-travel-bridge.py'))['adapt_screen'](old,(D/'chef-travel-facing.js').read_text()) if A.candidate else old;entry=sha(html.replace(old,src,1));probe=src
def edit(a,b):
 global probe
 assert probe.count(a)==1,a[:100];probe=probe.replace(a,b,1)
edit('function draw(now){','function draw(now){now=qaTrip.step();')
mark='const project=overviewCamera(),z=project.z;\n  stageClip(()=>{\n   projectedCorridor(project);';edit(mark,"const project=overviewCamera(),z=project.z;qaTrip.lobby={time:f.time,owners:f.owners,chaser:f.chaser,player:f.player,nodes:activeLayout.nodes.map(project),worldNodes:activeLayout.nodes,links:activeLayout.links,rooms:worlds.map(w=>project({x:w.x+w.w/2,y:w.y+w.h/2})),penaltyFood:f.penaltyFood,penaltyHp:f.penaltyHp};\n  stageClip(()=>{\n   projectedCorridor(project);")
mark='const f=Math.min(1,clock/1000),tr=s.trail.travel,player=tr?R.retreatPosition(s,f):null,scout=R.trailScoutPosition(s,f),actors=[];';edit(mark,mark+"if(tr&&player)qaTrip.travel={f,t:s.t,at:tr.at,next:tr.next,goal:tr.goal,progress:tr.progress,hp:tr.hp,from:tr.from,to:tr.to,startedAt:tr.startedAt,elapsed:tr.elapsed,arrived:tr.arrived,locked:tr.locked,catchDamage:tr.catchDamage,trace:tr.trace,world:player,foot:project(player),scout:scout??null,z,clip:[0,sceneTop,360,sceneBottom-sceneTop],nodes:activeLayout.nodes.map(project),worldNodes:activeLayout.nodes,links:activeLayout.links,rooms:worlds.map((w,i)=>({gate:w.gate,gateScreen:project(w.gate),center:project({x:w.x+w.w/2,y:w.y+w.h/2}),door:s.rooms[i].door})),occupancy:s.trail.occupancy};")
pat=r"chefMotion\(hurt\?2:1,v\.x,v\.y,size,s\.record\.outfit\|\|0,'walk',s\.t\*1000\+clock,[^;]+\);";found=re.findall(pat,probe);assert len(found)==1,found;call=found[0];edit(call,"qaTrip.bodyActive=true;"+call+"qaTrip.bodyActive=false;")
mark="function chefMotion(pose,x,foot,size,preview=s.record.outfit||0,mode='idle',age=0,face=1,moving=false){";edit(mark,mark+"if(qaTrip.bodyActive)qaTrip.motion={pose,x,foot,size,preview,mode,age,face,moving};")
mark='const r=s.rooms[room],world=worlds[room],project=camera(room);';edit(mark,mark+"qaTrip.cook=project(world.chef);")
mark='g.restore();env.frame(draw);';edit(mark,"qaTrip.ui={page,room,t:s.t,clock,phase,map:s.map,player:s.player,status:s.status,record:s.record,trail:s.trail,rooms:s.rooms.map(r=>({door:r.door,hp:r.hp,food:r.food,slots:r.slots})),targets:buttons.map(b=>({x:b.x,y:b.y,w:b.w,h:b.h,custom:!!b.hit})),raw:JSON.stringify(s),saved:localStorage.getItem('kitchen-room-v1'),drawer:sceneDrawer?{kind:sceneDrawer.kind,slot:sceneDrawer.slot}:null,paused:scenePaused};if(qaTrip.active&&qaTrip.travel)qaTrip.finish();"+mark)
html=html.replace(old,probe,1)
HOOK=r"""(()=>{
 const p=CanvasRenderingContext2D.prototype,fr=p.fillRect,ft=p.fillText,di=p.drawImage,P=Array.prototype.push;let tick=0;
 window.qaTrip={active:false,id:0,labels:[],arts:[],gates:[],draws:0,frames:[],touches:[],bodyActive:false,step:()=>tick+=20};
 const q=qaTrip,main=g=>g.canvas===document.querySelector('canvas');
 const pos=(g,x,y)=>{const m=g.getTransform(),k=360/g.canvas.width;return [(m.a*x+m.c*y+m.e)*k,(m.b*x+m.d*y+m.f)*k];};
 q.finish=()=>P.call(q.frames,{id:q.id,travel:q.travel,motion:q.motion,body:q.arts,gates:q.gates,ui:q.ui});
 p.fillRect=function(x,y,w,h){if(main(this)&&x===0&&y===0&&w===this.canvas.width&&h===this.canvas.height){q.id++;q.labels=[];q.arts=[];q.gates=[];q.draws=0;q.travel=null;q.motion=null;q.lobby=null;}return fr.call(this,x,y,w,h);};
 p.fillText=function(t,x,y,...a){if(main(this)){const v=pos(this,x,y),m=this.getTransform(),w0=Math.min(this.measureText(t).width,a[0]??Infinity)*Math.abs(m.a)*360/this.canvas.width;P.call(q.labels,{t:String(t),x:v[0]+(this.textAlign==='center'?0:['end','right'].includes(this.textAlign)?-w0/2:w0/2),y:v[1]});}return ft.call(this,t,x,y,...a)};
 p.drawImage=function(im,...a){if(main(this)&&a.length===8&&typeof assets!=='undefined'){
  const order=++q.draws;
  if(q.bodyActive||q.active&&im===assets.gateArt){const m=this.getTransform(),a0=pos(this,a[4],a[5]),a1=pos(this,a[4]+a[6],a[5]+a[7]),key=Object.keys(assets).find(k=>assets[k]===im)||'?',b={key,source:a.slice(0,4),rect:[Math.min(a0[0],a1[0]),Math.min(a0[1],a1[1]),Math.abs(a1[0]-a0[0]),Math.abs(a1[1]-a0[1])],sign:Math.sign(m.a),matrix:[m.a,m.b,m.c,m.d,m.e,m.f],order};if(q.bodyActive)P.call(q.arts,b);else P.call(q.gates,b);}
 }return di.call(this,im,...a)};
 document.addEventListener('pointerup',e=>P.call(q.touches,{trusted:e.isTrusted,type:e.pointerType}),true);
})();"""
URL='http://stage7-chef-travel.invalid/play.html';CHROME=ROOT/'R49-browser-test/chrome-headless-shell-linux64/chrome-headless-shell'
def oracle(trace,f):
 # Mirrors the authoritative Trail.position interval choice (not whole trace
 # delta or future route). Unknown/boundary/held never invents motion.
 if len(trace)<2:return ('unknown',None)
 if f<=trace[0]['t']:return ('hold',None)
 for i in range(1,len(trace)):
  a,b=trace[i-1],trace[i]
  if f<=b['t']:
   dx=b['x']-a['x'];dy=b['y']-a['y'];
   if b['t']<=a['t'] or math.hypot(dx,dy)<=1e-7:return ('hold',None)
   return ('horizontal',(-1 if dx<0 else 1)) if abs(dx)>1e-7 else ('vertical',None)
 return ('hold',None)
def compact(v,tag,epoch):
 t=v['travel'];u=v['ui'];m=v['motion'];kind,sign=oracle(t['trace'],t['f']);return {'tag':tag,'epoch':epoch,'frame':v['id'],'map':u['map'],'t':t['t'],'f':t['f'],'status':u['status'],'trace':t['trace'],'world':t['world'],'screen':t['foot'],'at':t['at'],'next':t['next'],'goal':t['goal'],'progress':t['progress'],'from':t['from'],'to':t['to'],'elapsed':t['elapsed'],'arrived':t['arrived'],'hp':t['hp'],'catchDamage':t['catchDamage'],'scout':t['scout'],'motion':m,'draws':v['body'],'gatesSHA':jsha(v['gates']),'stateSHA':sha(u['raw']),'savedSHA':sha(u['saved']) if u['saved'] else None,'targetsSHA':jsha(u['targets']),'segment':kind,'expectedFace':sign}
def run(br,w,mapid):
 h=568 if w==320 else 844;p=br.new_page(viewport={'width':w,'height':h},device_scale_factor=2,has_touch=True);out={'kind':'case','variant':'candidate' if A.candidate else 'baseline','viewport':[w,h],'map':mapid,'frames':[],'actions':[],'snaps':[],'errors':[],'pass':False};epoch=0;touches=[]
 p.route('**/*',lambda r:r.fulfill(status=200,content_type='text/html;charset=utf-8',body=html) if r.request.url==URL else r.abort());p.add_init_script(HOOK);p.on('pageerror',lambda e:out['errors'].append(str(e)))
 try:
  def boot(reload=False):
   nonlocal epoch
   if reload:touches.extend(p.evaluate('qaTrip.touches'));p.reload(wait_until='load');epoch+=1
   else:p.goto(URL,wait_until='load')
   p.wait_for_function('Object.values(assets).every(a=>a.naturalWidth)');p.clock.install();p.clock.pause_at(p.evaluate('Date.now()/1000')+.25);p.clock.run_for(100)
  boot();box=p.locator('canvas').bounding_box();sc=box['width']/360
  def f():return p.evaluate('({labels:qaTrip.labels,ui:qaTrip.ui,lobby:qaTrip.lobby,travel:qaTrip.travel,cook:qaTrip.cook,motion:qaTrip.motion})')
  def tick(ms):p.clock.run_for(ms)
  def next_frame():
   before=p.evaluate('qaTrip.id')
   for _ in range(6):
    tick(8);after=p.evaluate('qaTrip.id')
    if after>before:assert after==before+1;return
   raise AssertionError('no next frame')
  def until_travel(t,frac):
   for _ in range(400):
    v=f().get('travel');assert v
    if v['t']>t or v['t']==t and v['f']>=frac-1e-7:return
    if v['t']<t-1 or v['t']==t-1 and v['f']<.75:tick(80)
    else:next_frame()
   raise AssertionError('travel target did not advance')
  def tap(x,y,label,ms=34):p.touchscreen.tap(box['x']+x*sc,box['y']+y*sc);out['actions'].append({'label':label,'xy':[x,y],'t':f()['ui']['t'],'epoch':epoch});tick(ms)
  def label(text,ms=34):
   ls=[z for z in f()['labels'] if z['t']==text];assert ls,(text,[x['t'] for x in f()['labels']]);q=ls[-1];tap(q['x'],q['y']-4,text,ms)
  def names():return [x['t'] for x in f()['labels']]
  def emit_frames(tag):
   raw=p.evaluate('qaTrip.active=false;qaTrip.frames');out['frames'].extend(compact(v,tag,epoch) for v in raw)
  def capture(tag,action=None,ms=100):
   p.evaluate('qaTrip.frames=[];qaTrip.active=true');
   if action:action()
   tick(ms);emit_frames(tag)
  def snap(tag):
   u=f()['ui'];q={'tag':tag,'epoch':epoch,'map':u['map'],'t':u['t'],'status':u['status'],'page':u['page'],'player':u['player'],'trail':u['trail'],'rooms':u['rooms'],'rawSHA':sha(u['raw']),'savedSHA':sha(u['saved']) if u['saved'] else None,'lobby':f().get('lobby')};out['snaps'].append(q);return q
  label('开始守灶');label('追香巡灶')
  for _ in range(9 if mapid else 0):label('›' if mapid==9 else '‹')
  label('新手');label('选房入座');assert f()['ui']['page']=='mapSelect' and f()['ui']['map']==mapid
  if '全览' in names():label('全览')
  # Actual pursuit before selecting the currently unoccupied room. No direct
  # lobby/rule changes; first caught penalty is part of the real entry.
  for _ in range(120):
   v=f()['lobby']
   if v and v['time']>=4.1-1e-7 and v['chaser']['active']:break
   if v and v['time']>3.8:next_frame()
   else:tick(120)
  v=f()['lobby'];assert v and v['chaser']['active'] and v['time']>=4;out['pursuit']={'time':v['time'],'owners':v['owners'],'chaser':v['chaser'],'penaltyFood':v['penaltyFood'],'penaltyHp':v['penaltyHp']};free=[i for i,u in enumerate(v['owners']) if not u];prefer=1 if w==320 else 0;source=next((i for i in free if i%2==prefer),free[0]);q=v['rooms'][source];tap(q['x'],q['y'],'actual pursuit free room'+str(source))
  for _ in range(46):
   if f()['ui']['page']=='workshop':break
   tick(100)
  assert f()['ui']['page']=='workshop' and f()['ui']['player']==source,(source,f()['ui']);next_frame();before=snap('actual pursuit and seat');assert before['trail']['entryFoodLost']>=0 and before['trail']['entryHpLost']>=0
  r=before['rooms'][source];health=[x for x in f()['labels'] if x['t']==str(r['hp'])+'/65' and x['y']<60];assert health;tap(health[0]['x'],health[0]['y']-4,'actual chef HP header');text=next(x for x in names() if x.startswith('撤离厨房 · '));label(text);label('确认撤离',ms=16);assert f()['ui']['page']=='district' and f()['travel'];after=snap('actual withdrawal');assert before['rooms'][source]['food']-after['rooms'][source]['food']==12
  if '全览' in names():label('全览',16)
  # Let actual first trace reach the old public gate, and hold there. Makes
  # the held end-of-trace vs net movement defect visible without changing HP.
  p.evaluate('qaTrip.frames=[];qaTrip.active=true');until_travel(after['t']+2,.2);emit_frames('outward then hold')
  assert f()['travel'],f()['ui'];hold=snap('actual public gate beat');dest=next(i for i,v in enumerate(f()['travel']['occupancy']) if i!=source and v=='vacant')
  # True camera rail touch in flight: zoom then fit, without changing target.
  q=f()['travel'];goal=q['goal'];capture('zoom and fit',lambda:label('＋',16),ms=80)
  assert f()['travel']['goal']==goal
  if '全览' in names():capture('zoom return fit',lambda:label('全览',16),ms=80)
  until_travel(after['t']+2,.7)
  # Representative real mid-travel save/reload when a real rule trace exists.
  if mapid==9 and w==390:
   pre=snap('pre reload trace');label('暂停');label('保存并返回标题');oldsave=p.evaluate("localStorage.getItem('kitchen-room-v1')");boot(True);assert f()['ui']['page']=='title' and p.evaluate("localStorage.getItem('kitchen-room-v1')")==oldsave;capture('reload real travel',lambda:label('继续守厨房',16),ms=120);assert f()['travel'];until_travel(after['t']+2,.6);snap('actual reload and resume')
  # Real reserve click. Preserve actual route/scout/collision and arrival.
  v=f()['travel'];q=v['rooms'][dest]['center'];p.evaluate('qaTrip.frames=[];qaTrip.active=true');tap(q['x'],q['y'],'actual reserve room'+str(dest),16);assert f()['travel']['to']==dest
  for _ in range(120):
   if f()['ui']['page']=='workshop' or f()['ui']['status']!='live':break
   tick(96)
  emit_frames('actual reserve route');assert f()['ui']['page']=='workshop' and f()['ui']['player']==dest,(dest,f()['ui']);end=snap('actual migrated seat');assert end['trail']['movesUsed']==1 and end['trail'].get('travel') is None;out.update(fromRoom=source,toRoom=dest,fee=12,arrivalT=end['t'])
  if mapid==9 and w==390:label('总图');label('回己灶');assert f()['ui']['player']==dest and f()['ui']['page']=='workshop';snap('actual return own migrated room')
  touches.extend(p.evaluate('qaTrip.touches'));assert len(touches)==len(out['actions']) and all(q['trusted'] and q['type']=='touch' for q in touches);out['trustedTouch']=len(touches);out['pass']=not out['errors']
 except Exception as e:out.update(error=str(e)[:1800],traceback=traceback.format_exc()[-1800:])
 finally:p.close()
 c=collections.Counter();
 for v in out['frames']:
  c[v['segment']]+=1;m=v['motion'];ds=v['draws'];sign=v['expectedFace'];
  if v['segment']=='horizontal':c['left' if sign==-1 else 'right']+=1
  if m:
   if sign and m['face']!=sign:c['wrongFace']+=1
   if v['segment'] in ('horizontal','vertical','hold') and m['moving']!=(v['segment']!='hold'):c['wrongMoving']+=1
   if sign and m['pose']==1:
    for q in ds:
     if q['key']=='chefMotion41' and q['sign']!=sign:c['wrongWalkMirror']+=1
 out['coverage']=dict(c);return out
assert A.log.resolve().parent==D and A.log.suffix=='.jsonl'
with A.log.open('x',encoding='utf8') as fp:
 def emit(d):fp.write(js(d)+'\n');fp.flush()
 emit({'kind':'source','lock':meta,'actualScreen':sha(src),'actualEntry':entry,'probeSHA':sha(probe+HOOK),'diagnosticCadence':20,'notPerf':True})
 with sync_playwright() as pw:
  br=pw.chromium.launch(executable_path=str(CHROME),args=['--no-sandbox','--disable-dev-shm-usage','--disk-cache-size=1','--media-cache-size=1'])
  try:
   for w in ([A.width] if A.width else (320,390)):
    for k in ([A.map] if A.map is not None else [0,9,18]):
     q=run(br,w,k);emit(q);print(w,k,q['pass'],q.get('fromRoom'),q.get('toRoom'),q['coverage'],q.get('error',''),flush=True)
  finally:br.close()
