"""Native R50 lobby scout direction geometry, no image output/readback."""
from pathlib import Path
import argparse, hashlib, json, runpy, subprocess, traceback
from playwright.sync_api import sync_playwright
p=argparse.ArgumentParser();p.add_argument('--log',required=True,type=Path);p.add_argument('--combined',action='store_true');args=p.parse_args()
D=Path(__file__).resolve().parent;ROOT=D.parent.parent;R=ROOT/'R50-restored-clean'
sha=lambda x:hashlib.sha256(x.encode() if isinstance(x,str) else x).hexdigest()
raw=(R/'wechat/screen.js').read_bytes().decode();html=(R/'play.html').read_bytes().decode()
rules=R/'wechat/rules.js'
assert sha(raw)=='e3c99183b6fd6ec7b10d72ccedab94d2af8b753f13d1fce7d60c4912355dd7f7'
assert sha(html)=='0d5f92738c093e71f282369e6325266796ea01b5f1d0e175ae1df840ab51d722'
assert sha(rules.read_bytes())=='6d8fdd2cbc9d9b25bb2496e10ae575e3ed9600f7a313de6b975abe6cf8b0926b'
scout=(D/'scout-trace.js').read_text()
candidate=runpy.run_path(str(D/'r50-scout-bridge.py'))['compose_screen'](raw,scout)
fixture=subprocess.check_output(['node','-e',"const R=require(process.argv[1]);const s=R.create(18,false,{rounds:0,wins:0});if(!R.trailCalibrate(s,'novice',1234))throw Error('calibrate');console.log(JSON.stringify(s))",str(rules)]).decode().strip()
def probe(source):
 def edit(a,b):
  nonlocal source
  assert source.count(a)==1,a
  source=source.replace(a,b,1)
 edit('const project=overviewCamera(),z=project.z;\n  stageClip(()=>{\n   projectedCorridor(project);',
      'const project=overviewCamera(),z=project.z;qaScout.map={z,nodes:activeLayout.nodes.map(project),worldNodes:activeLayout.nodes,time:f.time,goal:f.player.goal,player:f.player,chaser:f.chaser};\n  stageClip(()=>{\n   projectedCorridor(project);')
 for face in ('facing','1'):
  mark="body('橘猫',moving?1:0,p.x,p.y,size,"+face+",moving,{age});"
  if mark in source:
   edit(mark,"qaScout.active={point:{...point},foot:p,size,moving,face:"+face+",actor:{...s.foyer?.chaser}};"+mark+"qaScout.active=null;")
   break
 else: raise AssertionError('missing body anchor')
 edit('g.restore();env.frame(draw);',"qaScout.ui={page,status:s.status,map:s.map,viewH,foyer:s.foyer?{time:s.foyer.time,player:s.foyer.player,chaser:s.foyer.chaser,owners:s.foyer.owners,penaltyFood:s.foyer.penaltyFood,penaltyHp:s.foyer.penaltyHp}:null};g.restore();env.frame(draw);")
 return source
HOOK=r"""(()=>{
const p=CanvasRenderingContext2D.prototype,fr=p.fillRect,ft=p.fillText,di=p.drawImage;
window.qaScout={id:0,labels:[],arts:[]};
const main=g=>g.canvas===document.querySelector('canvas');
const pos=(g,x,y)=>{const m=g.getTransform(),k=360/g.canvas.width;return [(m.a*x+m.c*y+m.e)*k,(m.b*x+m.d*y+m.f)*k]};
p.fillRect=function(x,y,w,h){if(main(this)&&x===0&&y===0&&w===this.canvas.width&&h===this.canvas.height)qaScout={id:qaScout.id+1,labels:[],arts:[]};return fr.call(this,x,y,w,h)};
p.fillText=function(t,x,y,...a){if(main(this)){const q=pos(this,x,y),m=this.getTransform(),w=Math.min(this.measureText(t).width,a[0]??Infinity)*Math.abs(m.a)*360/this.canvas.width;qaScout.labels.push({t:String(t),x:q[0]+(this.textAlign==='center'?0:['end','right'].includes(this.textAlign)?-w/2:w/2),y:q[1]})}return ft.call(this,t,x,y,...a)};
p.drawImage=function(im,...a){if(main(this)&&qaScout.active&&a.length===8&&typeof assets!=='undefined'){
const key=Object.keys(assets).find(k=>assets[k]===im)||'?';
const d0=pos(this,a[4],a[5]),d1=pos(this,a[4]+a[6],a[5]+a[7]);
qaScout.arts.push({...qaScout.active,key,src:a.slice(0,4),d0,d1,mirror:d1[0]<d0[0]});
}return di.call(this,im,...a)};
})();"""
URL='http://scout.invalid/play.html';chrome=ROOT/'R49-browser-test/chrome-headless-shell-linux64/chrome-headless-shell'
def run(browser,width,source,name):
 h=568 if width==320 else 844;page=browser.new_page(viewport={'width':width,'height':h},device_scale_factor=2,has_touch=True)
 result={'type':'case','width':width,'height':h,'variant':name,'samples':[],'actions':[],'errors':[],'pass':False}
 inst=probe(source);data=inst if name=='combined' else html.replace(raw,inst,1)
 page.route('**/*',lambda r:r.fulfill(status=200,content_type='text/html;charset=utf-8',body=data) if r.request.url==URL else r.abort())
 page.add_init_script(f"localStorage.setItem('kitchen-room-v1',{json.dumps(fixture)});"+HOOK)
 page.on('pageerror',lambda e:result['errors'].append(str(e)))
 try:
  page.goto(URL,wait_until='load');page.wait_for_function("Object.values(assets).every(a=>a.naturalWidth)")
  page.clock.install();page.clock.pause_at(page.evaluate('Date.now()/1000')+.25);page.clock.run_for(100)
  box=page.locator('canvas').bounding_box();scale=box['width']/360
  f=lambda:page.evaluate('qaScout')
  def tick(ms=50):page.clock.run_for(ms)
  def tap(x,y,label):
   page.touchscreen.tap(box['x']+x*scale,box['y']+y*scale);tick(34)
   result['actions'].append({'label':label,'logical':[x,y],'ui':f()['ui']})
  def label(txt):
   lab=[v for v in f()['labels'] if v['t']==txt];assert lab,(txt,f()['ui'],[v['t'] for v in f()['labels']])
   a=lab[-1];tap(a['x'],a['y']-5,txt)
  assert f()['ui']['page']=='title'
  if '继续选房' in [v['t'] for v in f()['labels']]:label('继续选房')
  else:
   label('开始守灶');assert f()['ui']['page']=='prepare'
   label('追香巡灶');label('选房入座')
  assert f()['ui']['page']=='mapSelect' and f()['ui']['map']==18
  if '全览' in [v['t'] for v in f()['labels']]:label('全览')
  def observe(tag):
   v=f();m=v['map'];a=m['chaser'];arts=v['arts']
   if not a.get('active') or not arts:return
   assert len(arts)==1,(tag,arts)
   art=arts[0];at=m['worldNodes'][a['at']];nxt=m['worldNodes'][a['next']]
   ex=at['x']+(nxt['x']-at['x'])*a['progress'];ey=at['y']+(nxt['y']-at['y'])*a['progress']
   assert abs(art['point']['x']-ex)<1e-7 and abs(art['point']['y']-ey)<1e-7
   expected=-1 if nxt['x']<at['x'] else 1 if nxt['x']>at['x'] else 0
   assert abs((art['d0'][0]+art['d1'][0])/2-art['foot']['x'])<.001
   assert art['mirror']==(art['face']==-1)
   if a['at']!=a['next']:assert art['key']=='catMotion41' and art['src'][1]==0 and art['moving']
   result['samples'].append({'tag':tag,'time':m['time'],'goal':m['goal'],'at':a['at'],'next':a['next'],'progress':a['progress'],'expected':expected,'art':art})
  while f()['map']['time']<4.08:
   page.clock.fast_forward(100)
   assert f()['ui']['page']=='mapSelect'
  observe('active')
  for node in [13,14,11,13,14]:
   m=f()['map'];pos=m['nodes'][node];tap(pos['x'],pos['y'],'public node '+str(node))
   assert f()['map']['goal']==node,(node,f()['map']['goal'])
   for j in range(16):
    observe('goal%d frame%d'%(node,j));tick(40)
  signs={s['expected'] for s in result['samples']};assert {-1,1}.issubset(signs),signs
  result['left']=sum(s['expected']==-1 for s in result['samples']);result['right']=sum(s['expected']==1 for s in result['samples'])
  result['mismatches']=sum(s['expected']!=0 and s['art']['face']!=s['expected'] for s in result['samples'])
  previous=None;result['retainedHeld']=result['retainedVertical']=result['retainedMismatch']=0
  for row in result['samples']:
   if row['expected']:previous=row['expected']
   elif previous:
    result['retainedHeld' if row['at']==row['next'] else 'retainedVertical']+=1
    result['retainedMismatch']+=row['art']['face']!=previous
  if name!='baseline':assert result['mismatches']==result['retainedMismatch']==0
  else:assert result['mismatches']==result['left']>0
  result['pass']=not result['errors']
 except Exception as e:result['error']=str(e)[:1000];result['traceback']=traceback.format_exc()[-1700:]
 finally:page.close()
 return result
assert args.log.resolve().parent==D and args.log.suffix=='.jsonl'
combined=None
if args.combined:
 checkout=D.parent/'reconstructed'
 combined,meta=runpy.run_path(str(checkout/'tools/assemble-r50-scout-candidate.py'))['build'](R,checkout,True,True)
 assert meta['entrySHA256']=='66382ee3bba48a282bcfbd5510b2786ae509651b95712c01e324e63b1c5690a3'
 assert meta['screenSHA256']=='7615204232b7c79eeed451e47bed6df0b6851977dfbf7ec45853e200bb57f3c2'
with args.log.open('x',encoding='utf-8') as log:
 def emit(o):print(json.dumps(o,ensure_ascii=False),file=log,flush=True)
 emit({'type':'source','rawScreen':sha(raw),'rawEntry':sha(html),'candidateScreen':sha(candidate),'candidateEntry':sha(html.replace(raw,candidate,1)),'ruleSHA':sha(rules.read_bytes()),'fixtureSHA':sha(fixture),'moduleSHA':sha(scout),'bridgeSHA':sha((D/'r50-scout-bridge.py').read_bytes()),'probeSHA':sha(probe(candidate)+HOOK)})
 if combined:emit({'type':'combined-source','meta':meta,'probeSHA':sha(probe(combined)+HOOK)})
 with sync_playwright() as pw:
  b=pw.chromium.launch(executable_path=str(chrome),args=['--no-sandbox','--disable-dev-shm-usage'])
  try:
   tests=[(390,combined,'combined')] if combined else [(w,s,n) for w in (320,390) for s,n in ((raw,'baseline'),(candidate,'candidate'))]
   for width,source,name in tests:
    result=run(b,width,source,name);emit(result);print(width,name,result['pass'],result.get('left'),result.get('right'),result.get('mismatches'),result.get('error',''),flush=True)
  finally:b.close()
