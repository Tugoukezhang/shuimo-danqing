"""Exact R50 lobby native-touch before/after numeric proof. No image readback
or image output; source art alpha metadata computed in memory from existing R50.
The only instrumentation observes runner/camera/source rectangles and targets.
"""
from pathlib import Path
import argparse,hashlib,json,re,traceback,runpy
from PIL import Image
import numpy as np
from playwright.sync_api import sync_playwright
P=argparse.ArgumentParser();P.add_argument('--log',required=True,type=Path);A=P.parse_args()
D=Path(__file__).resolve().parent;ROOT=D.parent;R=ROOT/'R50-restored-clean'
sha=lambda s:hashlib.sha256(s if isinstance(s,bytes) else s.encode()).hexdigest()
raw=(R/'wechat/screen.js').read_bytes().decode();html=(R/'play.html').read_bytes().decode()
assert sha(raw)=='e3c99183b6fd6ec7b10d72ccedab94d2af8b753f13d1fce7d60c4912355dd7f7'
assert sha(html)=='0d5f92738c093e71f282369e6325266796ea01b5f1d0e175ae1df840ab51d722'
rulesSHA=sha((R/'wechat/rules.js').read_bytes());assert rulesSHA=='6d8fdd2cbc9d9b25bb2496e10ae575e3ed9600f7a313de6b975abe6cf8b0926b'
assert html.count(raw)==1
G=ROOT/'kitchen-next-20261203'
gsource=(G/'grounded.js').read_bytes().decode();bridge=G/'r50-lobby-bridge.py'
assert sha(gsource)=='5ceaaac2cc6f8851d03294ef4ea6b89247bc5532054e4660b8159c63a812acff'
assert sha(bridge.read_bytes())=='8cabb1ea9669ed41717abdd0c8391ebefba4aa175985dcb406d675ae8f19ad06'
src=runpy.run_path(str(bridge))['compose_screen'](raw,gsource)
assert sha(src)=='12679d51114a716a6ae33f4e434e9af5853701956239a45a03b53a795019249a'
entry=sha(html.replace(raw,src,1));assert entry=='fe2ee52232569ef4a374655e145e09aaec4c23889a3068d546110cc5d97e5b73'
probe=src
# Observe the same runner's public inputs and drawImage result without
# changing the adapter, edge, foot, animation state, or asset selection.
mark=' function combatPose('
assert probe.count(mark)==1
probe=probe.replace(mark,"""
 const runnerBeforeProbe=runnerChef;
 runnerChef=function(p,size,preview,age,project=q=>q){
  const [px,py]=runnerPos(p),{x,y}=project({x:px,y:py}),a=activeLayout.nodes[p.at],b=activeLayout.nodes[p.next];
  const moving=p.at!==p.next,dx=b.x-a.x,face=dx===0?(p.goal>=3&&p.goal<=6?(p.goal%2?-1:1):1):Math.sign(dx);
  rbR50.active={player:p===s.foyer?.player,helper:s.foyer?.mates?.indexOf(p)??-1,preview,size,face,moving,age,at:p.at,next:p.next,progress:p.progress,goal:p.goal,world:[px,py],foot:[x,y],nodes:[a,b],available:{actors:!!images.actors?.width,garments:!!images.garments?.width,finalGarments:!!images.finalGarments?.width,motion:motionSheetReady(images.chefMotion41)}};
  try{return runnerBeforeProbe(p,size,preview,age,project);}finally{rbR50.active=null;}
 };
"""+mark,1)
def sub(a,b):
 global probe
 assert probe.count(a)==1,a
 probe=probe.replace(a,b,1)
mark="const project=overviewCamera(),z=project.z;\n  stageClip(()=>{\n   projectedCorridor(project);"
sub(mark,"const project=overviewCamera(),z=project.z;rbR50.map={z,nodes:activeLayout.nodes.map(project),rooms:worlds.map(w=>project({x:w.x+w.w/2,y:w.y+w.h/2})),fTime:f.time,goal:f.player.goal};\n  stageClip(()=>{\n   projectedCorridor(project);")
mark="g.restore();env.frame(draw);"
sub(mark,"rbR50.ui={page,pageOffset,viewH,map:s.map,version:s.layoutVersion,player:s.player,status:s.status,outfit:s.record.outfit||0,wardrobePage,foyer:s.foyer?{time:s.foyer.time,player:{at:s.foyer.player.at,next:s.foyer.player.next,progress:s.foyer.player.progress,goal:s.foyer.player.goal},owners:[...s.foyer.owners]}:null,targets:buttons.map(b=>({x:b.x,y:b.y,w:b.w,h:b.h,customHit:!!b.hit}))};"+mark)
html=html.replace(raw,probe,1)
HOOK=r"""(()=>{
const p=CanvasRenderingContext2D.prototype,fr=p.fillRect,ft=p.fillText,di=p.drawImage;
window.rbR50={id:0,arts:[],labels:[]};
const main=g=>g.canvas===document.querySelector('canvas');
const pos=(g,x,y)=>{const m=g.getTransform(),k=360/g.canvas.width;return [(m.a*x+m.c*y+m.e)*k,(m.b*x+m.d*y+m.f)*k]};
p.fillRect=function(x,y,w,h){if(main(this)&&x===0&&y===0&&w===this.canvas.width&&h===this.canvas.height)rbR50={id:rbR50.id+1,arts:[],labels:[]};return fr.call(this,x,y,w,h)};
p.fillText=function(t,x,y,...a){if(main(this)){const q=pos(this,x,y),m=this.getTransform(),w=Math.min(this.measureText(t).width,a[0]??Infinity)*Math.abs(m.a)*360/this.canvas.width;rbR50.labels.push({t:String(t),x:q[0]+(this.textAlign==='center'?0:['end','right'].includes(this.textAlign)?-w/2:w/2),y:q[1]})}return ft.call(this,t,x,y,...a)};
p.drawImage=function(im,...a){if(main(this)&&rbR50.active&&a.length===8&&typeof assets!=='undefined'){
 const key=Object.keys(assets).find(k=>assets[k]===im)||'?';
 if(['actors','icons','garments','finalGarments','chefMotion41'].includes(key)){
  const d0=pos(this,a[4],a[5]),d1=pos(this,a[4]+a[6],a[5]+a[7]);
  rbR50.arts.push({...rbR50.active,key,srcRect:a.slice(0,4),actualImageSize:[im.width,im.height],dest0:d0,dest1:d1});
 }}return di.call(this,im,...a)};
})();"""
cells={};assetMeta={}
for key,rel,side,rows in [('garments','wardrobe-art/garments.png',192,8),('finalGarments','wardrobe-art/finalGarments.png',192,4)]:
 path=R/'wechat'/rel
 with Image.open(path) as im:
  alpha=np.array(im.getchannel('A'));assetMeta[key]={'sha':sha(path.read_bytes()),'size':list(im.size)}
  for row in range(rows):
   srcRect=(side,row*side,side,side)
   y,x=np.nonzero(alpha[row*side:(row+1)*side,side:side*2]>=100)
   cells[key,srcRect]={'bbox':[int(x.min()),int(y.min()),int(x.max()+1),int(y.max()+1)],'bottomExclusive':int(y.max()+1)}
URL='http://kitchen.invalid/play.html';chrome=ROOT/'R49-browser-test/chrome-headless-shell-linux64/chrome-headless-shell'
CATS={1:'鼠尾草领巾',12:'星纹护腕'}
def run(b,w,idx):
 ht=568 if w==320 else 844;p=b.new_page(viewport={'width':w,'height':ht},device_scale_factor=2,has_touch=True)
 out={'kind':'case','viewport':[w,ht],'outfit':idx,'name':CATS[idx],'samples':[],'touches':[],'errors':[],'pass':False}
 p.route('**/*',lambda r:r.fulfill(status=200,content_type='text/html;charset=utf-8',body=html) if r.request.url==URL else r.abort())
 p.add_init_script(HOOK);p.on('pageerror',lambda e:out['errors'].append(str(e)))
 try:
  p.goto(URL,wait_until='load');p.wait_for_function("Object.values(assets).every(a=>a.naturalWidth)")
  p.clock.install();p.clock.pause_at(p.evaluate('Date.now()/1000')+.25);p.clock.run_for(100)
  box=p.locator('canvas').bounding_box();sc=box['width']/360;out['canvas']=box
  f=lambda:p.evaluate('rbR50');u=lambda:f()['ui']
  def tap(x,y,label):
   p.touchscreen.tap(box['x']+x*sc,box['y']+y*sc);out['touches'].append({'label':label,'logicalXY':[x,y]});p.clock.run_for(34)
  def label(t):
   q=[v for v in f()['labels'] if v['t']==t];assert q,(t,u()['page'],f()['labels'])
   x=q[-1];tap(x['x'],x['y']-5,t)
  def page(v):assert u()['page']==v,(v,u()['page'],f()['labels'])
  def observe(tag):
   v=f();r={'tag':tag,'ui':v['ui'],'map':v.get('map'),'arts':[]}
   for a in v['arts']:
    cell=cells[(a['key'],tuple(a['srcRect']))];sw,sh=a['srcRect'][2:];x0,y0=a['dest0'];x1,y1=a['dest1']
    anchor=[(x0+x1)/2,y0+(y1-y0)*cell['bottomExclusive']/sh]
    x,y=a['foot'];a.update({'alpha100BBoxExclusive':cell['bbox'],'alpha100BottomExclusive':cell['bottomExclusive'],'centerBottomAnchor':anchor,'deltaLogical':[anchor[0]-x,anchor[1]-y],'deltaCSS':[(anchor[0]-x)*sc,(anchor[1]-y)*sc],'destSize':[abs(x1-x0),abs(y1-y0)],'actualMirror':x1<x0})
    assert abs(a['destSize'][0]-a['size'])<.002 and abs(a['destSize'][1]-a['size'])<.002
    assert max(map(abs,a['deltaLogical']))<.001,(tag,a)
    for j,k in enumerate(('x','y')):
     aa,bb=a['nodes'][0][k],a['nodes'][1][k];assert abs(a['world'][j]-(aa+(bb-aa)*a['progress']))<1e-8
    r['arts'].append(a)
   if r['ui']['page']=='mapSelect':
    a=[x for x in r['arts'] if x['player']];assert len(a)==1,(tag,r)
    a=a[0];assert a['preview']==idx and a['available']['motion']
    assert a['key']==('garments' if idx==1 else 'finalGarments') and a['srcRect']==[192,(idx-1 if idx<=8 else idx-9)*192,192,192]
   out['samples'].append(r);return r
  page('title');label('衣橱');page('wardrobe')
  if idx>=9:label('下一页')
  st=u();cards=[b for b in st['targets'] if b['y']>=237 and b['y']<516+(st['viewH']-640)]
  # The actual card dimensions distinguish from footer actions.
  cards=[b for b in cards if b['w']==(166 if idx>=9 else 110)]
  assert len(cards)==(4 if idx>=9 else 9),cards
  c=cards[idx-9 if idx>=9 else idx];tap(c['x']+c['w']/2,c['y']+c['h']/2+st['pageOffset'],'actual wardrobe card '+CATS[idx]);assert u()['outfit']==idx
  label('返回大厅');page('title');assert u()['outfit']==idx
  label('开始守灶');page('prepare');label('经典守房');label('选房入座');page('mapSelect')
  if '全览' in [q['t'] for q in f()['labels']]:label('全览')
  observe('fit stationary')
  for j in range(4):label('＋');observe('zoom '+str(j+1))
  r=observe('max zoom stationary');a=next(a for a in r['arts'] if a['player']);assert a['size']>=74.999
  pt=r['map']['nodes'][1];tap(pt['x'],pt['y'],'actual node1');s=observe('route after native node tap');assert s['ui']['foyer']['player']['goal']==1
  p.clock.run_for(80);s=observe('actual moving zoom');q=next(a for a in s['arts'] if a['player']);assert q['moving'] and q['goal']==1 and q['progress']>0
  p.clock.run_for(230);s=observe('actual node1 arrival');assert s['ui']['foyer']['player']['at']==1 and s['ui']['foyer']['player']['next']==1
  label('全览');r=observe('fit at node1')
  pt=r['map']['rooms'][0];tap(pt['x'],pt['y'],'actual room0 center');s=observe('actual room0 route');q=next(a for a in s['arts'] if a['player']);assert q['goal']==3 and q['moving'] and q['face']==-1 and q['actualMirror']
  p.clock.run_for(240);page('workshop');s=observe('actual room0 seat')
  assert s['ui']['status']=='live' and s['ui']['player']==0 and s['ui']['outfit']==idx
  out['pass']=not out['errors']
 except Exception as e:out.update(error=str(e)[:1500],traceback=traceback.format_exc()[-1800:])
 finally:p.close()
 return out
assert A.log.resolve().parent==D and A.log.suffix=='.jsonl'
with A.log.open('x',encoding='utf-8') as log:
 def emit(o):print(json.dumps(o,ensure_ascii=False),file=log,flush=True)
 emit({'kind':'source','baseScreen':sha(raw),'screen':sha(src),'entry':entry,'rules':rulesSHA,'probe':sha(probe+HOOK),'assetMeta':assetMeta,'groundedSHA':sha(gsource),'bridgeSHA':sha(bridge.read_bytes()),'scope':'Fixed DPR2 actual R50 UI, no state mutation; numerical drawImage transforms+existing alpha boundary'})
 with sync_playwright() as pw:
  b=pw.chromium.launch(executable_path=str(chrome),args=['--no-sandbox','--disable-dev-shm-usage'])
  try:
   for w,i in ((320,1),(390,12)):
    r=run(b,w,i);emit(r);print(w,i,r['pass'],r.get('error',''),flush=True)
  finally:b.close()
