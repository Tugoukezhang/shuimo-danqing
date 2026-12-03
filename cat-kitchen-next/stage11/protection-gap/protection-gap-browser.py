"""Exact Stage10/11 zero-buffer breaker native numeric probe. Saved state
comes from actual legal model rule actions and natural spawn, then real
touch resume/room/focus/fit, real R.second contact, pause and expiry.
No pixels/screenshots/generated HTML or product writes."""
from pathlib import Path
import argparse,runpy,json,subprocess,re,hashlib,traceback
from datetime import datetime,timezone,timedelta
from playwright.sync_api import sync_playwright
A=argparse.ArgumentParser();A.add_argument('--variant',choices=['base','jam','fit'],required=True);A.add_argument('--width',type=int,choices=[320,390]);A.add_argument('--case',choices=['zero','positive','dense'],default='zero');A.add_argument('--log',type=Path,required=True);A.add_argument('--expected-screen');A.add_argument('--expected-entry');args=A.parse_args()
D=Path(__file__).resolve().parent;N=D.parents[1];ROOT=N.parent;B=ROOT/'R50-restored-clean';C=N/'restore-git-ui-8f2ad82';G=N/'restore-git-game-22c99c9';U=N/'restore-git-release-fbe67f5';T=N/'restore-git-ground-d1f15f9';S=N/'restore-git-causal-dfcf8d3';V=N/'restore-git-readable-e263e12';X=N/'restore-git-stage10-d6ddd4d'
sha=lambda v:hashlib.sha256(v if isinstance(v,bytes) else v.encode()).hexdigest();jsha=lambda o:sha(json.dumps(o,ensure_ascii=False,separators=(',',':')))
html,meta,parts=runpy.run_path(str(X/'assemble-stage10.py'))['build_sources'](B,C,X,game=G,release=U,ground=T,causal=S,readability=V)
BASE={'screenSHA256':'75e192607a29e953570ecad333a9190b51198891e5beb634abe1eada147fc897','entrySHA256':'f45888803818722096dc8c1c2448a355921f687db8c328ce05803ea94dc62981','rulesSHA256':'8e91bde3ddbf76029493b14f2ae2b2e43501c01295b762400313e3a6fe25a941','hostSHA256':'4fce83a029913d0f824338d9fc5f769b606e49121b5670a50560d56d1aea41b2','nativeSHA256':'ed54f25576af07ec35a46275db41c72c14101bba7efe4b987411aaa5c14e7fa9'}
assert all(meta[k]==v for k,v in BASE.items()) and sha(parts['screen'])==BASE['screenSHA256'] and sha(html)==BASE['entrySHA256']
old=parts['screen'];src=old
if args.variant in ('jam','fit'):
 src=runpy.run_path(str(D/'protection-gap-adapter.py'))['adapt_screen'](old,(D/'protection-gap.json').read_text(),BASE['screenSHA256'])
 if args.variant=='fit':
  src=runpy.run_path(str(D/'protection-fit-adapter.py'))['adapt_screen'](src,(D/'protection-fit.json').read_text(),sha(src))
 assert args.expected_screen and args.expected_entry and sha(src)==args.expected_screen and sha(html.replace(old,src,1))==args.expected_entry
entry=sha(html.replace(old,src,1));probe=src
def edit(a,b):
 global probe
 assert probe.count(a)==1,a[:100];probe=probe.replace(a,b,1)
# Exact body calls and existing label actual panels.
edit(' function draw(now){',""" const qaWrap=(fn,expr,key='body')=>function(...a){const p=qaS[key];qaS[key]=expr(a);try{return fn(...a);}finally{qaS[key]=p;}};
 chefMotion=qaWrap(chefMotion,a=>({role:'chef',root:[a[1],a[2]],size:a[3]}));
 gunArt=qaWrap(gunArt,a=>({role:'device',type:a[0],root:[a[1],a[2]],size:a[3]}));
 fixtureGround50=qaWrap(fixtureGround50,a=>({role:'device',type:a[0],root:[a[1],a[2]],size:a[3]}));
 paintCombatLabel=qaWrap(paintCombatLabel,a=>({role:a[0].role,id:a[0].id,rect:a[1]}),'labelScope');
 function draw(now){now=qaS.step();""")
i=probe.index('function defenseBody(');j=probe.find('\n function ',i+2);part=probe[i:j];m=re.search(r'body\(c\.kind,.*?\);',part,re.S);assert m;m=m.group(0)
edit(m,"qaS.body={role:'cat',kind:c.kind,root:[pos.x,pos.y],size};"+m+"qaS.body=null;")
edit('genShot.contactResultMeta=(actor,mark,detail)=>{',"genShot.contactResultMeta=(actor,mark,detail)=>{if(detail.room===qaS.targetRoom)qaReceipts.push({actor:{kind:actor.kind,trait:actor.trait||null,room:actor.room},receipt:JSON.parse(JSON.stringify(detail))});")
edit('function spriteFX(cell,x,y,size,age){',"function spriteFX(cell,x,y,size,age){qaS.pulses.push([cell,x,y,size,age]);")
edit('function panel(x,y,w,h,color,r=8){','function panel(x,y,w,h,color,r=8){if(qaS.labelScope)qaS.labelRects.push({role:qaS.labelScope.role,id:qaS.labelScope.id,rect:[x,y,w,h]});')
edit('const tokens=KitchenProtectionState.read(s,r,R.trailRoomActive(s,i),R.levels);',"const tokens=KitchenProtectionState.read(s,r,R.trailRoomActive(s,i),R.levels);qaS.reads.push({room:i,tokens});")
edit('if(v){KitchenProtectionState.paint(g,v,panel);occupied.push(v.rect);}',"qaS.placement.push({room:i,tokens,placed:v});if(v){qaS.marker=true;KitchenProtectionState.paint(g,v,panel);qaS.marker=false;occupied.push(v.rect);}")
edit('if(fallback.length){KitchenProtectionState.paintInline(g,fallback);occupied.push(...fallback.map(v=>v.rect));}',"qaS.inline.push({room:i,rows:fallback});if(fallback.length){qaS.marker=true;KitchenProtectionState.paintInline(g,fallback);qaS.marker=false;occupied.push(...fallback.map(v=>v.rect));}")
mark="fitText(x2+4,b-(protectedStatus?4:3),status,w2-8,protectedStatus?10:12,'#f1e3c3',650);"
edit(mark,"qaS.statusScope={name,status,protectedStatus,box:[x2,b-15,w2,15]};"+mark+"qaS.statusScope=null;")
edit('const centers=r.floor.map(c=>project(world.cell(c))),cook=project(world.chef),gate=project(world.gate);','const centers=r.floor.map(c=>project(world.cell(c))),cook=project(world.chef),gate=project(world.gate);qaS.geom={cook,gate,centers};')
mark="const trail=R.trailActive(s),travelling=R.trailTravelling(s),project=overviewCamera(),z=project.z;"
edit(mark,mark+"qaS.mapCenters=worlds.map(w=>project({x:w.x+w.w/2,y:w.y+w.h/2}));qaS.mapGates=worlds.map(w=>project(w.gate));qaS.mapChefs=worlds.map(w=>project(w.chef));")
edit('g.restore();env.frame(draw);',"""qaS.ui={page,room,t:s.t,status:s.status,clock,paused:scenePaused,drawer:sceneDrawer?.kind||null,clip:[0,sceneTop,360,sceneBottom-sceneTop],raw:JSON.stringify(s),targets:buttons.map(b=>[b.x,b.y,b.w,b.h,!!b.hit]),states:s.rooms.map((r,i)=>({i,active:R.trailRoomActive(s,i),hp:r.hp,door:r.door,food:r.food,shield:r.shield||0,barrier:r.barrier||0,ready:!!r.valveReady,ward:R.levels(r,'aegis'),valve:R.levels(r,'valve'),jam:r.wardJammedUntil||0}))};g.restore();env.frame(draw);""")
subprocess.run(['node','--check'],input=probe,text=True,capture_output=True,check=True);html=html.replace(old,probe,1)
HOOK=r"""(()=>{const p=CanvasRenderingContext2D.prototype,fr=p.fillRect,ft=p.fillText,di=p.drawImage;window.qaReceipts=[];let now=0;
const q=window.qaS={step:()=>now+=20,targetRoom:QA_TARGET,texts:[],arts:[],labelRects:[],pulses:[],reads:[],placement:[],inline:[]};window.qaTouch=[];
const main=g=>g.canvas===document.querySelector('canvas');const pos=(g,x,y)=>{const m=g.getTransform(),k=360/g.canvas.width;return [(m.a*x+m.c*y+m.e)*k,(m.b*x+m.d*y+m.f)*k]};
p.fillRect=function(x,y,w,h){if(main(this)&&x===0&&y===0&&w===this.canvas.width&&h===this.canvas.height){q.texts=[];q.arts=[];q.labelRects=[];q.pulses=[];q.reads=[];q.placement=[];q.inline=[];q.statusScope=null;q.geom=null;q.mapCenters=null;q.mapGates=null;q.mapChefs=null;}return fr.call(this,x,y,w,h)};
p.fillText=function(t,x,y,...a){if(main(this)){const z=pos(this,x,y),m=this.getTransform(),w=Math.min(this.measureText(t).width,a[0]??Infinity)*Math.abs(m.a)*360/this.canvas.width,l=z[0]-(this.textAlign==='center'?w/2:['end','right'].includes(this.textAlign)?w:0);q.texts.push({text:String(t),x:l+w/2,y:z[1],w,font:this.font,marker:!!q.marker,scope:q.statusScope||null});}return ft.call(this,t,x,y,...a)};
p.drawImage=function(im,...a){if(main(this)&&a.length===8&&typeof assets!=='undefined'&&(q.body||im===assets.gateArt)){const points=[pos(this,a[4],a[5]),pos(this,a[4]+a[6],a[5]),pos(this,a[4],a[5]+a[7]),pos(this,a[4]+a[6],a[5]+a[7])],xs=points.map(p=>p[0]),ys=points.map(p=>p[1]),rect=[Math.min(...xs),Math.min(...ys),Math.max(...xs)-Math.min(...xs),Math.max(...ys)-Math.min(...ys)];if(im===assets.gateArt){const cell=Math.round(a[1]/a[3])*2+Math.round(a[0]/a[2]);if(cell!==3)q.arts.push({role:'gate',cell,rect,source:a.slice(0,4)});}else q.arts.push({...q.body,rect,source:a.slice(0,4)});}return di.call(this,im,...a)};
document.addEventListener('pointerup',e=>qaTouch.push({trusted:e.isTrusted,type:e.pointerType}),true);
})();"""
F=D/'legal-breaker-fixtures.json';z=json.loads(F.read_text());ids={'zero':'classic-0-0-3-ward1-t66','positive':'classic-0-0-3-ward2-t66','dense':'classic-0-0-0-ward3-t108'}
fc=next(x for x in z['fixtures'] if x['id']==ids[args.case]);URL='http://stage11-protection.invalid/play.html';chrome=ROOT/'R49-browser-test/chrome-headless-shell-linux64/chrome-headless-shell'
def inter(a,b):return max(0,min(a[0]+a[2],b[0]+b[2])-max(a[0],b[0]))*max(0,min(a[1]+a[3],b[1]+b[3])-max(a[1],b[1]))
def run(b,w):
 h=568 if w==320 else 844;p=b.new_page(viewport={'width':w,'height':h},device_scale_factor=2,has_touch=True);target=fc['spec']['target'];state=json.dumps(fc['pre'],ensure_ascii=False,separators=(',',':'));o={'kind':'case','variant':args.variant,'viewport':[w,h],'fixture':fc['id'],'fixtureSHA':sha(state),'spec':fc['spec'],'summary':fc['summary'],'samples':[],'actions':[],'errors':[],'pass':False}
 p.route('**/*',lambda rr:rr.fulfill(status=200,content_type='text/html;charset=utf-8',body=html) if rr.request.url==URL else rr.abort());p.add_init_script("if(localStorage.getItem('kitchen-room-v1')===null)localStorage.setItem('kitchen-room-v1',"+json.dumps(state)+");"+HOOK.replace('QA_TARGET',str(target)));p.on('pageerror',lambda e:o['errors'].append(str(e)))
 try:
  p.goto(URL,wait_until='load');p.wait_for_function('Object.values(assets).every(a=>a.naturalWidth)');dt=datetime(2026,1,1,tzinfo=timezone.utc);p.clock.install(time=dt);p.clock.pause_at(dt+timedelta(seconds=1));p.clock.run_for(100)
  box=p.locator('canvas').bounding_box();sc=box['width']/360;o['canvas']=box
  f=lambda:p.evaluate('qaS')
  def tap(x,y,t):
   p.touchscreen.tap(box['x']+x*sc,box['y']+y*sc);o['actions'].append({'label':t,'xy':[x,y]});p.clock.run_for(34)
  def label(t):
   q=[v for v in f()['texts'] if v['text']==t and not v['marker']];assert q,(t,[v['text'] for v in f()['texts']]);z=q[-1];tap(z['x'],z['y']-4,t)
  def snap(tag):
   v=f();u=v['ui'];raw=u.pop('raw');v['stateSHA']=sha(raw);v['artsSHA']=jsha(v['arts']);v['targetsSHA']=jsha(u['targets']);v['tag']=tag;v['target']=u['states'][target];v['markerOverlap']=[];v['visibleTokens']=[]
   for q in v['placement']:
    if q['placed']:
     vs=q['placed'];v['visibleTokens'] += [{'room':q['room'],'kind':x['kind'],'text':x['text'],'rect':vs['rect']} for row in vs['rows'] for x in row]
     for ob in v['arts']+v['labelRects']:
      area=inter(vs['rect'],ob['rect'])
      if area>1e-4:v['markerOverlap'].append({'room':q['room'],'role':ob['role'],'rect':ob['rect'],'area':area})
   for q in v['inline']:
    for x in q['rows']:
     v['visibleTokens'].append({'room':q['room'],**x})
     for ob in v['arts']+v['labelRects']:
      area=inter(x['rect'],ob['rect'])
      if area>1e-4:v['markerOverlap'].append({'room':q['room'],'role':ob['role'],'rect':ob['rect'],'area':area,'inline':True})
   v.pop('arts');v.pop('labelRects');v['texts']=[a for a in v['texts'] if a['marker'] or a['scope'] or '停蓄' in a['text']];o['samples'].append(v);return v
  def advance(t,clock=20):
   for _ in range(220):
    u=f()['ui']
    if u['t']>t or u['t']==t and u['clock']>=clock or u['status']!='live':break
    p.clock.run_for(17)
   return f()['ui']
  def to_fit():
   label('总图');assert f()['ui']['page']=='district'
   if any(x['text']=='全览' for x in f()['texts']):label('全览')
  def choose_target():
   g=f()['mapCenters'][target];tap(g['x'],g['y'],'actual target room');assert f()['ui']['page']=='workshop' and f()['ui']['room']==target
  label('继续守厨房');assert f()['ui']['page']=='workshop'
  if target!=fc['spec']['player']:to_fit();snap('actual pre fit');choose_target()
  v=snap('pre jam workshop');assert v['ui']['t']==fc['summary']['before']['t'] and v['target']['barrier']==fc['summary']['before']['barrier']
  jt=fc['summary']['after']['t'];advance(jt,20);v=snap('actual jam commit');assert v['ui']['t']==jt and v['target']['jam']==fc['summary']['after']['jam'] and v['target']['barrier']==fc['summary']['after']['barrier']
  # Sample actual short absorption pulse during committed beat, not the
  # persistent marker; actual event metadata remains separately recorded.
  advance(jt,180);snap('actual contact 180ms');advance(jt,360);snap('actual contact 360ms')
  label('暂停');v=snap('paused');assert v['ui']['paused']
  p.clock.run_for(1100);q=snap('paused 1100ms');assert q['stateSHA']==v['stateSHA'] and q['ui']['clock']==v['ui']['clock']
  label('继续守厨房');snap('resume actual')
  if f()['ui']['status']=='live':
   to_fit();v=snap('jam fit');assert v['ui']['t']==jt
   choose_target();snap('jam focus return')
  for tick in range(jt+1,min(jt+6,120)):
   u=advance(tick,100);v=snap('actual next tick')
   if u['status']!='live':break
  o['receipts']=p.evaluate('qaReceipts');o['trustedTouch']=p.evaluate('qaTouch')
  assert o['trustedTouch'] and all(x['trusted'] and x['type']=='touch' for x in o['trustedTouch'])
  o['pass']=not o['errors']
 except Exception as e:o.update(error=str(e)[:1200],trace=traceback.format_exc()[-1500:])
 finally:p.close()
 return o
assert args.log.resolve().parent==D and args.log.suffix=='.jsonl'
with args.log.open('x',encoding='utf8') as log:
 def emit(o):print(json.dumps(o,ensure_ascii=False,separators=(',',':')),file=log,flush=True)
 emit({'kind':'source','base':BASE,'actualScreen':sha(src),'actualEntry':entry,'rulesSHA':sha(parts['rules']),'probeSHA':sha(probe+HOOK),'fixtureSourceSHA':sha(F.read_bytes()),'case':fc['id'],'notPerf':True})
 with sync_playwright() as pw:
  b=pw.chromium.launch(executable_path=str(chrome),args=['--no-sandbox','--disable-dev-shm-usage'])
  try:
   for w in ([args.width] if args.width else [320,390]):
    q=run(b,w);emit(q);print(w,fc['id'],q['pass'],q.get('error',''),flush=True)
  finally:b.close()
