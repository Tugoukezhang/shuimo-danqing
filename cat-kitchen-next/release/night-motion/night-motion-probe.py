"""Exact Stage4 natural native night motion observation. Numeric Canvas only."""
from pathlib import Path
import argparse,hashlib,json,re,runpy,traceback
from playwright.sync_api import sync_playwright
P=argparse.ArgumentParser();P.add_argument('--log',required=True,type=Path);P.add_argument('--candidate',action='store_true');P.add_argument('--width',type=int,choices=[320,390])
P.add_argument('--release',type=Path);P.add_argument('--screen-sha');P.add_argument('--rules-sha');P.add_argument('--entry-sha');A=P.parse_args()
D=Path(__file__).resolve().parent;ROOT=D.parent.parent.parent;R=ROOT/'R50-restored-clean';C=ROOT/'kitchen-next-20261203/restore-git-ui-8f2ad82';GAME=ROOT/'kitchen-next-20261203/restore-git-game-22c99c9'
sha=lambda v:hashlib.sha256(v.encode() if isinstance(v,str) else v).hexdigest()
if A.release:
 assert A.screen_sha and A.rules_sha and A.entry_sha,'Exact finalized release locks required'
 release=A.release.resolve()
 html,meta,b=runpy.run_path(str(release/'assemble-release.py'))['build_sources'](R,C,release,game=GAME)
 assert meta['screenSHA256']==A.screen_sha and meta['rulesSHA256']==A.rules_sha and meta['entrySHA256']==A.entry_sha,meta
 assert sha(b['screen'])==A.screen_sha and sha(b['rules'])==A.rules_sha and sha(html)==A.entry_sha
 screen=b['screen'];source=screen;A.candidate=True
else:
 html,meta,b=runpy.run_path(str(GAME/'assemble-game.py'))['build_sources'](R,C,GAME)
 assert meta['screenSHA256']=='7cee8b97974abf0dd0cbe8860ad717c090483c688ba29a4fd380e1e0feacd3bd'
 assert meta['rulesSHA256']=='7537a8f6e987cffa7710d91b419e00c2a67ee67d83ffef019a06b5672eff7de9'
 assert meta['entrySHA256']=='8b90c281626eb13c356b8fe900c8aec272e1e6a45588e47420518321fcd1f639'
 screen=b['screen'];source=screen
 if A.candidate:source=runpy.run_path(str(D/'r50-night-motion.py'))['adapt_screen'](screen,(D/'night-motion.js').read_text())
def probe(s):
 def edit(a,v):
  nonlocal s
  assert s.count(a)==1,a[:100]
  s=s.replace(a,v,1)
 mark='const camera=nightCamera(n,focus,p,height),{sx,sy,ox,oy,scale,project}=camera;'
 edit(mark,mark+"""qaMotion.n={kind:n.kind,time:n.time,hp:n.hp,food:n.food,at:n.at,next:n.next,goal:n.goal,progress:n.progress,result:n.result,zoom:!!n.zoom,paw:n.paw,skillUntil:n.skillUntil||0,hitUntil:n.hitUntil||0,cd:n.cd,paused:nightPaused,p,foot:project(p),scale,rooms:worlds.map((w,i)=>({gate:w.gate,gateScreen:project(w.gate),center:project({x:w.x+w.w/2,y:w.y+w.h/2}),pantry:project(activeLayout.nodes[7+i]),door:n.rooms[i].door,looted:n.rooms[i].looted,progress:n.rooms[i].pickProgress||0,need:n.rooms[i].nightPickup||0,mealTakenAt:n.rooms[i].mealTakenAt||null})),event:n.event};qaMotion.raw=JSON.stringify(n);""")
 line=re.search(r'   body\(n.kind,.*?\);',s).group()
 edit(line,"   qaMotion.active={foot:bp,size:catSize,face:lastNightFace,moving,pose:nightPose,actionAge};\n"+line+"\n   qaMotion.active=null;")
 edit("function spriteFX(cell,x,y,size,age){","function spriteFX(cell,x,y,size,age){if(qaMotion.n)qaMotion.fx.push({cell,x,y,size,age});")
 edit("g.restore();env.frame(draw);","qaMotion.page=page;qaMotion.record={nightWins:s.record.nightWins||0,nightSnacks:s.record.nightSnacks||0};qaMotion.targets=buttons.map(v=>({x:v.x,y:v.y+pageOffset,w:v.w,h:v.h}));g.restore();env.frame(draw);")
 return s
HOOK=r"""(()=>{
const C=CanvasRenderingContext2D.prototype,fr=C.fillRect,ft=C.fillText,di=C.drawImage,el=C.ellipse;
window.qaMotion={id:0,labels:[],body:[],fx:[],rings:[]};window.qaTouches=[];
const main=g=>g.canvas===document.querySelector('canvas');
const pos=(g,x,y)=>{const m=g.getTransform(),k=360/g.canvas.width;return [(m.a*x+m.c*y+m.e)*k,(m.b*x+m.d*y+m.f)*k]};
C.fillRect=function(x,y,w,h){if(main(this)&&x===0&&y===0&&w===this.canvas.width&&h===this.canvas.height)qaMotion={id:qaMotion.id+1,labels:[],body:[],fx:[],rings:[]};return fr.call(this,x,y,w,h)};
C.fillText=function(t,x,y,...a){if(main(this)){const q=pos(this,x,y),m=this.getTransform(),w=Math.min(this.measureText(t).width,a[0]??Infinity)*Math.abs(m.a)*360/this.canvas.width;qaMotion.labels.push({t:String(t),x:q[0]+(this.textAlign==='center'?0:['end','right'].includes(this.textAlign)?-w/2:w/2),y:q[1]})}return ft.call(this,t,x,y,...a)};
C.ellipse=function(x,y,rx,ry,rot,start,end,...rest){if(main(this)&&qaMotion.n&&Math.hypot(x-qaMotion.n.foot.x,y-qaMotion.n.foot.y)<1e-6)qaMotion.rings.push({x,y,rx,ry,start,end,stroke:String(this.strokeStyle)});return el.call(this,x,y,rx,ry,rot,start,end,...rest)};
C.drawImage=function(im,...a){if(main(this)&&qaMotion.active&&a.length===8&&typeof assets!=='undefined'){
const key=Object.keys(assets).find(k=>assets[k]===im)||'?',d0=pos(this,a[4],a[5]),d1=pos(this,a[4]+a[6],a[5]+a[7]);
qaMotion.body.push({...qaMotion.active,key,source:a.slice(0,4),d0,d1,mirror:d1[0]<d0[0]});
}return di.call(this,im,...a)};
document.addEventListener('pointerup',e=>qaTouches.push({trusted:e.isTrusted,kind:e.pointerType}),true);
})();"""
OBS=r"""()=>{
window.qaEvents=[];const snap=n=>({time:n.time,at:n.at,next:n.next,goal:n.goal,food:n.food,hp:n.hp,door:n.rooms.map(r=>r.door),looted:n.rooms.map(r=>r.looted),progress:n.rooms.map(r=>r.pickProgress||0),meal:n.rooms.map(r=>r.mealTakenAt||null),paw:n.paw,skillUntil:n.skillUntil||0,hitUntil:n.hitUntil||0,result:n.result});
const tick=Rules.nightTick,cast=Rules.nightCast;
Rules.nightTick=function(s,dt,visual){const before=snap(s.night),calls=[];const ret=tick(s,dt,(type,pt,gun)=>{calls.push({type,pt,at:s.night.time});if(visual)visual(type,pt,gun)});const after=snap(s.night);if(calls.length||before.food!==after.food||before.hp!==after.hp||before.door.some((d,i)=>d!==after.door[i])||before.result!==after.result)qaEvents.push({kind:'tick',before,after,calls});return ret};
Rules.nightCast=function(n){const before=snap(n),ok=cast(n);qaEvents.push({kind:'cast',before,after:snap(n),ok});return ok};
}"""
URL='http://night-motion.invalid/play.html';chrome=ROOT/'R49-browser-test/chrome-headless-shell-linux64/chrome-headless-shell'
def run(browser,w):
 h=568 if w==320 else 844;p=browser.new_page(viewport={'width':w,'height':h},device_scale_factor=2,has_touch=True)
 out={'kind':'case','viewport':[w,h],'candidate':A.candidate,'samples':[],'touches':[],'errors':[],'pass':False}
 data=html.replace(screen,probe(source),1)
 p.route('**/*',lambda r:r.fulfill(status=200,content_type='text/html;charset=utf-8',body=data) if r.request.url==URL else r.abort());p.add_init_script(HOOK);p.on('pageerror',lambda e:out['errors'].append(str(e)))
 try:
  p.goto(URL,wait_until='load');p.wait_for_function("Object.values(assets).every(a=>a.naturalWidth)");p.evaluate(OBS)
  p.clock.install();p.clock.pause_at(p.evaluate('Date.now()/1000')+.25);p.clock.run_for(70)
  box=p.locator('canvas').bounding_box();scale=box['width']/360
  f=lambda:p.evaluate('qaMotion');n=lambda:f()['n'];events=lambda:p.evaluate('qaEvents')
  def tick(ms=17):p.clock.run_for(ms)
  def jump():p.clock.fast_forward(100)
  def tap(x,y,t):
   p.touchscreen.tap(box['x']+x*scale,box['y']+y*scale);tick(34);out['touches'].append(t)
  def label(t,first=False):
   a=[v for v in f()['labels'] if v['t']==t];assert a,(t,f()['page'],[v['t'] for v in f()['labels']])
   v=a[0] if first else a[-1];tap(v['x'],v['y']-5,t)
  def observe(tag):
   q=f()
   if q.get('raw'):q['stateSHA']=sha(q.pop('raw'))
   q['tag']=tag;out['samples'].append(q);return q
  def start():
   label('实时潜入');label('橘猫',first=True);label('新手 · 1份');label('开始潜入');assert n()['kind']=='橘猫'
  label('猫咪夜访');start();observe('fresh first session')
  if '全览' in [v['t'] for v in f()['labels']]:label('全览')
  i=1;room=n()['rooms'][i];tap(room['center']['x'],room['center']['y'],'actual right pantry goal');assert n()['goal']==7+i
  for _ in range(120):
   if n()['at']==n()['next']==3+i and n()['paw']>0:break
   assert n()['result']=='live';jump()
  assert n()['at']==n()['next']==3+i and n()['paw']>0
  out['firstPaw']=next(x for x in events() if any(c['type']==6 for c in x.get('calls',[])))
  t0=out['firstPaw']['after']['time'];observe('first real paw')
  for age in (.08,.24,.36,.44):
   for _ in range(40):
    if n()['time']-t0>=age:break
    tick(17)
   observe('paw '+str(age))
  # Let actual normal contacts lower the door enough, then use real bash.
  for _ in range(90):
   if n()['at']==n()['next']==3+i and 0<n()['rooms'][i]['door']<=47:break
   assert n()['result']=='live' and n()['at']==3+i;jump()
  assert 0<n()['rooms'][i]['door']<=47
  label('破闩');cast=next(x for x in reversed(events()) if x['kind']=='cast');assert cast['ok'] and cast['after']['door'][i]==0;out['cast']=cast
  observe('actual bash start')
  for j in range(8):
   tick(70);observe('bash movement '+str(j))
  movingSkill=[q for q in out['samples'] if q.get('n') and q['n']['at']!=q['n']['next'] and q['n']['skillUntil']>q['n']['time'] and q['n']['hitUntil']<=q['n']['time'] and q['body']]
  assert movingSkill,'no uninjured movement during cast'
  out['movingSkill']=[{'tag':q['tag'],'time':q['n']['time'],'pose':q['body'][-1]['pose'],'key':q['body'][-1]['key'],'source':q['body'][-1]['source']} for q in movingSkill]
  if A.candidate:assert all(x['pose']==1 and x['key']=='catMotion41' and x['source'][1]==0 for x in out['movingSkill'])
  else:assert all(x['pose']==2 and x['key']=='founders' for x in out['movingSkill'])
  for _ in range(120):
   if n()['rooms'][i]['progress']>0 and not n()['rooms'][i]['looted']:break
   assert n()['result']=='live';jump()
  assert n()['rooms'][i]['progress']>0 and not n()['rooms'][i]['looted']
  pick=observe('actual pantry progress');label('暂停');pa=observe('pickup pause');tick(580);pb=observe('pickup paused 580ms');assert pa['stateSHA']==pb['stateSHA']
  label('继续夜访')
  for _ in range(50):
   if n()['food']>0:break
   tick(17)
  assert n()['food']==1 and n()['rooms'][i]['looted'];take=next(x for x in events() if x['after']['food']>x['before']['food']);out['take']=take
  q=observe('actual ordinary take');tick(32);post=observe('take visible sample')
  out['pickupFx']=[x for x in post['fx'] if x['cell']==8];out['pickupRings']=pick['rings']
  if A.candidate:
   import math
   ratio=pick['n']['rooms'][i]['progress']/pick['n']['rooms'][i]['need']
   arcs=[v for v in pick['rings'] if v['stroke']=='#e1e4ac'];assert len(arcs)==1 and abs((arcs[0]['end']-arcs[0]['start'])/(2*math.pi)-ratio)<1e-8
   assert pa['rings']==pb['rings'],(pa['rings'],pb['rings'])
   assert len(out['pickupFx'])==1 and abs(out['pickupFx'][0]['x']-post['n']['rooms'][i]['pantry']['x'])<1e-6 and abs(out['pickupFx'][0]['y']-post['n']['rooms'][i]['pantry']['y'])<1e-6
   assert not any(v['stroke']=='#e1e4ac' for v in post['rings'])
   out['pickupRatio']=ratio;out['pickupPauseExact']=True
  else:assert not out['pickupFx'] and not any(v['end']-v['start']<6.28 for v in pick['rings'])
  label('返回出口')
  for _ in range(160):
   if n()['result']!='live':break
   jump()
   if n()['at']!=n()['next']:observe('return actual route')
  q=observe('terminal');out['result']=q['n']['result'];assert q['n']['result']=='won'
  out['terminalDirection']=q['body'][-1]['face'];assert out['terminalDirection']==-1
  label('返回夜访');start();q=observe('fresh second session');out['newDirection']=q['body'][-1]['face'];assert out['newDirection']==(1 if A.candidate else -1)
  # No inherited meal receipt/pose after actual new night.
  assert not any(v['cell']==8 for v in q['fx']) and q['n']['food']==0
  # Observe an actual unshielded natural shot if the generated room hits us;
  # never conjure a hit. Preserve any no-hit limitation.
  if '全览' in [v['t'] for v in f()['labels']]:label('全览')
  room0=n()['rooms'][0];tap(room0['center']['x'],room0['center']['y'],'actual second session room0')
  health=n()['hp'];hurt=None
  for j in range(120):
   if n()['hp']<health:
    hurt=observe('actual natural hurt');break
   if n()['result']!='live':break
   jump()
  if hurt:
   assert hurt['n']['hitUntil']>hurt['n']['time'] and hurt['body'][-1]['pose']==3
   out['hurtProof']={'time':hurt['n']['time'],'hpBefore':health,'hpAfter':hurt['n']['hp'],'source':hurt['body'][-1]['source'],'key':hurt['body'][-1]['key']}
   for j in range(5):
    tick(90);observe('hurt recovery '+str(j))
  else:out['hurtProof']='no actual unshielded hit observed in bounded natural route'
  out['events']=events();out['pointerEvents']=p.evaluate('qaTouches');assert all(v['trusted'] for v in out['pointerEvents'])
  out['pass']=not out['errors']
 except Exception as e:
  out.update(error=str(e)[:1500],traceback=traceback.format_exc()[-2500:])
  try:out['last']=f();out['last'].pop('raw',None);out['events']=events()
  except Exception:pass
 finally:p.close()
 return out
assert A.log.resolve().parent==D and A.log.suffix=='.jsonl'
with A.log.open('x',encoding='utf-8') as file:
 def emit(x):print(json.dumps(x,ensure_ascii=False),file=file,flush=True)
 emit({'kind':'source','base':meta,'candidate':A.candidate,'screenSHA':sha(source),'entrySHA':sha(html.replace(screen,source,1)),'probeSHA':sha(probe(source)+HOOK+OBS)})
 with sync_playwright() as pw:
  b=pw.chromium.launch(executable_path=str(chrome),args=['--no-sandbox','--disable-dev-shm-usage'])
  try:
   for w in ([A.width] if A.width else [320,390]):
    x=run(b,w);emit(x);print(w,x['pass'],x.get('result'),x.get('newDirection'),x.get('error',''),flush=True)
  finally:b.close()
