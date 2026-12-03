"""Native touch night action timing, source cells, and alpha rectangle geometry.
Reads existing assets only for numeric alpha bounds. No screenshots, image/asset
writes, pixel arrays in output, or complete game entry persistence.
"""
from pathlib import Path
import argparse,hashlib,json,runpy,re,traceback
from datetime import datetime, timezone, timedelta
from PIL import Image
from playwright.sync_api import sync_playwright
P=argparse.ArgumentParser();P.add_argument('--candidate',action='store_true');P.add_argument('--log',required=True,type=Path);P.add_argument('--width',type=int,choices=(320,390));P.add_argument('--kind',choices=('橘猫','长舌猫'));A=P.parse_args()
D=Path(__file__).resolve().parent;ROOT=D.parents[1];BASE=ROOT/'R50-restored-clean';CHECK=ROOT/'kitchen-next-20261203/restore-git-4a2830f'
sha=lambda x:hashlib.sha256(x.encode() if isinstance(x,str) else x).hexdigest()
COMBAT=ROOT/'kitchen-next-20261203/combat-stage2-final'
html,meta=runpy.run_path(str(COMBAT/'assemble-combat.py'))['build'](BASE,CHECK,COMBAT)
assert meta['screenSHA256']=='864898d9a67344ad5076b1e00cccc057f96ee8ab43857efb9d82c8ac572d68d7'
assert meta['rulesSHA256']=='a93153ecd1dfaeeec048f2a91d7c8b82a37f535b30387216c59dfeacb74f3ff5'
assert meta['entrySHA256']=='e96770c19638a7d6ee7db4ce0133747be3a6ef41747c672c18b5e53a3c3441a0'
parts=re.findall(r'<script(?:\s[^>]*)?>(.*?)</script>',html,re.S);old=parts[2];assert sha(old)==meta['screenSHA256'] and sha(parts[1])==meta['rulesSHA256']
assert A.candidate and A.width==390,'Use --candidate --width 390 for final integrated check'
src=old
entry=sha(html.replace(old,src,1));probe=src
def sub(a,b):
 global probe
 assert probe.count(a)==1,a
 probe=probe.replace(a,b,1)
mark='const camera=nightCamera(n,focus,p,height),{sx,sy,ox,oy,scale,project}=camera;'
sub(mark,mark+"""qaNight.night={kind:n.kind,time:n.time,hp:n.hp,food:n.food,at:n.at,next:n.next,goal:n.goal,progress:n.progress,result:n.result,zoom:!!n.zoom,paw:n.paw,skillUntil:n.skillUntil||0,hitUntil:n.hitUntil||0,cd:n.cd,paused:nightPaused,phase,foot:project(p),p,sx,sy,z:scale,clip:[0,54,360,footer-54],rooms:worlds.map((w,i)=>({gate:w.gate,gateScreen:project(w.gate),center:project({x:w.x+w.w/2,y:w.y+w.h/2}),door:n.rooms[i].door,lock:n.rooms[i].nightLock,looted:n.rooms[i].looted})),event:n.event};qaNight.raw=JSON.stringify(n);""")
mark='const leaf=zoom*(project.portrait49?11:10),doorH=zoom*(project.portrait49?33:28),shake=actual?(doorGroup?.hit?sign*KitchenImpactLead.rebound(clock)*zoom*1.1:0):Math.sin(age*Math.PI*5)*flash*zoom*1.1;'
sub(mark,mark+"""if(qaNight.night)qaNight.desc.push({room:i,door:r.door,cell:closed?(paintedDoor<=36?1:0):2,rect:[b.x-leaf+shake,b.y+9*zoom-doorH,2*leaf,doorH],z:zoom});""")
# Capture actual night body invocation, not other actors.
nightstart=probe.index(' function nightPage(){');nightend=probe.index(' const quickNightLabels46=',nightstart)
a=probe[nightstart:nightend];body=re.search(r'   body\(n\.kind,.*?\);',a)
assert body, 'night body anchor'
line=body.group(0)
sub(line,"   qaNight.bodyActive={foot:bp,size:catSize,face:lastNightFace,moving};\n"+line+"\n   qaNight.bodyActive=null;")
mark='function spriteFX(cell,x,y,size,age){'
sub(mark,mark+"if(qaNight.night)qaNight.fx.push({cell,x,y,size,age});")
mark='g.restore();env.frame(draw);'
sub(mark,"qaNight.page=page;qaNight.offset=pageOffset;qaNight.targets=buttons.map(b=>({x:b.x,y:b.y+pageOffset,w:b.w,h:b.h}));"+mark)
html=html.replace(old,probe,1)
HOOK=r"""(()=>{
 const C=CanvasRenderingContext2D.prototype,fr=C.fillRect,ft=C.fillText,di=C.drawImage;
 window.qaNight={id:0,labels:[],leaf:[],desc:[],body:[],fx:[],fxDraw:[]};
 window.qaTouches=[];
 const main=g=>g.canvas===document.querySelector('canvas');
 const pos=(g,x,y)=>{const m=g.getTransform(),k=360/g.canvas.width;return [(m.a*x+m.c*y+m.e)*k,(m.b*x+m.d*y+m.f)*k];};
 C.fillRect=function(x,y,w,h){if(main(this)&&x===0&&y===0&&w===this.canvas.width&&h===this.canvas.height)qaNight={id:qaNight.id+1,labels:[],leaf:[],desc:[],body:[],fx:[],fxDraw:[]};return fr.call(this,x,y,w,h)};
 C.fillText=function(t,x,y,...a){if(main(this)){const q=pos(this,x,y),m=this.getTransform(),w=Math.min(this.measureText(t).width,a[0]??Infinity)*Math.abs(m.a)*360/this.canvas.width;qaNight.labels.push({t:String(t),x:q[0]+(this.textAlign==='center'?0:['end','right'].includes(this.textAlign)?-w/2:w/2),y:q[1]})}return ft.call(this,t,x,y,...a)};
 C.drawImage=function(im,...a){if(main(this)&&a.length===8&&typeof assets!=='undefined'&&(im===assets.gateArt||qaNight.bodyActive||im===assets.vfx34)){
   const d0=pos(this,a[4],a[5]),d1=pos(this,a[4]+a[6],a[5]+a[7]),rect=[Math.min(d0[0],d1[0]),Math.min(d0[1],d1[1]),Math.abs(d0[0]-d1[0]),Math.abs(d0[1]-d1[1])];
   const key=Object.keys(assets).find(k=>assets[k]===im)||'?',r={key,source:a.slice(0,4),rect,d0,d1,alpha:this.globalAlpha};
   if(im===assets.gateArt){r.cell=Math.round(a[1]/a[3])*2+Math.round(a[0]/a[2]);qaNight.leaf.push(r)}
   if(qaNight.bodyActive)qaNight.body.push({...r,...qaNight.bodyActive});
   if(im===assets.vfx34){r.cell=Math.round(a[1]/a[3])*3+Math.round(a[0]/a[2]);qaNight.fxDraw.push(r)}
 }return di.call(this,im,...a)};
 document.addEventListener('pointerup',e=>qaTouches.push({trusted:e.isTrusted,kind:e.pointerType}),true);
})();"""
RULE_OBSERVER=r"""()=>{
 window.qaReceipts=[];
 const snap=n=>({time:n.time,door:n.rooms.map(r=>r.door),food:n.food,hp:n.hp,at:n.at,next:n.next,goal:n.goal,paw:n.paw,skillUntil:n.skillUntil||0,looted:n.rooms.map(r=>r.looted),cd:n.cd,event:n.event});
 const tick=Rules.nightTick,cast=Rules.nightCast;
 Rules.nightTick=function(s,dt,visual){const before=snap(s.night),calls=[];const result=tick(s,dt,(type,pt,gun)=>{calls.push({type,pt,at:s.night.time});if(visual)visual(type,pt,gun)});const after=snap(s.night);if(calls.length||before.food!==after.food||before.hp!==after.hp||before.door.some((d,i)=>d!==after.door[i]))qaReceipts.push({action:'tick',dt,before,after,calls});return result};
 Rules.nightCast=function(n){const before=snap(n),ok=cast(n);qaReceipts.push({action:'cast',ok,before,after:snap(n)});return ok};
}"""
assets_map={'catMotion41':'motion-art/catMotion41.png','founders':'visitor-art/founders.png','flight':'visitor-art/flight.png','gateArt':'kitchen-skin/gateArt.png'}
# Numeric alpha bbox only; exact alpha bounds do not identify an anatomical paw.
bounds_cache={}
def bbox(key,source):
    k=(key,tuple(source))
    if key not in assets_map:return None
    if k not in bounds_cache:
        x,y,w,h=map(round,source)
        with Image.open(BASE/'wechat'/assets_map[key]) as im:
            aa=im.getchannel('A').crop((x,y,x+w,y+h));bounds_cache[k]=aa.point(lambda v:255 if v>=16 else 0).getbbox()
    return bounds_cache[k]
def projected_alpha(v):
    a=bbox(v['key'],v['source'])
    if not a:return None
    l,t,r,b=a;sw,sh=v['source'][2:];x0,y0=v['d0'];x1,y1=v['d1'];x=[x0+(x1-x0)*l/sw,x0+(x1-x0)*r/sw];y=[y0+(y1-y0)*t/sh,y0+(y1-y0)*b/sh]
    return [min(x),min(y),max(x),max(y)]
def edge_measure(v,i):
    if not v['body'] or not v['desc']:return None
    d=next((q for q in v['desc'] if q['room']==i),None)
    if not d:return None
    leaves=[q for q in v['leaf'] if q['cell']==d['cell'] and max(abs(a-b) for a,b in zip(q['rect'],d['rect']))<.4]
    if not leaves:return None
    b=v['body'][-1];a=projected_alpha(b);gate=projected_alpha(leaves[0])
    if a is None or gate is None:return None
    face=-1 if b['face']<0 else 1
    gap=a[0]-gate[2] if face<0 else gate[0]-a[2]
    yOverlap=max(0,min(a[3],gate[3])-max(a[1],gate[1]))
    return {'method':'alpha>=16 whole-cell bounding frontier horizontal signed gap; not anatomical paw contact','bodyAtlas':b['key'],'bodySource':b['source'],'bodyAlphaBounds':a,'leafSource':leaves[0]['source'],'leafAlphaBounds':gate,'frontGap':gap,'verticalBboxOverlap':yOverlap,'face':face}
URL='http://night-action.invalid/play.html';chrome=ROOT/'R49-browser-test/chrome-headless-shell-linux64/chrome-headless-shell'
def run(browser,w,kind):
 h=568 if w==320 else 844;p=browser.new_page(viewport={'width':w,'height':h},device_scale_factor=2,has_touch=True)
 out={'kind':kind,'viewport':[w,h],'samples':[],'actions':[],'errors':[],'pass':False,'negative':[]}
 p.route('**/*',lambda r:r.fulfill(status=200,content_type='text/html;charset=utf-8',body=html) if r.request.url==URL else r.abort());p.add_init_script(HOOK);p.on('pageerror',lambda e:out['errors'].append(str(e)))
 try:
  p.goto(URL,wait_until='load');p.wait_for_function("Object.values(assets).every(a=>a.naturalWidth)",timeout=20000);p.evaluate(RULE_OBSERVER)
  origin=datetime(2026,1,1,0,0,0,tzinfo=timezone.utc);p.clock.install(time=origin);p.clock.pause_at(origin+timedelta(seconds=1));p.clock.run_for(100)
  box=p.locator('canvas').bounding_box();sc=box['width']/360;out['canvas']=box
  f=lambda:p.evaluate('qaNight');receipts=lambda:p.evaluate('qaReceipts')
  def tick(ms):p.clock.run_for(ms)
  def tap(x,y,name,ms=34):
   p.touchscreen.tap(box['x']+x*sc,box['y']+y*sc);out['actions'].append({'label':name,'xy':[x,y]});tick(ms)
  def label(t,first=False,ms=34):
   q=[v for v in f()['labels'] if v['t']==t];assert q,(t,[v['t'] for v in f()['labels']])
   v=q[0] if first else q[-1];tap(v['x'],v['y']-4,t,ms)
  i=0 if kind=='橘猫' else 1
  def snapshot(tag):
   v=f();v['tag']=tag
   if v.get('raw'):
    v['stateSHA']=sha(v.pop('raw'))
    v['edge']=edge_measure(v,i)
   # Full numeric body/leaf/effect draws but no asset bytes.
   out['samples'].append(v);return v
  def n():return f()['night']
  assert f()['page']=='title'
  label('猫咪夜访');label('实时潜入');label(kind,first=True);label('新手 · 1份');label('开始潜入')
  assert n()['kind']==kind
  if '全览' in [x['t'] for x in f()['labels']]:label('全览')
  snapshot('initial')
  room=n()['rooms'][i];tap(room['center']['x'],room['center']['y'],'actual pantry route room'+str(i))
  assert n()['goal']==7+i
  if '看近景' in [x['t'] for x in f()['labels']]:label('看近景')
  for _ in range(240):
   hits=[r for r in receipts() if r['action']=='tick' and any(c['type']==6 for c in r.get('calls',[]))]
   if hits:break
   assert n()['result']=='live';tick(16)
  assert hits,'no actual basic damage'
  hit=hits[0];out['firstPaw']=hit
  assert hit['before']['door'][i]-hit['after']['door'][i]==14 and n()['at']==n()['next']==3+i,hit
  t0=hit['after']['time'];first=snapshot('first true basic paw')
  tick(16);snapshot('first positive effect sample');tick(64);sample=snapshot('basic before pause')
  assert n()['time']-t0<.3 and n()['result']=='live'
  label('暂停',ms=32);paused=snapshot('pause begin');assert paused['night']['paused']
  tick(240);mid=snapshot('pause 240ms')
  tick(600);end=snapshot('pause 840ms')
  assert paused['stateSHA']==mid['stateSHA']==end['stateSHA'],(paused['night'],end['night'])
  def contact_fx(v):
   gate=v['night']['rooms'][i]['gateScreen']
   return [q for q in v['fx'] if q['cell']==6 and abs(q['x']-gate['x'])<2 and abs(q['y']-gate['y'])<2]
  pa=contact_fx(paused);em=contact_fx(mid);en=contact_fx(end)
  assert pa,('effect absent at pause start',paused['fx'])
  out['pause']={'beginAge':pa[0]['age'],'midAge':em[0]['age'] if em else None,'endAge':en[0]['age'] if en else None,'stateUnchanged':True}
  if A.candidate:
   assert em and en and abs(pa[0]['age']-em[0]['age'])<1e-8 and abs(pa[0]['age']-en[0]['age'])<1e-8,out['pause']
  else:
   assert not en and (not em or em[0]['age']>pa[0]['age']),out['pause'];out['negative'].append('VFX ages/expires during actual paused rule time')
  label('继续夜访',ms=16);snapshot('resume')
  # Only rule-clock elapsed samples, including end of the 560ms effect.
  goals=[.24,.36,.48,.61]
  for elapsed in goals:
   for _ in range(80):
    if n()['time']-t0>=elapsed:break
    tick(16)
   snapshot('basic elapsed '+str(elapsed))
  assert not contact_fx(out['samples'][-1]),('ordinary fx still visible after .56',out['samples'][-1]['fx'])
  assert n()['at']==n()['next']==3+i and n()['result']=='live',n()
  before=n();label('破闩' if kind=='橘猫' else '伸舌取食',ms=16)
  cast=next(r for r in reversed(receipts()) if r['action']=='cast')
  assert cast['ok'],cast
  if kind=='橘猫':assert cast['before']['door'][i]-cast['after']['door'][i]==47,cast
  else:assert cast['after']['food']-cast['before']['food']==1 and cast['after']['looted'][i],cast
  out['cast']=cast
  snapshot('true explicit skill')
  for ms in (80,120,160,200):
   tick(ms);snapshot('skill extra '+str(ms))
  # Identify actual body source cells on uninjured, stationary basic frames.
  basic=[v for v in out['samples'] if v.get('night') and v['night']['paw']>.28 and not v['night']['skillUntil']>v['night']['time'] and not v['night']['hitUntil']>v['night']['time'] and v['night']['at']==v['night']['next']==i+3 and v['body']]
  skills=[v for v in out['samples'] if v.get('night') and v['night']['skillUntil']>v['night']['time'] and not v['night']['hitUntil']>v['night']['time'] and v['body']]
  assert basic and skills,('uninjured samples missing',len(basic),len(skills))
  out['basicCells']=[{'tag':v['tag'],'key':v['body'][-1]['key'],'source':v['body'][-1]['source'],'t':v['night']['time'],'edge':v['edge']} for v in basic]
  out['skillCells']=[{'tag':v['tag'],'key':v['body'][-1]['key'],'source':v['body'][-1]['source'],'t':v['night']['time'],'edge':v['edge']} for v in skills]
  if kind=='橘猫':
   assert all(v['key']=='catMotion41' and v['source'][1]==192 for v in out['basicCells'])
   if A.candidate:assert all(v['key']=='founders' and v['source'][0]==352 for v in out['skillCells'])
   else:
    assert all(v['key']=='catMotion41' and v['source'][1]==192 for v in out['skillCells'])
    out['negative'].append('explicit bash used identical generic normal-attack row')
  else:
   assert all(v['key']=='flight' and v['source'][0]==352 for v in out['skillCells'])
   if A.candidate:assert all(v['key']=='flight' and v['source'][0]==0 for v in out['basicCells'])
   else:
    assert all(v['key']=='flight' and v['source'][0]==352 for v in out['basicCells'])
    out['negative'].append('ordinary 14-damage paw used exactly the special reach skill cell')
  out['receipts']=receipts();out['trustedTouches']=sum(x['trusted'] and x['kind']=='touch' for x in p.evaluate('qaTouches'))
  out['pass']=not out['errors'] and out['trustedTouches']==len(out['actions'])
 except Exception as e:
  out.update(error=str(e)[:1800],traceback=traceback.format_exc()[-2000:])
  try:out['last']=f();out['last'].pop('raw',None);out['receipts']=receipts()
  except Exception:pass
 finally:p.close()
 return out
assert A.log.resolve().parent==D and A.log.suffix=='.jsonl'
with A.log.open('x',encoding='utf-8') as log:
 def emit(o):print(json.dumps(o,ensure_ascii=False),file=log,flush=True)
 emit({'kind':'source','lock':meta,'candidate':A.candidate,'actualScreen':sha(src),'actualEntry':entry,'probe':sha(probe+HOOK+RULE_OBSERVER),'assets':{k:sha((BASE/'wechat'/v).read_bytes()) for k,v in assets_map.items()}})
 with sync_playwright() as pw:
  b=pw.chromium.launch(executable_path=str(chrome),args=['--no-sandbox','--disable-dev-shm-usage','--disable-gpu-shader-disk-cache','--disable-cache','--disk-cache-size=1','--media-cache-size=1'])
  try:
   for w in ([A.width] if A.width else (320,390)):
    for k in ([A.kind] if A.kind else ('橘猫','长舌猫')):
     r=run(b,w,k);emit(r);print(w,k,r['pass'],r.get('pause'),r.get('negative'),r.get('error',''),flush=True)
  finally:b.close()
