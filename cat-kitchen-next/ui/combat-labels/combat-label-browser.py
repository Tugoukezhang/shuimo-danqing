"""Real production Canvas rectangle observer. Legal model-generated saved
fixtures explicitly not full native gameplay. No image output or pixel reads."""
from pathlib import Path
import argparse,runpy,hashlib,re,json,subprocess,traceback,math,itertools
from playwright.sync_api import sync_playwright
P=argparse.ArgumentParser();P.add_argument('--candidate',action='store_true');P.add_argument('--width',type=int,choices=(320,390));P.add_argument('--case');P.add_argument('--log',type=Path,required=True);A=P.parse_args()
D=Path(__file__).resolve().parent;ROOT=D.parents[2];R=ROOT/'R50-restored-clean';C=ROOT/'kitchen-next-20261203/restore-git-combat-6a07';CP=C/'combat'
sha=lambda v:hashlib.sha256(v if isinstance(v,bytes) else v.encode()).hexdigest()
html,meta=runpy.run_path(str(CP/'assemble-combat.py'))['build'](R,C,CP)
assert (meta['screenSHA256'],meta['rulesSHA256'],meta['entrySHA256'])==('864898d9a67344ad5076b1e00cccc057f96ee8ab43857efb9d82c8ac572d68d7','a93153ecd1dfaeeec048f2a91d7c8b82a37f535b30387216c59dfeacb74f3ff5','e96770c19638a7d6ee7db4ce0133747be3a6ef41747c672c18b5e53a3c3441a0')
parts=re.findall(r'<script(?:\s[^>]*)?>(.*?)</script>',html,re.S)
old=next(x for x in parts if sha(x)==meta['screenSHA256']);rules=next(x for x in parts if sha(x)==meta['rulesSHA256'])
fixtureSource=(R/'wechat/trail.js').read_text()+'\n'+rules
fixtures=json.loads(subprocess.run(['node',str(D/'legal-label-fixtures.js')],input=fixtureSource,text=True,capture_output=True,check=True).stdout)
src=runpy.run_path(str(D/'r50-label-bridge.py'))['adapt_screen'](old,(D/'combat-labels.js').read_text()) if A.candidate else old
entry=sha(html.replace(old,src,1));probe=src
def edit(a,b):
 global probe
 assert probe.count(a)==1,a
 probe=probe.replace(a,b,1)
def scope_function(start,end,scope,label=False):
 global probe
 x=probe.index(start);y=probe.index(end,x+len(start));chunk=probe[x:y];line=chunk.index('{',chunk.index(')')+1)
 # Parameters may contain arrow/body syntax: these selected functions have
 # straightforward signatures. The first brace after closing ')' is body.
 var='labelActive' if label else 'bodyActive'
 chunk=chunk[:line+1]+f"\n const qaPrev=qaCL.{var};qaCL.{var}="+scope+';try{'+chunk[line+1:]
 last=chunk.rfind('}');chunk=chunk[:last]+f'}}finally{{qaCL.{var}=qaPrev;}}'+chunk[last:];probe=probe[:x]+chunk+probe[y:]
# Read exact actual source drawing transformation for cats/chef and facilities.
bodymark="body(c.kind,pose,pos.x,pos.y,size,face,moving,{age:s.t*1000+clock,actionAge:attack||!ordinaryMarker&&c.skillAt===s.t?Math.min(480,clock):undefined,hitAge:c.hitAt===s.t?Math.max(0,clock-280):undefined,dodge,fog:!!c.fog,contactLead});"
edit(bodymark,"qaCL.bodyActive={role:'cat',id:s.cats.indexOf(c),kind:c.kind,room:c.room,root:pos,size,walk:c.walk};"+bodymark+"qaCL.bodyActive=null;")
scope_function(' function chefMotion(',' function cookingPose(', "{role:'chef',root:{x,y:foot},size,outfit:preview}")
scope_function(' function gunArt(',' function projectile(', "{role:'facility',type,root:{x,y},size,key}")
scope_function(' function fixtureGround50(',' function ', "{role:'facility',type,root:{x:cx,y:cy},size}") 
# Panel capture has exact original rects, not guessed text coordinates.
mark='function panel(x,y,w,h,color,r=8){'
edit(mark,mark+"if(qaCL.labelActive)qaCL.panels.push({...qaCL.labelActive,rect:[x,y,w,h],color,seq:++qaCL.seq});")
# Scope labels in unchanged baseline; candidate adapter will provide a common
# scoped label painter marker instead of these calls (instrumented separately).
if not A.candidate:
 scope_function(' function facilityLevel50(',' function deviceSize48(', "{role:'device',id:'device:'+j,type:item.type,level:item.level,root:{x,y}}",True)
 scope_function(' function defenseRank48(',' function defenseCrowd48(', "{role:'rank',id:'cat:'+s.cats.indexOf(c),rank:c.trailRank,hp:c.hp,maxHp:c.maxHp,captain:!!c.trailCaptain,room:c.room}",True)
 mark="panel(x,y,30,14,'#304738',3);centerLabel(x,y+10,30,text,10,'#f8e7b9');"
 edit(mark,"qaCL.labelActive={role:'count',id:'count:'+i+':'+(part===walking?'walk':'near'),count:part.length-(lead?1:0),room:i};"+mark+"qaCL.labelActive=null;")
 mark="panel(x,y,42,16,'#5c4530',3);centerLabel(x,y+12,42,'来猫 '+missing,10,'#fff0c8');"
 edit(mark,"qaCL.labelActive={role:'missing',id:'missing:'+i,count:missing,room:i};"+mark+"qaCL.labelActive=null;")
else:
 # Candidate draw function scope (adapter's real painter).
 scope_function(' function paintCombatLabel(',' function ', "{...label}",True)
if not A.candidate:
 mark="if(gy>sceneTop&&gy<sceneBottom){panel(gx-20,gy,40,5,"
 edit(mark,"if(gy>sceneTop&&gy<sceneBottom){qaCL.labelActive={role:'doorHp',id:'door:'+room,hp:r.door};panel(gx-20,gy,40,5,")
 mark="3,r.door<30?'#df8165':'#a9d397',1);}"
 edit(mark,mark[:-1]+"qaCL.labelActive=null;}")
# Actual scene geometry, unchanged production pick tables.
mark='const centers=r.floor.map(c=>project(world.cell(c))),cook=project(world.chef),gate=project(world.gate);'
edit(mark,mark+"qaCL.geom={kind:'workshop',room,centers,cook,gate,roomCenters:worlds.map(w=>project({x:w.x+w.w/2,y:w.y+w.h/2}))};")
mark="const trail=R.trailActive(s),travelling=R.trailTravelling(s),project=overviewCamera(),z=project.z;"
edit(mark,mark+"qaCL.geom={kind:'district',room,roomCenters:worlds.map(w=>project({x:w.x+w.w/2,y:w.y+w.h/2})),gates:worlds.map(w=>project(w.gate))};")
mark="g.restore();env.frame(draw);"
edit(mark,"qaCL.ui={page,room,map:s.map,t:s.t,status:s.status,viewH,pageOffset,clip:[0,sceneTop,360,sceneBottom-sceneTop],drawer:sceneDrawer?{kind:sceneDrawer.kind,slot:sceneDrawer.slot}:null,targets:buttons.map(b=>({x:b.x,y:b.y,w:b.w,h:b.h,custom:!!b.hit})),state:{player:s.player,rooms:s.rooms.map(r=>({hp:r.hp,door:r.door,food:r.food,slots:r.slots})),cats:s.cats.map(c=>({kind:c.kind,room:c.room,hp:c.hp,maxHp:c.maxHp,walk:c.walk,inside:!!c.inside,rank:c.trailRank,captain:!!c.trailCaptain,delay:c.delay}))}};"+mark)
html=html.replace(old,probe,1)
HOOK=r"""(()=>{
 const p=CanvasRenderingContext2D.prototype,fr=p.fillRect,ft=p.fillText,di=p.drawImage;
 window.qaCL={id:0,labels:[],panels:[],arts:[],seq:0};
 const main=g=>g.canvas===document.querySelector('canvas');
 const pos=(g,x,y)=>{const m=g.getTransform(),k=360/g.canvas.width;return [(m.a*x+m.c*y+m.e)*k,(m.b*x+m.d*y+m.f)*k]};
 p.fillRect=function(x,y,w,h){if(main(this)&&x===0&&y===0&&w===this.canvas.width&&h===this.canvas.height)qaCL={id:qaCL.id+1,labels:[],panels:[],arts:[],seq:0};return fr.call(this,x,y,w,h)};
 p.fillText=function(t,x,y,...a){if(main(this)){const q=pos(this,x,y),m=this.getTransform(),w=Math.min(this.measureText(t).width,a[0]??Infinity)*Math.abs(m.a)*360/this.canvas.width,l=q[0]-(this.textAlign==='center'?w/2:['end','right'].includes(this.textAlign)?w:0);qaCL.labels.push({text:String(t),x:l+w/2,y:q[1],w,font:this.font,scope:qaCL.labelActive||null})}return ft.call(this,t,x,y,...a)};
 p.drawImage=function(im,...a){if(main(this)&&a.length===8&&typeof assets!=='undefined'&&(qaCL.bodyActive||im===assets.gateArt)){
  const points=[pos(this,a[4],a[5]),pos(this,a[4]+a[6],a[5]),pos(this,a[4],a[5]+a[7]),pos(this,a[4]+a[6],a[5]+a[7])],xs=points.map(p=>p[0]),ys=points.map(p=>p[1]),rect=[Math.min(...xs),Math.min(...ys),Math.max(...xs)-Math.min(...xs),Math.max(...ys)-Math.min(...ys)];
  const key=Object.keys(assets).find(k=>assets[k]===im)||'?';
  if(im===assets.gateArt){const cell=Math.round(a[1]/a[3])*2+Math.round(a[0]/a[2]);if(cell!==3)qaCL.arts.push({role:'gate',cell,key,source:a.slice(0,4),rect,seq:++qaCL.seq});}
  else qaCL.arts.push({...qaCL.bodyActive,key,source:a.slice(0,4),rect,seq:++qaCL.seq,alpha:this.globalAlpha});
 }return di.call(this,im,...a)};
})();"""
URL='http://labels.invalid/play.html';chrome=ROOT/'R49-browser-test/chrome-headless-shell-linux64/chrome-headless-shell'
def intersection(a,b):
 x=max(a[0],b[0]);y=max(a[1],b[1]);r=min(a[0]+a[2],b[0]+b[2]);d=min(a[1]+a[3],b[1]+b[3]);return max(0,r-x)*max(0,d-y)
def union(rs):
 l=min(a[0] for a in rs);t=min(a[1] for a in rs);r=max(a[0]+a[2] for a in rs);b=max(a[1]+a[3] for a in rs);return [l,t,r-l,b-t]
def metrics(v):
 # Union the exact actual plate and its attached HP stroke; count once.
 gs={}
 for q in v['panels']:
  if q['role'] not in ('rank','count','missing','device','doorHp'):continue
  key=(q['role'],q['id']);gs.setdefault(key,[]).append(q)
 labels=[{'role':k[0],'id':k[1],'rect':union([q['rect'] for q in qs]),'panels':qs} for k,qs in gs.items()]
 pair=[{'a':a['id'],'b':b['id'],'area':intersection(a['rect'],b['rect'])} for a,b in itertools.combinations(labels,2) if intersection(a['rect'],b['rect'])>1e-4]
 body=[]
 for a in labels:
  for b in v['arts']:
   if b['role'] not in ('cat','chef','gate','facility'):continue
   if a['role']=='device' and b['role']=='facility' and a['panels'][0].get('root')==b.get('root'):continue # own device badge may touch own base
   area=intersection(a['rect'],b['rect'])
   if area>1e-4:body.append({'label':a['id'],'role':a['role'],'obstacle':b['role'],'area':area})
 clip=v['ui']['clip'];outside=[a['id'] for a in labels if intersection(a['rect'],clip)<a['rect'][2]*a['rect'][3]-1e-4]
 return {'plates':labels,'pairs':pair,'pairArea':sum(a['area'] for a in pair),'bodyPairs':body,'bodyArea':sum(a['area'] for a in body),'outside':outside}
def run(b,w,fixture):
 h=568 if w==320 else 844;p=b.new_page(viewport={'width':w,'height':h},device_scale_factor=2,has_touch=True)
 state=json.dumps(fixture['state'],ensure_ascii=False,separators=(',',':'));out={'kind':'case','variant':'candidate' if A.candidate else 'baseline','viewport':[w,h],'spec':fixture['spec'],'fixtureSHA':sha(state),'samples':[],'actions':[],'errors':[],'pass':False}
 p.route('**/*',lambda r:r.fulfill(status=200,content_type='text/html;charset=utf-8',body=html) if r.request.url==URL else r.abort())
 p.add_init_script("localStorage.setItem('kitchen-room-v1',"+json.dumps(state)+");"+HOOK);p.on('pageerror',lambda e:out['errors'].append(str(e)))
 try:
  p.goto(URL,wait_until='load');p.wait_for_function("Object.values(assets).every(a=>a.naturalWidth)")
  p.clock.install();p.clock.pause_at(p.evaluate('Date.now()/1000')+.25);p.clock.run_for(100)
  box=p.locator('canvas').bounding_box();sc=box['width']/360;out['canvas']=box
  f=lambda:p.evaluate('qaCL')
  def tap(x,y,label):
   p.touchscreen.tap(box['x']+x*sc,box['y']+y*sc);out['actions'].append({'label':label,'xy':[x,y]});p.clock.run_for(34)
  def label(t):
   q=[x for x in f()['labels'] if x['text']==t];assert q,(t,[x['text'] for x in f()['labels']])
   z=q[-1];tap(z['x'],z['y']-4,t)
  def snap(tag):
   v=f();v['tag']=tag;assert v['ui']['t']==fixture['spec']['t'],v['ui']['t']
   v['metrics']=metrics(v);out['samples'].append(v);return v
  label('继续守厨房');v=snap('focused workshop')
  assert v['ui']['page']=='workshop' and v['ui']['room']==fixture['spec']['room']
  label('总图');v=snap('district focus');assert v['ui']['page']=='district'
  if any(x['text']=='全览' for x in v['labels']):label('全览')
  v=snap('district fit')
  label('＋');label('＋');v=snap('district enlarged edge')
  if any(x['text']=='全览' for x in v['labels']):label('全览')
  v=snap('district fit return')
  q=v['geom']['roomCenters'][fixture['spec']['room']];tap(q['x'],q['y'],'actual own room');v=snap('return workshop')
  assert v['ui']['page']=='workshop'
  # True physical owner tile target should continue selecting original object.
  q=v['geom']['centers'][0];tap(q['x'],q['y'],'actual built tile0');v=snap('device drawer actual')
  assert v['ui']['drawer'] and v['ui']['drawer']['kind']=='device' and v['ui']['drawer']['slot']==0
  out['pass']=not out['errors']
 except Exception as e:out.update(error=str(e)[:1500],traceback=traceback.format_exc()[-1600:])
 finally:p.close()
 return out
assert A.log.resolve().parent==D and A.log.suffix=='.jsonl'
with A.log.open('x',encoding='utf-8') as log:
 def emit(o):print(json.dumps(o,ensure_ascii=False),file=log,flush=True)
 emit({'kind':'source','lock':meta,'actualScreen':sha(src),'actualEntry':entry,'probe':sha(probe+HOOK),'legalFixtureSourceSHA':sha((D/'legal-label-fixtures.js').read_bytes()),'fixtures':[{k:v for k,v in x.items() if k!='state'} for x in fixtures]})
 with sync_playwright() as pw:
  b=pw.chromium.launch(executable_path=str(chrome),args=['--no-sandbox','--disable-dev-shm-usage'])
  try:
   for w in ([A.width] if A.width else (320,390)):
    for fc in [x for x in fixtures if not A.case or x['spec']['id']==A.case]:
     q=run(b,w,fc);emit(q);print(w,fc['spec']['id'],q['pass'],q.get('error',''),flush=True)
  finally:b.close()
