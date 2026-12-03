"""Exact Stage6 native chef hurt direction/paint probe. Text output only."""
from pathlib import Path
import argparse,hashlib,json,re,runpy,subprocess,traceback
from playwright.sync_api import sync_playwright
P=argparse.ArgumentParser();P.add_argument('--log',required=True,type=Path);P.add_argument('--stage',required=True,type=Path)
P.add_argument('--screen-sha',required=True);P.add_argument('--rules-sha',required=True);P.add_argument('--entry-sha',required=True)
A=P.parse_args();A.candidate=True;A.art=True
D=Path(__file__).resolve().parent;ROOT=D.parent.parent.parent;R=ROOT/'R50-restored-clean';C=ROOT/'kitchen-next-20261203/restore-git-ui-8f2ad82';G=ROOT/'kitchen-next-20261203/restore-git-game-22c99c9';U=ROOT/'kitchen-next-20261203/restore-git-release-fbe67f5';stage=A.stage.resolve()
sha=lambda x:hashlib.sha256(x.encode() if isinstance(x,str) else x).hexdigest()
html,meta,blocks=runpy.run_path(str(stage/'assemble-ground-effects.py'))['build_sources'](R,C,stage,game=G,release=U)
assert meta['screenSHA256']==A.screen_sha and meta['rulesSHA256']==A.rules_sha and meta['entrySHA256']==A.entry_sha,meta
screen=blocks['screen'];rules=blocks['rules'];source=screen
assert sha(screen)==A.screen_sha and sha(rules)==A.rules_sha and sha(html)==A.entry_sha
fixtures=json.loads(subprocess.check_output(['node',str(D/'chef-hurt-fixtures.js'),str(R/'wechat/rules.js')],input=rules.encode()))
def probe(src):
 def edit(a,b):
  nonlocal src
  assert src.count(a)==1,a[:100]
  src=src.replace(a,b,1)
 mark=" function chefMotion(pose,x,foot,size,preview=s.record.outfit||0,mode='idle',age=0,face=1,moving=false){"
 # Wrap only using a passive marker; a chef draw's actual drawImage can
 # be recognized inside fallback or atlas, with true rect/mirror.
 edit(mark,mark+"\n  qaHurt.active=mode==='stir'?{pose,x,foot,size,preview,face,age}:null;")
 # The next cat/body drawing may use the same atlas? Clear before every
 # non-chef source, and at end of each actual chef invocation via wrapper.
 # Use exact function wrapper instead of altering drawing logic.
 marker=' function cookingPose('
 edit(marker,""" const chefBeforeQA=chefMotion;chefMotion=function(...args){
  try{return chefBeforeQA(...args);}finally{qaHurt.active=null;}
 };
 """+marker)
 mark="genShot.contactResultMeta=(actor,mark,detail)=>{"
 edit(mark,mark+"if(qaReceipts.t!==detail.t)window.qaReceipts={t:detail.t,records:[]};qaReceipts.records.push({actor:s.cats.indexOf(actor),...detail});")
 # Same projection used by actual workshop and district.
 m="const r=s.rooms[room],world=worlds[room],project=camera(room);"
 edit(m,m+"qaHurt.targets=worlds.map(w=>({world:w.chef,point:project(w.chef)}));")
 m="const trail=R.trailActive(s),travelling=R.trailTravelling(s),project=overviewCamera(),z=project.z;"
 edit(m,m+"qaHurt.targets=worlds.map(w=>({world:w.chef,point:project(w.chef)}));")
 edit("g.restore();env.frame(draw);","qaHurt.ui={page,clock,t:s.t,room,player:s.player,status:s.status,state:s};g.restore();env.frame(draw);")
 return src
HOOK=r"""(()=>{
const p=CanvasRenderingContext2D.prototype,fr=p.fillRect,ft=p.fillText,di=p.drawImage;
window.qaHurt={labels:[],chefs:[]};window.qaReceipts={t:-1,records:[]};window.qaTouch=[];
const main=g=>g.canvas===document.querySelector('canvas');
const pos=(g,x,y)=>{const m=g.getTransform(),k=360/g.canvas.width;return [(m.a*x+m.c*y+m.e)*k,(m.b*x+m.d*y+m.f)*k]};
p.fillRect=function(x,y,w,h){if(main(this)&&x===0&&y===0&&w===this.canvas.width&&h===this.canvas.height)qaHurt={labels:[],chefs:[]};return fr.call(this,x,y,w,h)};
p.fillText=function(t,x,y,...a){if(main(this)){const q=pos(this,x,y),m=this.getTransform(),w=Math.min(this.measureText(t).width,a[0]??Infinity)*Math.abs(m.a)*360/this.canvas.width;qaHurt.labels.push({t:String(t),x:q[0]+(this.textAlign==='center'?0:['end','right'].includes(this.textAlign)?-w/2:w/2),y:q[1]})}return ft.call(this,t,x,y,...a)};
p.drawImage=function(im,...a){if(main(this)&&qaHurt.active&&a.length===8&&typeof assets!=='undefined'){
const key=Object.keys(assets).find(k=>assets[k]===im)||'?',d0=pos(this,a[4],a[5]),d1=pos(this,a[4]+a[6],a[5]+a[7]);qaHurt.chefs.push({...qaHurt.active,key,source:a.slice(0,4),d0,d1,mirror:d1[0]<d0[0]});
}return di.call(this,im,...a)};
document.addEventListener('pointerup',e=>qaTouch.push({trusted:e.isTrusted,kind:e.pointerType}),true);
})();"""
URL='http://chef-hurt.invalid/play.html';chrome=ROOT/'R49-browser-test/chrome-headless-shell-linux64/chrome-headless-shell'
def run(b,w,fixture):
 h=568 if w==320 else 844;p=b.new_page(viewport={'width':w,'height':h},device_scale_factor=2,has_touch=True)
 out={'kind':'case','viewport':[w,h],'candidate':A.candidate,'fixture':fixture['mode'],'room':fixture['room'],'samples':[],'touches':[],'errors':[],'pass':False}
 data=html.replace(screen,probe(source),1)
 p.route('**/*',lambda r:r.fulfill(status=200,content_type='text/html;charset=utf-8',body=data) if r.request.url==URL else r.abort())
 p.add_init_script("if(!localStorage.getItem('kitchen-room-v1'))localStorage.setItem('kitchen-room-v1',"+json.dumps(json.dumps(fixture['initial'],ensure_ascii=False,separators=(',',':')))+");"+HOOK)
 p.on('pageerror',lambda e:out['errors'].append(str(e)))
 try:
  p.goto(URL,wait_until='load');p.wait_for_function("Object.values(assets).every(a=>a.naturalWidth)")
  p.clock.install();p.clock.pause_at(p.evaluate('Date.now()/1000')+.25);p.clock.run_for(50)
  bx=p.locator('canvas').bounding_box();scale=bx['width']/360;f=lambda:p.evaluate('qaHurt')
  def tap(t):
   a=[v for v in f()['labels'] if v['t']==t];assert a,(t,[v['t'] for v in f()['labels']]);v=a[-1];p.touchscreen.tap(bx['x']+v['x']*scale,bx['y']+(v['y']-5)*scale);p.clock.run_for(34);out['touches'].append(t)
  def own(q):
   point=q['targets'][fixture['room']]['point'];v=min(q['chefs'],key=lambda c:abs(c['x']-point['x'])+abs(c['foot']-point['y']));assert abs(v['x']-point['x'])+abs(v['foot']-point['y'])<.001;return v
  def observe(t):
   q=f();u=q['ui'];r={'tag':t,'clock':u['clock'],'t':u['t'],'status':u['status'],'page':u['page'],'chef':own(q),'target':q['targets'][fixture['room']]};out['samples'].append(r);return r
  tap('继续守厨房');assert f()['ui']['page']=='workshop';observe('before commit')
  for j in range(15):
   if f()['ui']['t']>=fixture['after']['t']:break
   p.clock.fast_forward(100)
  u=f()['ui'];assert u['t']==fixture['after']['t'] and u['status']==fixture['after']['status']
  assert u['state']==fixture['after'],[k for k in u['state'] if u['state'][k]!=fixture['after'].get(k)]
  ev=p.evaluate('qaReceipts');assert ev['records']==fixture['receipts'];out['receipts']=ev['records'];out['stateExact']=True
  observe('commit')
  for t in (100,200,248,330,430,550,650,710):
   for _ in range(80):
    if f()['ui']['clock']>=t:break
    p.clock.run_for(17)
   observe('clock '+str(t))
  qualifying=[v for v in out['samples'] if 240<=v['clock']<660 and v['tag']!='before commit' and v['chef']['pose']==2]
  if fixture['mode']=='shield6':assert not qualifying
  else:
   assert qualifying
   expected=fixture['expectedFace'] if A.candidate else 1
   assert all(v['chef']['face']==expected for v in qualifying),qualifying
   if A.art:assert all(v['chef']['mirror']==(expected==-1) for v in qualifying)
   else:assert all(not v['chef']['mirror'] for v in qualifying)
  out['expectedFace']=fixture['expectedFace'];out['actualFaces']=[v['chef']['face'] for v in qualifying];out['actualMirrors']=[v['chef']['mirror'] for v in qualifying]
  if fixture['mode']=='terminal6':
   assert f()['ui']['page']=='ending' and f()['ui']['status']=='lost'
   # Rule terminal and its original result-button age are already guarded.
   out['terminal']=True
  out['trustedTouches']=sum(v['trusted'] and v['kind']=='touch' for v in p.evaluate('qaTouch'));out['pass']=not out['errors']
 except Exception as e:out.update(error=str(e)[:1300],traceback=traceback.format_exc()[-2400:])
 finally:p.close()
 return out
assert A.log.resolve().parent==D and A.log.suffix=='.jsonl'
with A.log.open('x',encoding='utf-8') as log:
 def emit(x):print(json.dumps(x,ensure_ascii=False),file=log,flush=True)
 emit({'kind':'source','base':meta,'candidate':A.candidate,'art':bool(A.art),'screenSHA':sha(source),'entrySHA':sha(html.replace(screen,source,1)),'probeSHA':sha(probe(source)+HOOK)})
 with sync_playwright() as pw:
  b=pw.chromium.launch(executable_path=str(chrome),args=['--no-sandbox','--disable-dev-shm-usage'])
  try:
   q=run(b,390,fixtures[1]);emit(q);print(390,q['fixture'],q['pass'],q.get('expectedFace'),q.get('actualFaces'),q.get('actualMirrors'),q.get('error',''),flush=True)
  finally:b.close()
