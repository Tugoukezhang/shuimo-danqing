"""Exact four-module checkpoint, native lobby traversal/order observations.
Only numeric Canvas draw traces and local source alpha. Nothing raster is emitted.
"""
from pathlib import Path
import argparse,hashlib,json,math,re,runpy,subprocess,copy,traceback
from PIL import Image
from playwright.sync_api import sync_playwright
arg=argparse.ArgumentParser();arg.add_argument('--after',action='store_true');arg.add_argument('--map',type=int,choices=[0,18]);arg.add_argument('--width',type=int,choices=[320,390]);arg.add_argument('--out',type=Path);opt=arg.parse_args()
own=Path(__file__).resolve().parent;root=own.parents[1];base=root/'R50-restored-clean';checkout=own.parent/'restore-git-4a2830f'
digest=lambda s:hashlib.sha256(s if isinstance(s,bytes) else s.encode()).hexdigest()
finger=lambda v:digest(json.dumps(v,sort_keys=True,ensure_ascii=False))
entry,manifest=runpy.run_path(str(checkout/'tools/assemble-r50.py'))['build'](base,checkout,True,True)
assert (manifest['screenSHA256'],manifest['rulesSHA256'],manifest['entrySHA256'])==('7615204232b7c79eeed451e47bed6df0b6851977dfbf7ec45853e200bb57f3c2','1df141b57568b8bc01234e3b30d27dcba57f1091c869cf0100bc4cede1d44437','66382ee3bba48a282bcfbd5510b2786ae509651b95712c01e324e63b1c5690a3')
parts=re.findall(r'<script(?:\s[^>]*)?>(.*?)</script>',entry,re.S);assert len(parts)==4
screen=next(s for s in parts if digest(s)==manifest['screenSHA256']);rules=next(s for s in parts if digest(s)==manifest['rulesSHA256'])
# Use the very same checkpoint rules to produce legitimate untouched new foyer
# fixtures in Node VM, not a modified save and not a later R50 branch.
setup="""const fs=require('node:fs'),vm=require('node:vm'),v=JSON.parse(fs.readFileSync(0,'utf8'));
const c=vm.createContext({}); const ans=vm.runInContext(v.trail+'\\n'+v.rules+'\\n'+
'JSON.stringify([0,18].map(map=>{const s=Rules.create(map,false,{wins:0,rounds:0,firstGuide:"done",outfit:0});Rules.trailCalibrate(s,"standard",305419896);Rules.trailLobbyInit(s);const l=Rules.mapLayout(map,2);return{map,s,geometry:{nodes:l.nodes,links:l.links,rooms:l.worlds.map(w=>({x:w.x,y:w.y,w:w.w,h:w.h})),routes:l.nodes.map((_,i)=>l.nodes.map((_,j)=>l.route(i,j)))}}}))',c);process.stdout.write(ans);"""
fixtures={x['map']:x for x in json.loads(subprocess.check_output(['node','-e',setup],input=json.dumps({'trail':parts[0],'rules':rules}),text=True))}
if opt.after:
 adapter=runpy.run_path(str(own/'r50-depth-adapter.py'));mod=(own/'lobby-depth.js').read_text();new=adapter['adapt_screen'](screen,mod);assert new.startswith(mod+'\n') and entry.count(screen)==1
 entry=entry.replace(screen,new,1);manifest.update(screenSHA256=digest(new),entrySHA256=digest(entry))
 subprocess.run(['node','--check'],input=new,text=True,capture_output=True,check=True)
asset_paths={'garments':'wardrobe-art/garments.png','chefMotion41':'motion-art/chefMotion41.png','catMotion41':'motion-art/catMotion41.png','founders':'visitor-art/founders.png'}
alpha={};cells={}
for name,path in asset_paths.items():
 with Image.open(base/'wechat'/path) as src:alpha[name]=src.convert('RGBA').getchannel('A')
def sample_meta(sprite):
 token=(sprite['key'],*sprite['crop'])
 if token in cells:return cells[token]
 sx,sy,w,h=(int(v)for v in sprite['crop']);im=alpha[sprite['key']].crop((sx,sy,sx+w,sy+h));data=im.tobytes()
 points=[(i%w,i//w)for i,b in enumerate(data)if b>=32];assert points
 bounds=[min(x for x,y in points),min(y for x,y in points),max(x for x,y in points)+1,max(y for x,y in points)+1]
 cells[token]={'w':w,'h':h,'data':data,'bbox':bounds,'key':sprite['key'],'crop':sprite['crop']}
 return cells[token]
def silhouette(s):
 m=sample_meta(s);l,t,r,b=m['bbox'];w,h=m['w'],m['h']
 if s['mirror']:l,r=w-r,w-l
 return (s['left']+s['w']*l/w,s['top']+s['h']*t/h,s['left']+s['w']*r/w,s['top']+s['h']*b/h)
def hit_alpha(s,x,y):
 m=sample_meta(s);w,h=m['w'],m['h'];ix=math.floor((x-s['left'])*w/s['w']);iy=math.floor((y-s['top'])*h/s['h'])
 if not (0<=ix<w and 0<=iy<h):return False
 if s['mirror']:ix=w-1-ix
 return m['data'][iy*w+ix]>=32
def shared_centers(a,b,stage_bottom):
 p,q=silhouette(a),silhouette(b);L=max(0,p[0],q[0]);T=max(54,p[1],q[1]);R=min(360,p[2],q[2]);B=min(stage_bottom,p[3],q[3])
 if L>=R or T>=B:return 0
 return sum(hit_alpha(a,x+.5,y+.5) and hit_alpha(b,x+.5,y+.5) for x in range(math.ceil(L-.5),math.ceil(R-.5))for y in range(math.ceil(T-.5),math.ceil(B-.5)))
observe=r"""(()=>{
 const proto=CanvasRenderingContext2D.prototype,draw=proto.drawImage,text=proto.fillText,rect=proto.fillRect,stroke=proto.stroke,begin=proto.beginPath,ellipse=proto.ellipse;
 const ell=new WeakMap();window.depthSample={id:0,paint:[],labels:[],rings:[]};let main=null;
 const active=c=>{main=main||document.querySelector('canvas');return c.canvas===main;};
 const xy=(c,x,y)=>{const m=c.getTransform(),k=360/c.canvas.width;return [(m.a*x+m.c*y+m.e)*k,(m.b*x+m.d*y+m.f)*k];};
 proto.fillRect=function(x,y,w,h){if(active(this)&&x===0&&y===0&&w===this.canvas.width&&h===this.canvas.height)depthSample={id:depthSample.id+1,paint:[],labels:[],rings:[]};return rect.apply(this,arguments)};
 proto.drawImage=function(im,...a){if(active(this)&&typeof assets!=='undefined'&&a.length===8){
  const key=['rooms29','r43Rooms','greenhouse','clocktower','garments','chefMotion41','catMotion41','founders'].find(k=>assets[k]===im);
  if(key){const q=xy(this,a[4],a[5]),r=xy(this,a[4]+a[6],a[5]+a[7]),m=this.getTransform();
   depthSample.paint.push({key,crop:a.slice(0,4),sheet:[im.width,im.height],left:Math.min(q[0],r[0]),top:Math.min(q[1],r[1]),w:Math.abs(r[0]-q[0]),h:Math.abs(r[1]-q[1]),mirror:m.a<0,sequence:depthSample.paint.length});}
 }return draw.call(this,im,...a)};
 proto.fillText=function(t,x,y,w){if(active(this)){const p=xy(this,x,y),m=this.getTransform(),k=360/this.canvas.width,mt=this.measureText(String(t)),scale=Math.min(1,w===undefined?1:w/(mt.width||1));depthSample.labels.push({text:String(t),x:(p[0]-mt.actualBoundingBoxLeft*Math.abs(m.a)*k*scale+p[0]+mt.actualBoundingBoxRight*Math.abs(m.a)*k*scale)/2,y:(p[1]-mt.actualBoundingBoxAscent*Math.abs(m.d)*k+p[1]+mt.actualBoundingBoxDescent*Math.abs(m.d)*k)/2,afterPaint:depthSample.paint.length});}return text.apply(this,arguments)};
 proto.beginPath=function(){ell.delete(this);return begin.call(this)};
 proto.ellipse=function(x,y,...a){if(active(this))ell.set(this,xy(this,x,y));return ellipse.call(this,x,y,...a)};
 proto.stroke=function(...a){if(active(this)&&ell.has(this)){const q=String(this.strokeStyle),kind=/184,\s*232,\s*147/.test(q)?'player':/207,\s*130,\s*79/.test(q)?'scout':null;if(kind)depthSample.rings.push({kind,xy:ell.get(this),afterPaint:depthSample.paint.length})}return stroke.apply(this,a)};
})()"""
listen="""()=>{window.lobbyObservation=null;window.actualAims=[];const step=Rules.trailLobbyStep,aim=Rules.trailLobbyAim;Rules.trailLobbyStep=function(s,dt){const out=step(s,dt);lobbyObservation={id:depthSample.id,status:s.status,foyer:JSON.parse(JSON.stringify(s.foyer||null))};return out};Rules.trailLobbyAim=function(s,node){const ret=aim(s,node);actualAims.push({node,ok:ret,goal:s.foyer?.player?.goal,time:s.foyer?.time});return ret}}"""
def position(r,g):
 a,b=g['nodes'][r['at']],g['nodes'][r['next']];v=r['progress'];return [a['x']+(b['x']-a['x'])*v,a['y']+(b['y']-a['y'])*v]
def nearest_edge(p,g):
 def distance(a,b):
  dx,dy=b['x']-a['x'],b['y']-a['y'];f=max(0,min(1,((p[0]-a['x'])*dx+(p[1]-a['y'])*dy)/(dx*dx+dy*dy or 1)))
  return math.hypot(p[0]-a['x']-dx*f,p[1]-a['y']-dy*f)
 return min(distance(g['nodes'][i],g['nodes'][j]) for i,ns in enumerate(g['links'])for j in ns if i<j)
def solve_projection(paint,g):
 boxes={}
 for s in paint:
  if s['key'] not in ['rooms29','r43Rooms','greenhouse','clocktower'] or s['crop'][2]!=s['sheet'][0]/2:continue
  i=int(s['crop'][0]/(s['sheet'][0]/2))+2*int(s['crop'][1]/(s['sheet'][1]/2));q=[s['left'],s['top'],s['left']+s['w'],s['top']+s['h']]
  if i in boxes:old=boxes[i];q=[min(old[0],q[0]),min(old[1],q[1]),max(old[2],q[2]),max(old[3],q[3])]
  boxes[i]=q
 if not boxes:return None
 i=next(iter(boxes));w=g['rooms'][i];b=boxes[i];z=(b[2]-b[0])/w['w'];zy=(b[3]-b[1])/w['h'];dx=b[0]-w['x']*z;dy=b[1]-w['y']*zy
 err=max(abs(v-u) for i,b in boxes.items() for v,u in zip(b,[dx+g['rooms'][i]['x']*z,dy+g['rooms'][i]['y']*zy,dx+(g['rooms'][i]['x']+g['rooms'][i]['w'])*z,dy+(g['rooms'][i]['y']+g['rooms'][i]['h'])*zy]))
 return {'z':z,'zy':zy,'dx':dx,'dy':dy,'nRooms':len(boxes),'error':err}
class PageAudit:
 def __init__(self,b,mapid,W,H):
  self.p=b.new_page(viewport={'width':W,'height':H},device_scale_factor=2,has_touch=True);self.fixture=fixtures[mapid];self.g=self.fixture['geometry'];self.samples=[];self.errors=[];self.touches=[];self.phase='open';self.p.on('pageerror',lambda e:self.errors.append(str(e)))
  self.p.route('**/*',lambda r:r.fulfill(status=200,content_type='text/html;charset=utf-8',body=entry)if r.request.url=='http://kitchen.invalid/play.html' else r.abort())
  self.p.add_init_script(observe)
  self.p.add_init_script("localStorage.setItem('kitchen-room-v1',"+json.dumps(json.dumps(self.fixture['s'],ensure_ascii=False))+")")
  self.p.goto('http://kitchen.invalid/play.html',wait_until='load');self.p.wait_for_function("Object.values(assets).every(a=>a.naturalWidth)")
  self.p.clock.install();self.p.clock.pause_at(self.p.evaluate('Date.now()/1000')+.25);self.p.evaluate(listen)
  self.canvas=self.p.locator('canvas').bounding_box();self.k=self.canvas['width']/360;self.stage=self.canvas['height']/self.k-28;self.tick(65)
 def tick(self,ms=50):
  self.p.clock.fast_forward(ms);v=self.p.evaluate('()=>({frame:depthSample,obs:lobbyObservation,aim:actualAims})');self.frame=v['frame'];self.obs=v['obs'];self.aim=v['aim'];self.pro=solve_projection(self.frame['paint'],self.g)
  if self.obs and self.obs['status']=='seat' and self.obs['id']==self.frame['id'] and self.pro:self.harvest(self.obs['foyer'])
 def projected(self,p):
  return [p[0]*self.pro['z']+self.pro['dx'],p[1]*self.pro['zy']+self.pro['dy']]
 def harvest(self,f):
  paint=self.frame['paint'];t=f['time'];items=[]
  for i,r in enumerate(f['mates']):
   if t>=.8+.8*i:
    art=next((a for a in paint if a['key']=='garments' and a['crop'][:2]==[192,192*i]),None)
    assert art,('expected helper',t,i,paint)
    items.append((f'mate{i}',r,art))
  player=next((a for a in paint if a['key']=='chefMotion41'),None);assert player,('missing default player',t,paint);items.append(('player',f['player'],player))
  scout=next((a for a in paint if a['key'] in ('catMotion41','founders')),None)
  if scout:assert f['chaser']['active'];items.append(('scout',f['chaser'],scout))
  records=[]
  for who,r,art in items:
   world=position(r,self.g);foot=self.projected(world);a,b=self.g['nodes'][r['at']],self.g['nodes'][r['next']];dx=b['x']-a['x'];bb=silhouette(art)
   records.append({'actor':who,'route':[r['at'],r['next'],r['goal'],r['progress']],'world':world,'foot':foot,'sprite':art,'alphaBBox':bb,'bottomDelta':bb[3]-foot[1],'centerDelta':art['left']+art['w']/2-foot[0],'routeResidual':nearest_edge(world,self.g),'directionX':dx,'face':-1 if art['mirror'] else 1})
  inversions=[];allOverlap=[]
  for i,r in enumerate(records):
   for q in records[i+1:]:
    front,back=(r,q)if r['foot'][1]>q['foot'][1] else (q,r)
    gap=front['foot'][1]-back['foot'][1]
    if gap<=1:continue
    n=shared_centers(front['sprite'],back['sprite'],self.stage)
    if not n:continue
    p={'front':front['actor'],'back':back['actor'],'frontFoot':front['foot'],'backFoot':back['foot'],'frontWorld':front['world'],'backWorld':back['world'],'frontSequence':front['sprite']['sequence'],'backSequence':back['sprite']['sequence'],'sharedAlphaCenters':n}
    allOverlap.append(p)
    if p['frontSequence']<p['backSequence']:inversions.append(p)
  labels={key:sum(v['text']==s for v in self.frame['labels']) for key,s in [('player','我'),('scout','闻香猫')]}
  rings={key:sum(v['kind']==key for v in self.frame['rings']) for key in ('player','scout')}
  assert max(*labels.values(),*rings.values())<=1,('duplicated marker',labels,rings)
  p=next(q for q in records if q['actor']=='player');foot=p['foot']
  assert labels['player']==int(0<=foot[0]<=360 and 54<=foot[1]<=self.stage) and rings['player']==1
  cull=None
  if f['chaser']['active']:
   foot=self.projected(position(f['chaser'],self.g));size=min(62,36*self.pro['z']);within=0<=foot[0]<=360 and 54<=foot[1]<=self.stage;draw=(-size<=foot[0]<=360+size and 54-size<=foot[1]<=self.stage+size)
   cull={'foot':foot,'size':size,'badge':labels['scout'],'ring':rings['scout'],'body':bool(scout),'footInside':within,'bodyInsideMargin':draw}
   assert labels['scout']==int(within) and bool(scout)==draw and rings['scout']==int(draw),('cull discrepancy',cull,t)
  self.samples.append({'phase':self.phase,'time':t,'frame':self.frame['id'],'camera':self.pro,'actorData':records,'overlaps':allOverlap,'inversions':inversions,'labels':labels,'rings':rings,'scoutCull':cull,'owners':f['owners']})
 def press(self,label):
  a=next((v for v in reversed(self.frame['labels']) if v['text']==label),None);assert a,(label,[v['text']for v in self.frame['labels']][-60:]);self.tap(a['x'],a['y'],label)
 def tap(self,x,y,why):
  self.touches.append({'why':why,'logical':[x,y]});self.p.touchscreen.tap(self.canvas['x']+x*self.k,self.canvas['y']+y*self.k);self.tick(40)
 def has(self,s):return any(v['text']==s for v in self.frame['labels'])
 def wait(self,pred,step=65,n=90):
  for i in range(n):
   if pred():return
   self.tick(step)
  raise AssertionError(('wait failed',self.phase,self.obs))
 def foyer(self):return self.obs['foyer']
 def state(self):return self.p.evaluate("JSON.parse(localStorage.getItem('kitchen-room-v1'))")
 def aimNode(self,node):
  p=self.g['nodes'][node];n=len(self.aim);self.tap(*self.projected([p['x'],p['y']]),'public node '+str(node))
  assert len(self.aim)==n+1 and self.aim[-1]['node']==node and self.aim[-1]['ok']
 def drag(self,delta):
  d=self.p.context.new_cdp_session(self.p);x,y=180,(54+self.stage)/2;n=len(self.aim);prev=self.pro.copy()
  def pt(x):return {'x':self.canvas['x']+x*self.k,'y':self.canvas['y']+y*self.k,'id':1}
  d.send('Input.dispatchTouchEvent',{'type':'touchStart','touchPoints':[pt(x)]});self.tick(30)
  for i in range(1,5):d.send('Input.dispatchTouchEvent',{'type':'touchMove','touchPoints':[pt(x+delta*i/4)]});self.tick(30)
  d.send('Input.dispatchTouchEvent',{'type':'touchEnd','touchPoints':[]});self.tick(40)
  assert len(self.aim)==n,('drag changed route',self.aim)
  self.touches.append({'why':'native pan','delta':delta,'cameraDelta':[self.pro['dx']-prev['dx'],self.pro['dy']-prev['dy']]})
 def result(self,mapid,W,H):
  actors=[q for f in self.samples for q in f['actorData']];scout=[q for q in actors if q['actor']=='scout'];mates=[q for q in actors if q['actor'].startswith('mate')];wrong=[q for q in actors if abs(q['directionX'])>.01 and q['face']!=(1 if q['directionX']>0 else -1)]
  inv=[{**q,'time':f['time'],'phase':f['phase']}for f in self.samples for q in f['inversions']];ov=[q for f in self.samples for q in f['overlaps']]
  culls=[f['scoutCull'] for f in self.samples if f['scoutCull']]
  return {'map':mapid,'viewport':[W,H],'after':opt.after,'manifest':manifest,'touches':self.touches,'rulesAims':self.aim,'finalStateSHA':finger(self.state()),'finalPlayer':self.state()['player'],'finalOccupancy':self.state()['trail']['occupancy'],'finalEntryFoodLost':self.state()['trail']['entryFoodLost'],'finalEntryHpLost':self.state()['trail']['entryHpLost'],'samplesCount':len(self.samples),'helperDraws':len(mates),'helperBottomOffsetMax':max(abs(q['bottomDelta'])for q in mates),'helperCenterOffsetMax':max(abs(q['centerDelta'])for q in mates),'scoutDraws':len(scout),'scoutHorizontalFaces':sum(abs(q['directionX'])>.01 for q in scout),'wrongHorizontalFaces':wrong,'projectionResidualMax':max(f['camera']['error']for f in self.samples),'routeResidualMax':max(q['routeResidual']for q in actors),'overlapCount':len(ov),'maxSharedAlphaCenters':max((q['sharedAlphaCenters']for q in ov),default=0),'inversions':inv,'maxWrongOrderAlpha':max((q['sharedAlphaCenters']for q in inv),default=0),'scoutCullCount':sum(not q['body']for q in culls),'scoutEdgeCount':sum(q['body'] and not q['footInside'] for q in culls),'pageErrors':self.errors,'samples':self.samples}
def run(b,mapid,W,H):
 a=PageAudit(b,mapid,W,H)
 try:
  a.phase='fit';a.press('继续选房')
  if a.has('全览'):a.press('全览')
  assert a.has('聚焦') and a.pro['nRooms']==4
  a.wait(lambda:a.foyer()['time']>=1.04,80);node=1 if mapid==0 else 13
  a.aimNode(node);a.wait(lambda:a.foyer()['player']['at']==node and a.foyer()['player']['next']==node,32)
  a.wait(lambda:a.foyer()['time']>=2.24,65)
  a.phase='focus';a.press('聚焦');a.press('＋');a.phase='pan';a.drag(48)
  if abs(a.touches[-1]['cameraDelta'][0])<1:a.drag(-56)
  assert abs(a.touches[-1]['cameraDelta'][0])>1
  a.phase='fit2';a.press('全览');assert a.has('聚焦') and a.pro['nRooms']==4
  if mapid==18:
   a.phase='chase';a.wait(lambda:a.foyer()['time']>=4.43 and a.foyer()['chaser']['active'],50)
   # Deliberately move the camera away from the actual pursuer, not its rule position.
   a.phase='chase-pan';a.press('聚焦');a.press('＋')
   for i in range(3):
    a.drag(-145)
    if a.samples[-1]['scoutCull'] and not a.samples[-1]['scoutCull']['body']:break
   assert a.samples[-1]['scoutCull'] and not a.samples[-1]['scoutCull']['body'] and a.samples[-1]['scoutCull']['badge']==0
   a.phase='chase-fit';a.press('全览');assert a.samples[-1]['scoutCull']['body'] and a.samples[-1]['scoutCull']['badge']==1
  f=a.foyer();dest=next(i for i,n in enumerate(f['owners'])if not n);w=a.g['rooms'][dest];n=len(a.aim);a.phase='seat';a.tap(*a.projected([w['x']+w['w']/2,w['y']+w['h']/2]),'empty room '+str(dest))
  assert len(a.aim)==n+1 and a.aim[-1]['node']==3+dest and a.aim[-1]['ok']
  a.wait(lambda:a.state()['status']=='live',80);assert a.state()['player']==dest and a.state()['workshop']
  return a.result(mapid,W,H)
 finally:a.p.close()
if __name__=='__main__':
 assert opt.out and opt.out.resolve().parent==own and opt.out.suffix=='.jsonl'
 with opt.out.open('x',encoding='utf8') as f,sync_playwright() as pw:
  b=pw.chromium.launch(executable_path=str(root/'R49-browser-test/chrome-headless-shell-linux64/chrome-headless-shell'),args=['--no-sandbox','--disable-gpu-shader-disk-cache','--disable-cache','--disk-cache-size=1'])
  try:
   for mapid in ([opt.map]if opt.map is not None else [0,18]):
    for W,H in ([(opt.width,568 if opt.width==320 else 844)]if opt.width else [(320,568),(390,844)]):
     try:
      out=run(b,mapid,W,H);f.write(json.dumps(out,ensure_ascii=False,separators=(',',':'))+'\n');f.flush()
      print(json.dumps({'after':opt.after,'map':mapid,'width':W,'samples':out['samplesCount'],'inversions':len(out['inversions']),'maxWrongOrderAlpha':out['maxWrongOrderAlpha'],'stateSHA':out['finalStateSHA'],'scoutCulled':out['scoutCullCount'],'scoutEdge':out['scoutEdgeCount'],'wrongFacing':len(out['wrongHorizontalFaces']),'pageErrors':out['pageErrors']},ensure_ascii=False),flush=True)
     except Exception as e:f.write(json.dumps({'kind':'technical failure','map':mapid,'width':W,'error':str(e),'traceback':traceback.format_exc()},ensure_ascii=False)+'\n');f.flush();raise
  finally:b.close()
