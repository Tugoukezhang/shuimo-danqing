"""Native exact four-module R50 night door-order audit. No screenshots or media writes.
Observe actual source/destination draws and actual runtime positions, not injected state."""
from pathlib import Path
import argparse,hashlib,json,runpy,re,traceback
from playwright.sync_api import sync_playwright
P=argparse.ArgumentParser();P.add_argument('--candidate',action='store_true');P.add_argument('--offscreen',action='store_true');P.add_argument('--log',required=True,type=Path);P.add_argument('--width',type=int,choices=(320,390));P.add_argument('--case',choices=('tunnel','open','retreat'));A=P.parse_args()
D=Path(__file__).resolve().parent;ROOT=D.parents[1];BASE=ROOT/'R50-restored-clean';CHECK=ROOT/'kitchen-next-20261203/restore-git-4a2830f'
sha=lambda x:hashlib.sha256(x.encode() if isinstance(x,str) else x).hexdigest()
COMBAT=ROOT/'kitchen-next-20261203/combat-stage2-final'
html,meta=runpy.run_path(str(COMBAT/'assemble-combat.py'))['build'](BASE,CHECK,COMBAT)
assert meta['screenSHA256']=='864898d9a67344ad5076b1e00cccc057f96ee8ab43857efb9d82c8ac572d68d7' and meta['rulesSHA256']=='a93153ecd1dfaeeec048f2a91d7c8b82a37f535b30387216c59dfeacb74f3ff5' and meta['entrySHA256']=='e96770c19638a7d6ee7db4ce0133747be3a6ef41747c672c18b5e53a3c3441a0'
parts=re.findall(r'<script(?:\s[^>]*)?>(.*?)</script>',html,re.S);old=next(x for x in parts if sha(x)==meta['screenSHA256']);src=old
entry=sha(html.replace(old,src,1));probe=src
def sub(a,b):
 global probe
 assert probe.count(a)==1,a
 probe=probe.replace(a,b,1)
mark='const camera=nightCamera(n,focus,p,height),{sx,sy,ox,oy,scale,project}=camera;'
sub(mark,mark+"""qaDoor.night={kind:n.kind,time:n.time,hp:n.hp,food:n.food,at:n.at,next:n.next,goal:n.goal,progress:n.progress,result:n.result,zoom:!!n.zoom,guard:n.guard,paw:n.paw,dash:n.dash,p:{...p},foot:project(p),sx,sy,portrait:!!project.portrait49,z:scale,clip:[0,54,360,footer-54],nodes:activeLayout.nodes.map(project),worldNodes:activeLayout.nodes,rooms:worlds.map((w,i)=>({gate:w.gate,gateScreen:project(w.gate),center:project({x:w.x+w.w/2,y:w.y+w.h/2}),door:n.rooms[i].door,tunnel:!!n.rooms[i].tunnel,looted:!!n.rooms[i].looted})),event:n.event};""")
# Keep exact true original descriptor with portrait/stretch and shake information.
mark='const leaf=zoom*(project.portrait49?11:10),doorH=zoom*(project.portrait49?33:28),shake=actual?(doorGroup?.hit?sign*KitchenImpactLead.rebound(clock)*zoom*1.1:0):Math.sin(age*Math.PI*5)*flash*zoom*1.1;'
sub(mark,mark+"""qaDoor.descriptors.push({room:i,door:r.door,paintedDoor,closed,cell:closed?(paintedDoor<=36?1:0):2,rect:[b.x-leaf+shake,b.y+9*zoom-doorH,2*leaf,doorH],gate:b,z:zoom,portrait:!!project.portrait49,shake});""")
mark="body(n.kind,nightPose,bp.x,bp.y,catSize,lastNightFace,moving,{age:n.time*1000,actionAge,hitAge:injured?Math.max(0,(.4-(n.hitUntil-n.time))*1000):undefined,dodge:Math.sin(Math.PI*(n.stepAside||0)/.6)});"
sub(mark,"qaDoor.bodyActive={actor:'nightCat',foot:bp,size:catSize,face:lastNightFace,moving};"+mark+"qaDoor.bodyActive=null;")
# Additional real migration renderer observations; no changes to route.
mark="const project=overviewCamera(),z=project.z;\n  stageClip(()=>{\n   projectedCorridor(project);"
sub(mark,"const project=overviewCamera(),z=project.z;qaDoor.lobby={nodes:activeLayout.nodes.map(project),rooms:worlds.map(w=>project({x:w.x+w.w/2,y:w.y+w.h/2}))};\n  stageClip(()=>{\n   projectedCorridor(project);")
mark='const f=Math.min(1,clock/1000),tr=s.trail.travel,player=tr?R.retreatPosition(s,f):null,scout=R.trailScoutPosition(s,f),actors=[];'
sub(mark,mark+"""if(tr&&player)qaDoor.travel={f,t:s.t,at:tr.at,next:tr.next,goal:tr.goal,progress:tr.progress,hp:tr.hp,from:tr.from,to:tr.to,trace:tr.trace,point:player,foot:project(player),scout:scout??null,scoutFoot:scout?project(scout):null,z,clip:[0,sceneTop,360,sceneBottom-sceneTop],rooms:worlds.map((w,i)=>({gate:w.gate,gateScreen:project(w.gate),center:project({x:w.x+w.w/2,y:w.y+w.h/2}),door:s.rooms[i].door})),nodes:activeLayout.nodes.map(project),worldNodes:activeLayout.nodes,occupancy:s.trail.occupancy};""")
mark="chefMotion(hurt?2:1,v.x,v.y,size,s.record.outfit||0,'walk',s.t*1000+clock,1,moving);"
sub(mark,"qaDoor.bodyActive={actor:'migratingChef',foot:v,size,face:1,moving};"+mark+"qaDoor.bodyActive=null;")
mark="  const r=s.rooms[room],world=worlds[room],project=camera(room);"
sub(mark,mark+"qaDoor.workshopCook=project(world.chef);")
# Observe the public scout's real draw independently of the migration body.
mark="body('橘猫',moving?1:0,p.x,p.y,size,facing,moving,{age});"
sub(mark,"qaDoor.bodyActive={actor:'scout',foot:p,size,face:facing,moving};"+mark+"qaDoor.bodyActive=null;")
mark="g.restore();env.frame(draw);"
sub(mark,"qaDoor.ui={page,pageOffset,viewH,map:s.map,version:s.layoutVersion,player:s.player,status:s.status,record:s.record,trail:s.trail?{occupancy:s.trail.occupancy,travel:s.trail.travel}:null,rooms:s.rooms.map(r=>({door:r.door,hp:r.hp,food:r.food})),targets:buttons.map(b=>({x:b.x,y:b.y,w:b.w,h:b.h,custom:!!b.hit}))};"+mark)
html=html.replace(old,probe,1)
HOOK=r"""(()=>{
 const p=CanvasRenderingContext2D.prototype,fr=p.fillRect,ft=p.fillText,di=p.drawImage;
 window.qaDoor={id:0,labels:[],leaves:[],body:[],descriptors:[],draws:0};
 const main=g=>g.canvas===document.querySelector('canvas');
 const pos=(g,x,y)=>{const m=g.getTransform(),k=360/g.canvas.width;return [(m.a*x+m.c*y+m.e)*k,(m.b*x+m.d*y+m.f)*k]};
 p.fillRect=function(x,y,w,h){if(main(this)&&x===0&&y===0&&w===this.canvas.width&&h===this.canvas.height)qaDoor={id:qaDoor.id+1,labels:[],leaves:[],body:[],descriptors:[],draws:0};return fr.call(this,x,y,w,h)};
 p.fillText=function(t,x,y,...a){if(main(this)){const q=pos(this,x,y),m=this.getTransform(),w=Math.min(this.measureText(t).width,a[0]??Infinity)*Math.abs(m.a)*360/this.canvas.width;qaDoor.labels.push({t:String(t),x:q[0]+(this.textAlign==='center'?0:['end','right'].includes(this.textAlign)?-w/2:w/2),y:q[1]})}return ft.call(this,t,x,y,...a)};
 p.drawImage=function(im,...a){if(main(this)&&a.length===8&&typeof assets!=='undefined'){
  const order=++qaDoor.draws;
  if(im===assets.gateArt||qaDoor.bodyActive){
   const d0=pos(this,a[4],a[5]),d1=pos(this,a[4]+a[6],a[5]+a[7]),rect=[Math.min(d0[0],d1[0]),Math.min(d0[1],d1[1]),Math.abs(d1[0]-d0[0]),Math.abs(d1[1]-d0[1])];
   const key=Object.keys(assets).find(k=>assets[k]===im)||'?',r={key,source:a.slice(0,4),rect,order,alpha:this.globalAlpha};
   if(im===assets.gateArt){r.cell=Math.round(a[1]/a[3])*2+Math.round(a[0]/a[2]);qaDoor.leaves.push(r)}
   if(qaDoor.bodyActive)qaDoor.body.push({...r,...qaDoor.bodyActive});
  }
 }return di.call(this,im,...a)};
})();"""
URL='http://door.invalid/play.html';chrome=ROOT/'R49-browser-test/chrome-headless-shell-linux64/chrome-headless-shell'
def run(browser,w,case):
 h=568 if w==320 else 844;p=browser.new_page(viewport={'width':w,'height':h},device_scale_factor=2,has_touch=True)
 out={'kind':'case','viewport':[w,h],'case':case,'samples':[],'actions':[],'errors':[],'pass':False}
 p.route('**/*',lambda r:r.fulfill(status=200,content_type='text/html;charset=utf-8',body=html) if r.request.url==URL else r.abort());p.add_init_script(HOOK);p.on('pageerror',lambda e:out['errors'].append(str(e)))
 try:
  p.goto(URL,wait_until='load');p.wait_for_function("Object.values(assets).every(a=>a.naturalWidth)")
  p.clock.install();p.clock.pause_at(p.evaluate('Date.now()/1000')+.25);p.clock.run_for(100)
  box=p.locator('canvas').bounding_box();sc=box['width']/360;out['canvas']=box
  f=lambda:p.evaluate('qaDoor')
  def tick(ms):p.clock.run_for(ms)
  def tap(x,y,name,ms=34):
   p.touchscreen.tap(box['x']+x*sc,box['y']+y*sc);out['actions'].append({'label':name,'xy':[x,y]});tick(ms)
  def label(t,first=False,ms=34):
   q=[v for v in f()['labels'] if v['t']==t];assert q,(t,[v['t'] for v in f()['labels']])
   v=q[0] if first else q[-1];tap(v['x'],v['y']-4,t,ms)
  def snapshot(tag):
   v=f();v['tag']=tag
   # Extract exact real leaf/actor event order at each door, compare source
   # destination against the real original wall descriptor.
   if v.get('travel') and v['body']:
    n=v['travel'];last=max(a['order'] for a in v['body'] if a['actor']=='migratingChef');scouts=[a['order'] for a in v['body'] if a['actor']=='scout']
    for desc in v['descriptors']:
     j=desc['room'];x,y,ww,hh=desc['rect'];z=desc['z']
     matches=[a for a in v['leaves'] if a['cell']==desc['cell'] and abs(a['rect'][0]+a['rect'][2]/2-(x+ww/2))<.25 and abs(a['rect'][1]+a['rect'][3]/2-(y+hh/2))<6*z]
     desc['observed']=[{**a,'afterBody':a['order']>last,'beforeScout':all(a['order']<x for x in scouts),'rectError':max(abs(a-b) for a,b in zip(a['rect'],desc['rect']))} for a in matches]
   out['samples'].append(v);return v
  assert f()['ui']['page']=='title'
  label('开始守灶');label('追香巡灶')
  if '新手' in [x['t'] for x in f()['labels']]:label('新手')
  label('选房入座')
  assert f()['ui']['page']=='mapSelect'
  if '全览' in [x['t'] for x in f()['labels']]:label('全览')
  pt=f()['lobby']['rooms'][3];tap(pt['x'],pt['y'],'actual lobby room3')
  for _ in range(32):
   if f()['ui']['page']=='workshop':break
   tick(96)
  assert f()['ui']['page']=='workshop' and f()['ui']['player']==3,f()['ui']
  pre=f()['ui'];snapshot('actual room3 seat');c=f()['workshopCook']
  # Use the actual visible chef's body pick or exact current HP header.
  health=[x for x in f()['labels'] if x['t']==str(pre['rooms'][3]['hp'])+'/65' and x['y']<60]
  if health:tap(health[0]['x'],health[0]['y']-4,'actual chef HP header')
  else:tap(c['x'],c['y']-35,'actual chef body')
  entry=next((x['t'] for x in f()['labels'] if x['t'].startswith('撤离厨房 · ')),None)
  assert entry,('actual retreat action not visible',f()['labels'])
  label(entry);label('确认撤离',ms=16)
  assert f()['ui']['page']=='district' and f()['travel'],(f()['ui'],f().get('travel'))
  t=f()['travel'];after=f()['ui'];assert after['rooms'][3]['food']<=pre['rooms'][3]['food']-10
  snapshot('actual retreat confirmed')
  if '全览' in [x['t'] for x in f()['labels']]:label('全览',ms=16)
  if A.offscreen:
   # True UI zoom/pan while no destination has been specified. Do not change
   # rule actor/foot or manually set camera. Missing offscreen coverage fails.
   for _ in range(4):label('＋',ms=16)
   def outside(t):
    g=t['foot'];c=t['clip'];return not(c[0]<=g['x']<=c[0]+c[2] and c[1]<=g['y']<=c[1]+c[3])
   v=f();t=v['travel']
   if not outside(t):
    cdp=p.context.new_cdp_session(p)
    start=[100,180];end=[310,430] if t['foot']['x']>180 else [12,430]
    def pt(a):return {'x':box['x']+a[0]*sc,'y':box['y']+a[1]*sc}
    cdp.send('Input.dispatchTouchEvent',{'type':'touchStart','touchPoints':[pt(start)]});tick(16)
    for j in range(1,5):
     pxy=[start[k]+(end[k]-start[k])*j/4 for k in (0,1)]
     cdp.send('Input.dispatchTouchEvent',{'type':'touchMove','touchPoints':[pt(pxy)]});tick(16)
    cdp.send('Input.dispatchTouchEvent',{'type':'touchEnd','touchPoints':[]});tick(16)
    out['actions'].append({'label':'actual drag','xy':[start,end]})
   v=snapshot('actual offscreen migration negative');t=v['travel'];assert outside(t),(t['foot'],t['clip'])
   assert not any(x['t'].startswith('我 · ') for x in v['labels']),v['labels']
   label('全览',ms=16);v=snapshot('actual return to survey after offscreen');assert not outside(v['travel'])
   assert any(x['t'].startswith('我 · ') for x in v['labels'])
  t=f()['travel'];dest=next(i for i in range(4) if i!=3 and t['occupancy'][i]=='vacant');pt=t['rooms'][dest]['center']
  tap(pt['x'],pt['y'],'actual vacant destination '+str(dest),ms=16)
  assert f()['travel']['to']==dest
  crossing=[];outsideRooms=set();preThreshold=set()
  for _ in range(200):
   v=f()
   if v['ui']['page']=='workshop':break
   t=v.get('travel')
   if not t or v['ui']['status']!='live':break
   for i in (3,dest):
    r=t['rooms'][i];side=1 if i%2 else -1;p0=t['point']
    delta=(p0['x']-r['gate']['x'])*side;dy=abs(p0['y']-r['gate']['y'])
    if .6<delta<=15 and dy<=10:
     q=snapshot('real migration interior threshold room'+str(i));crossing.append(i)
     d0=next(x for x in q['descriptors'] if x['room']==i);obs=d0['observed']
     if A.candidate:
      assert len(obs)==1 and obs[0]['rectError']<.001 and obs[0]['afterBody'],(q['travel'],d0)
      sc0=q['travel'].get('scout')
      near=sc0 and (sc0['x']-r['gate']['x'])*side<=.6 and ((sc0['x']-r['gate']['x'])**2+(sc0['y']-r['gate']['y'])**2)**.5<=24
      if near:assert obs[0]['beforeScout'],(q['travel'],d0)
     break
    if -15<=delta<=.6 and dy<=10 and i not in outsideRooms:
     q=snapshot('actual public/outside threshold room'+str(i));outsideRooms.add(i)
     d0=next(x for x in q['descriptors'] if x['room']==i);assert len(d0['observed'])==1 and not d0['observed'][0]['afterBody']
    if 15<delta<=28 and dy<=10 and i not in preThreshold:
     q=snapshot('actual interior before/after threshold room'+str(i));preThreshold.add(i)
     d0=next(x for x in q['descriptors'] if x['room']==i);assert len(d0['observed'])==1 and not d0['observed'][0]['afterBody']
   tick(48)
  assert f()['ui']['page']=='workshop' and f()['ui']['player']==dest,(dest,f()['ui'])
  snapshot('actual migrated and seated')
  out.update(fromRoom=3,toRoom=dest,crossingRooms=crossing,outsideRooms=list(outsideRooms),preThreshold=list(preThreshold),actualRetreatFee=pre['rooms'][3]['food']-after['rooms'][3]['food'])
  out['pass']=not out['errors']
 except Exception as e:out.update(error=str(e)[:1500],traceback=traceback.format_exc()[-1800:])
 finally:p.close()
 return out
assert A.log.resolve().parent==D and A.log.suffix=='.jsonl'
with A.log.open('x',encoding='utf-8') as log:
 def emit(o):print(json.dumps(o,ensure_ascii=False),file=log,flush=True)
 emit({'kind':'source','lock':meta,'actualScreen':sha(src),'actualEntry':entry,'probe':sha(probe+HOOK),'assetMeta':sha((BASE/'wechat/kitchen-skin/gateArt.png').read_bytes()),'candidate':A.candidate})
 with sync_playwright() as pw:
  b=pw.chromium.launch(executable_path=str(chrome),args=['--no-sandbox','--disable-dev-shm-usage'])
  try:
   for w in ([A.width] if A.width else (320,390)):
    for c in ('retreat',):
     r=run(b,w,c);emit(r);print(w,c,r['pass'],r.get('inward'),r.get('outward'),r.get('error',''),flush=True)
  finally:b.close()
