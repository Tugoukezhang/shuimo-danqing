"""Native exact four-module R50 night door-order audit. No screenshots or media writes.
Observe actual source/destination draws and actual runtime positions, not injected state."""
from pathlib import Path
import argparse,hashlib,json,runpy,re,traceback
from playwright.sync_api import sync_playwright
P=argparse.ArgumentParser();P.add_argument('--candidate',action='store_true');P.add_argument('--log',required=True,type=Path);P.add_argument('--width',type=int,choices=(320,390));P.add_argument('--case',choices=('tunnel','open','retreat'));A=P.parse_args()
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
sub(mark,"qaDoor.bodyActive={actor:'nightCat',foot:bp,size:catSize,face:lastNightFace,moving,nightPose,actionAge};"+mark+"qaDoor.bodyActive=null;")
# Real retreat state and painter, no changes to movement.
mark='const f=Math.min(1,clock/1000),tr=s.trail.travel,player=tr?R.retreatPosition(s,f):null,scout=R.trailScoutPosition(s,f),actors=[];'
# Combined scout module may have modified declaration only, inspect exact fallback.
if probe.count(mark)==1:
 sub(mark,mark+"""if(tr&&player)qaDoor.travel={f,t:s.t,at:tr.at,next:tr.next,goal:tr.goal,progress:tr.progress,hp:tr.hp,from:tr.from,to:tr.to,trace:tr.trace,point:player,foot:project(player),z,clip:[0,sceneTop,360,sceneBottom-sceneTop],rooms:worlds.map((w,i)=>({gate:w.gate,gateScreen:project(w.gate),center:project({x:w.x+w.w/2,y:w.y+w.h/2}),door:s.rooms[i].door})),nodes:activeLayout.nodes.map(project),occupancy:s.trail.occupancy};""")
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
   if v.get('night') and v['body']:
    n=v['night'];last=max(a['order'] for a in v['body'])
    for desc in v['descriptors']:
     j=desc['room'];x,y,ww,hh=desc['rect'];z=desc['z']
     matches=[a for a in v['leaves'] if a['cell']==desc['cell'] and abs(a['rect'][0]+a['rect'][2]/2-(x+ww/2))<.25 and abs(a['rect'][1]+a['rect'][3]/2-(y+hh/2))<6*z]
     desc['observed']=[{**a,'afterBody':a['order']>last,'rectError':max(abs(a-b) for a,b in zip(a['rect'],desc['rect']))} for a in matches]
   out['samples'].append(v);return v
  def wait(pred,maxms,step=64):
   for _ in range(1+maxms//step):
    v=f()
    if pred(v):return v
    if not v.get('night') or v['night']['result']!='live':return v
    tick(step)
   return f()
  def n():return f()['night']
  assert f()['ui']['page']=='title'
  label('猫咪夜访');label('实时潜入');label('掘地猫' if case=='tunnel' else '橘猫',first=True);label('新手 · 1份');label('开始潜入')
  assert n()['kind']==('掘地猫' if case=='tunnel' else '橘猫')
  if '全览' in [x['t'] for x in f()['labels']]:label('全览')
  snapshot('survey initial')
  room=n()['rooms'][0];tap(room['center']['x'],room['center']['y'],'actual room0 pantry aim')
  assert n()['goal']==7
  if '看近景' in [x['t'] for x in f()['labels']]:label('看近景')
  v=wait(lambda v:(v['night']['at']==v['night']['next']==3 and v['night']['rooms'][0]['door']>0),5000,48)
  assert v['night']['at']==v['night']['next']==3 and v['night']['result']=='live',v['night']
  snapshot('actual gate contact before skill')
  label('掘地' if case=='tunnel' else '破闩',ms=16)
  vv=snapshot('actual skill');assert vv['night']['rooms'][0]['tunnel'] if case=='tunnel' else True
  # Real arrival/crossing at normal rules; don't inject doors or position.
  inward=[]
  for _ in range(160):
   v=f();q=v['night'];r=q['rooms'][0]
   if q['at']==3 and q['next']==7 and q['p']['x']<r['gate']['x']-.6 and abs(q['p']['x']-r['gate']['x'])<=15:
    inward.append(snapshot('inward real threshold'))
   if q['at']==7 and q['next']==7:break
   if q['result']!='live':break
   tick(32)
  assert inward,('no real inward sample',n());assert n()['at']==n()['next']==7 and n()['result']=='live',n()
  assert all((a['night']['rooms'][0]['door']>0)==(case=='tunnel') for a in inward)
  snapshot('pantry arrived before returning')
  label('返回出口',ms=16);assert n()['goal']==0
  # After return original UI goes survey; use true room camera to observe
  # same closed/open leaf on retreat, not moving the cat.
  if '看近景' in [x['t'] for x in f()['labels']]:label('看近景',ms=16)
  outward=[]
  for _ in range(160):
   v=f();q=v['night'];r=q['rooms'][0]
   if q['at']==7 and q['next']==3 and q['p']['x']<r['gate']['x']-.6 and abs(q['p']['x']-r['gate']['x'])<=15:
    outward.append(snapshot('outward real threshold'))
   if q['at']==3 and q['next']==3:snapshot('actual gate exit side')
   if q['at']==0 and q['next']==0 or q['result']!='live':break
   tick(32)
  assert outward,('no real outward sample',n())
  snapshot('real exit route end')
  out.update(inward=len(inward),outward=len(outward),pass_=True)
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
    for c in ([A.case] if A.case else ('tunnel','open')):
     r=run(b,w,c);emit(r);print(w,c,r['pass'],r.get('inward'),r.get('outward'),r.get('error',''),flush=True)
  finally:b.close()
