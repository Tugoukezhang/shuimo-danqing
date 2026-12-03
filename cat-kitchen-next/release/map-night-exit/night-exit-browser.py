"""Stage4 exact dual-size native touch three-topology night exit. Pure numeric
canvas draw geometry, real rule state, no screenshots/pixel/media export."""
from pathlib import Path
import argparse,hashlib,json,runpy,re,subprocess,traceback,math
from datetime import datetime,timezone,timedelta
from playwright.sync_api import sync_playwright
P=argparse.ArgumentParser();P.add_argument('--candidate',action='store_true');P.add_argument('--log',required=True,type=Path);P.add_argument('--width',type=int,choices=(320,390));P.add_argument('--map',type=int,choices=(0,9,18));A=P.parse_args()
D=Path(__file__).resolve().parent;ROOT=D.parents[2];B=ROOT/'R50-restored-clean';C=ROOT/'kitchen-next-20261203/restore-git-ui-8f2ad82';G=ROOT/'kitchen-next-20261203/restore-git-game-22c99c9'
sha=lambda x:hashlib.sha256(x.encode() if isinstance(x,str) else x).hexdigest()
html,meta,components=runpy.run_path(str(G/'assemble-game.py'))['build_sources'](B,C,G)
expected={'screenSHA256':'7cee8b97974abf0dd0cbe8860ad717c090483c688ba29a4fd380e1e0feacd3bd','rulesSHA256':'7537a8f6e987cffa7710d91b419e00c2a67ee67d83ffef019a06b5672eff7de9','entrySHA256':'8b90c281626eb13c356b8fe900c8aec272e1e6a45588e47420518321fcd1f639','hostSHA256':'70d902fdb745b0a5f9c6cdb092fca52fe9e0f4ef49479030eb92c3bcef203fe8','nativeSHA256':'85e25247a37aec1f8192cada95454fbfa60b1cf58ac8bcedd0dd4c235812e881'}
assert all(meta[k]==v for k,v in expected.items()),meta
parts=re.findall(r'<script(?:\s[^>]*)?>(.*?)</script>',html,re.S);old=components['screen'];assert sha(old)==meta['screenSHA256'] and sha(parts[1])==meta['rulesSHA256']
src=runpy.run_path(str(D/'r50-map-night-exit-bridge.py'))['adapt_screen'](old,(D/'map-night-exit.js').read_text()) if A.candidate else old
entry=sha(html.replace(old,src,1));probe=src
def sub(a,b):
 global probe
 assert probe.count(a)==1,a
 probe=probe.replace(a,b,1)
mark='const camera=nightCamera(n,focus,p,height),{sx,sy,ox,oy,scale,project}=camera;'
sub(mark,mark+"""qaExit.night={map:n.map,kind:n.kind,time:n.time,hp:n.hp,food:n.food,at:n.at,next:n.next,goal:n.goal,progress:n.progress,result:n.result,zoom:!!n.zoom,paused:nightPaused,p,foot:project(p),sx,sy,z:scale,clip:[0,54,360,footer-54],nodes:activeLayout.nodes.map(project),worldNodes:activeLayout.nodes,route:activeLayout.route(n.next,n.goal),rooms:worlds.map((w,i)=>({gate:w.gate,gateScreen:project(w.gate),center:project({x:w.x+w.w/2,y:w.y+w.h/2}),door:n.rooms[i].door,tunnel:!!n.rooms[i].tunnel,looted:!!n.rooms[i].looted,role:n.rooms[i].nightProfile})),event:n.event};qaExit.raw=JSON.stringify(n);""")
# Exact actual paint rectangle, after independent combat-impact module.
mark='const leaf=zoom*(project.portrait49?11:10),doorH=zoom*(project.portrait49?33:28),shake=actual?(doorGroup?.hit?sign*KitchenImpactLead.rebound(clock)*zoom*1.1:0):Math.sin(age*Math.PI*5)*flash*zoom*1.1;'
sub(mark,mark+"""if(qaExit.night)qaExit.desc.push({room:i,door:r.door,cell:closed?(paintedDoor<=36?1:0):2,rect:[b.x-leaf+shake,b.y+9*zoom-doorH,2*leaf,doorH],z:zoom});""")
a=probe.index(' function nightPage(){');b=probe.index(' const quickNightLabels46=',a);m=re.search(r'   body\(n\.kind,.*?\);',probe[a:b]);assert m;m=m.group(0)
sub(m,"   qaExit.bodyActive={foot:bp,size:catSize,face:lastNightFace,moving};\n"+m+"\n   qaExit.bodyActive=null;")
# Observe the actual rail paint, irrespective of camera dimensions.
mark="panel(203,y-2,151,42,'rgba(33,49,39,.84)',9);"
sub(mark,"if(qaExit.night)qaExit.rail=[203,y-2,151,42];"+mark)
# Accept exact source paint anchor, not a screenshot.
mark="panel(x,toastY,bw,30,danger?'rgba(135,67,42,.94)':'rgba(46,68,46,.93)',8);"
sub(mark,"if(qaExit.night)qaExit.toast={rect:[x,toastY,bw,30],label};"+mark)
mark='g.restore();env.frame(draw);'
sub(mark,"qaExit.page=page;qaExit.offset=pageOffset;qaExit.targets=buttons.map(b=>({x:b.x,y:b.y+pageOffset,w:b.w,h:b.h}));qaExit.rule={map:s.map,status:s.status,player:s.player,record:s.record};"+mark)
html=html.replace(old,probe,1).encode()
HOOK=r"""(()=>{
 const C=CanvasRenderingContext2D.prototype,fr=C.fillRect,ft=C.fillText,di=C.drawImage;
 window.qaExit={id:0,labels:[],leaf:[],desc:[],body:[],draws:0};window.qaTouch=[];
 const main=g=>g.canvas===document.querySelector('canvas');
 const pos=(g,x,y)=>{const m=g.getTransform(),k=360/g.canvas.width;return [(m.a*x+m.c*y+m.e)*k,(m.b*x+m.d*y+m.f)*k];};
 C.fillRect=function(x,y,w,h){if(main(this)&&x===0&&y===0&&w===this.canvas.width&&h===this.canvas.height)qaExit={id:qaExit.id+1,labels:[],leaf:[],desc:[],body:[],draws:0};return fr.call(this,x,y,w,h)};
 C.fillText=function(t,x,y,...a){if(main(this)){const q=pos(this,x,y),m=this.getTransform(),w=Math.min(this.measureText(t).width,a[0]??Infinity)*Math.abs(m.a)*360/this.canvas.width;qaExit.labels.push({t:String(t),x:q[0]+(this.textAlign==='center'?0:['end','right'].includes(this.textAlign)?-w/2:w/2),y:q[1]})}return ft.call(this,t,x,y,...a)};
 C.drawImage=function(im,...a){if(main(this)&&a.length===8&&typeof assets!=='undefined'){
  const order=++qaExit.draws;
  if(im===assets.gateArt||qaExit.bodyActive){const d0=pos(this,a[4],a[5]),d1=pos(this,a[4]+a[6],a[5]+a[7]),r={key:Object.keys(assets).find(k=>assets[k]===im)||'?',source:a.slice(0,4),rect:[Math.min(d0[0],d1[0]),Math.min(d0[1],d1[1]),Math.abs(d0[0]-d1[0]),Math.abs(d0[1]-d1[1])],order};
   if(im===assets.gateArt){r.cell=Math.round(a[1]/a[3])*2+Math.round(a[0]/a[2]);qaExit.leaf.push(r)}
   if(qaExit.bodyActive)qaExit.body.push({...r,...qaExit.bodyActive});
  }
 }return di.call(this,im,...a)};
 document.addEventListener('pointerup',e=>qaTouch.push({trusted:e.isTrusted,kind:e.pointerType}),true);
})();"""
model=parts[0]+'\n'+parts[1]+"""\nconsole.log(JSON.stringify([0,9,18].map(map=>{const s=Rules.create(map,false,{wins:0,rounds:0,firstGuide:'skipped'});Rules.trailCalibrate(s,'novice');return s})));"""
fixtures={v['map']:v for v in json.loads(subprocess.check_output(['node','-e',"const fs=require('fs'),vm=require('vm');vm.runInNewContext(fs.readFileSync(0,'utf8'),{console});"],input=model,text=True))}
URL='http://map-night-exit.invalid/play.html';chrome=ROOT/'R49-browser-test/chrome-headless-shell-linux64/chrome-headless-shell'
def overlap(a,b):
 if not a or not b:return 0
 return max(0,min(a[0]+a[2],b[0]+b[2])-max(a[0],b[0]))*max(0,min(a[1]+a[3],b[1]+b[3])-max(a[1],b[1]))
def inside(pt,r):
 return bool(r and r[0]<=pt['x']<=r[0]+r[2] and r[1]<=pt['y']<=r[1]+r[3])
def metrics(v,i):
 n=v['night'];body=v['body'][-1]['rect'] if v['body'] else None;foot=n['foot'];exit=n['nodes'][0];rail=v.get('rail');toast=v.get('toast',{}).get('rect');desc=next(q for q in v['desc'] if q['room']==i)
 # Same descriptor and actual draw order; conservative destination rectangles.
 leaves=[l for l in v['leaf'] if l['cell']==desc['cell'] and max(abs(a-b) for a,b in zip(l['rect'],desc['rect']))<.4]
 bOrder=v['body'][-1]['order'] if v['body'] else None
 return {'time':n['time'],'at':n['at'],'next':n['next'],'goal':n['goal'],'result':n['result'],'food':n['food'],'hp':n['hp'],'foot':foot,'body':body,'exit':exit,'rail':rail,'toast':toast,'toastLabel':v.get('toast',{}).get('label'),
 'footUnderRail':inside(foot,rail),'exitUnderRail':inside(exit,rail),'bodyRailOverlap':overlap(body,rail),'bodyToastOverlap':overlap(body,toast),'exitUnderToast':inside(exit,toast),'gateToastOverlap':sum(overlap(d['rect'],toast) for d in v['desc']),
 'gate':desc,'leafCount':len(leaves),'leafAfterBody':bool(bOrder is not None and leaves and all(l['order']>bOrder for l in leaves)),'rawSHA':sha(v['raw'])}
def run(browser,w,map):
 h=568 if w==320 else 844;p=browser.new_page(viewport={'width':w,'height':h},device_scale_factor=2,has_touch=True)
 out={'kind':'case','viewport':[w,h],'map':map,'samples':[],'retreat':[],'inward':[],'actions':[],'errors':[],'pass':False,'negative':[]}
 p.route('**/*',lambda r:r.fulfill(status=200,content_type='text/html;charset=utf-8',body=html) if r.request.url==URL else r.abort());p.add_init_script(HOOK);p.on('pageerror',lambda e:out['errors'].append(str(e)))
 p.add_init_script("if(localStorage.getItem('kitchen-room-v1')===null)localStorage.setItem('kitchen-room-v1',"+json.dumps(json.dumps(fixtures[map],ensure_ascii=False,separators=(',',':')))+");")
 try:
  p.goto(URL,wait_until='load');p.wait_for_function("Object.values(assets).every(a=>a.naturalWidth)",timeout=20000)
  origin=datetime(2026,1,1,tzinfo=timezone.utc);p.clock.install(time=origin);p.clock.pause_at(origin+timedelta(seconds=1));p.clock.run_for(100)
  box=p.locator('canvas').bounding_box();sc=box['width']/360;out['canvas']=box;out['scale']=sc
  f=lambda:p.evaluate('qaExit');n=lambda:f()['night'];names=lambda:[v['t'] for v in f()['labels']]
  def tick(ms):p.clock.run_for(ms)
  def tap(x,y,name,ms=34):
   p.touchscreen.tap(box['x']+x*sc,box['y']+y*sc);out['actions'].append({'label':name,'xy':[x,y]});tick(ms)
  def label(t,first=False,ms=34):
   q=[v for v in f()['labels'] if v['t']==t];assert q,(t,names());v=q[0] if first else q[-1];tap(v['x'],v['y']-4,t,ms)
  assert f()['page']=='title'
  label('猫咪夜访');label('实时潜入');label('掘地猫',first=True);label('新手 · 1份');label('开始潜入')
  assert n()['map']==map and n()['kind']=='掘地猫'
  if '全览' in names():label('全览')
  # Nearest non-ice room by actual geometry (not fabricated route).
  q=n();exit=q['worldNodes'][0];i=min([j for j,r in enumerate(q['rooms']) if r['role']!='ice'],key=lambda j:(math.hypot(q['rooms'][j]['gate']['x']-exit['x'],q['rooms'][j]['gate']['y']-exit['y']),j))
  out['room']=i
  def snap(tag):
   v=f();m=metrics(v,i);m['tag']=tag;m['labels']=[t['t'] for t in v['labels']];m['nodes']=v['night']['nodes'];m['clip']=v['night']['clip'];out['samples'].append(m);return m
  snap('initial survey')
  room=n()['rooms'][i];tap(room['center']['x'],room['center']['y'],'actual pantry room'+str(i));assert n()['goal']==7+i
  if '看近景' in names():label('看近景')
  for _ in range(190):
   v=n()
   if v['at']==v['next']==3+i:break
   assert v['result']=='live';tick(32)
  assert n()['at']==n()['next']==3+i and n()['result']=='live'
  snap('actual closed gate before dig');label('掘地',ms=16);assert n()['rooms'][i]['tunnel'] and n()['rooms'][i]['door']>0
  snap('real tunnel skill')
  for _ in range(180):
   v=f();q=v['night'];m=metrics(v,i)
   gate=q['rooms'][i]['gate'];p0=q['p'];w0=q['worldNodes'][7+i];insideSide=(p0['x']-gate['x'])*(w0['x']-gate['x'])>.6*abs(w0['x']-gate['x'])
   if q['at']==3+i and q['next']==7+i and insideSide and abs(p0['x']-gate['x'])<=15:m['tag']='real inward closed threshold';out['inward'].append(m)
   if q['food']>=1:break
   assert q['result']=='live';tick(32)
  assert n()['food']==1 and n()['result']=='live' and out['inward'],n()
  assert all(q['leafCount']==1 and q['leafAfterBody'] for q in out['inward']),out['inward'][:1]
  snap('real pantry pickup');label('返回出口',ms=16);assert n()['goal']==0 and not n()['zoom']
  snap('retreat start')
  for _ in range(280):
   v=f();q=v['night'];m=metrics(v,i);out['retreat'].append(m)
   if q['result']!='live':break
   tick(32)
  assert n()['result']=='won' and n()['food']==1,n()
  snap('actual safe exit won')
  live=[m for m in out['retreat'] if m['result']=='live']
  out['maxBodyRail']=max(m['bodyRailOverlap'] for m in live)
  out['railFootFrames']=sum(m['footUnderRail'] for m in live);out['railExitFrames']=sum(m['exitUnderRail'] for m in live)
  out['maxGateToast']=max(m['gateToastOverlap'] for m in live);out['toastExitFrames']=sum(m['exitUnderToast'] for m in live);out['maxBodyToast']=max(m['bodyToastOverlap'] for m in live)
  if out['railFootFrames'] or out['railExitFrames'] or out['maxBodyRail']>0:out['negative'].append('actual retreat rail overlaps foot, body or exit')
  if out['toastExitFrames'] or out['maxGateToast']>1:out['negative'].append('actual retreat notice covers projected door or exit')
  if A.candidate:assert not out['railFootFrames'] and not out['railExitFrames'] and out['maxBodyRail']<.1, {k:out[k] for k in ('railFootFrames','railExitFrames','maxBodyRail')}
  out['trustedTouches']=sum(t['trusted'] and t['kind']=='touch' for t in p.evaluate('qaTouch'));out['pass']=not out['errors'] and out['trustedTouches']==len(out['actions'])
 except Exception as e:
  out.update(error=str(e)[:1200],traceback=traceback.format_exc()[-1500:])
  try:out['last']=f();out['last'].pop('raw',None)
  except Exception:pass
 finally:p.close()
 return out
assert A.log.resolve().parent==D and A.log.suffix=='.jsonl'
with A.log.open('x',encoding='utf-8') as log:
 def emit(o):print(json.dumps(o,ensure_ascii=False),file=log,flush=True)
 emit({'kind':'source','lock':meta,'candidate':A.candidate,'actualScreen':sha(src),'actualEntry':entry,'probe':sha(probe+HOOK),'fixtureSHA':{k:sha(json.dumps(v,ensure_ascii=False,separators=(',',':'))) for k,v in fixtures.items()}})
 with sync_playwright() as pw:
  b=pw.chromium.launch(executable_path=str(chrome),args=['--no-sandbox','--disable-dev-shm-usage','--disable-gpu-shader-disk-cache','--disable-cache','--disk-cache-size=1','--media-cache-size=1'])
  try:
   for m in ([A.map] if A.map is not None else (18,0,9)):
    for w in ([A.width] if A.width else (320,390)):
     r=run(b,w,m);emit(r);print(w,m,r['pass'],r.get('maxBodyRail'),r.get('railFootFrames'),r.get('railExitFrames'),r.get('maxGateToast'),r.get('toastExitFrames'),r.get('error',''),flush=True)
  finally:b.close()
