"""Actual H5 Canvas numeric defense contacts using controlled density fixtures.
All art stays in existing in-memory entry. No screenshots, readback or transfer."""
from pathlib import Path
import argparse,hashlib,json,re,runpy,subprocess,traceback
from playwright.sync_api import sync_playwright
P=argparse.ArgumentParser();P.add_argument('--log',required=True,type=Path);P.add_argument('--candidate-only',action='store_true');P.add_argument('--only',choices=['door6','mixed12','shield12']);A=P.parse_args()
D=Path(__file__).resolve().parent;ROOT=D.parent.parent;R=ROOT/'R50-restored-clean';C=D.parent/'restore-git-4a2830f';Q=ROOT/'kitchen-r50-contact-receipt-new'
sha=lambda x:hashlib.sha256(x.encode() if isinstance(x,str) else x).hexdigest()
html,meta=runpy.run_path(str(C/'tools/assemble-r50.py'))['build'](R,C,True,True)
parts=re.findall(r'<script(?:\s[^>]*)?>(.*?)</script>',html,re.S);screen,rules=parts[2],parts[1]
assert sha(html)=='66382ee3bba48a282bcfbd5510b2786ae509651b95712c01e324e63b1c5690a3'
assert sha(screen)=='7615204232b7c79eeed451e47bed6df0b6851977dfbf7ec45853e200bb57f3c2'
assert sha(rules)=='1df141b57568b8bc01234e3b30d27dcba57f1091c869cf0100bc4cede1d44437'
receipt=subprocess.check_output(['node','-e',"const fs=require('node:fs');process.stdout.write(require(process.argv[1]).applyReceipts(fs.readFileSync(0,'utf8'),fs.readFileSync(process.argv[2],'utf8')))",str(Q/'r50-receipt-adapter.js'),str(Q/'battle-receipt.js')],input=rules.encode()).decode()
assert sha(receipt)=='a93153ecd1dfaeeec048f2a91d7c8b82a37f535b30387216c59dfeacb74f3ff5'
model=json.loads(subprocess.check_output(['node',str(D/'impact-fixtures.js'),str(R/'wechat/rules.js')],input=receipt.encode()))
assert all(len(x['events'])==len(x['initial']['cats']) for x in model)
candidate=runpy.run_path(str(D/'r50-impact-bridge.py'))['adapt_screen'](screen,(D/'impact-lead.js').read_text())
def probe(src):
 def edit(a,b):
  nonlocal src
  assert src.count(a)==1,a[:140]
  src=src.replace(a,b,1)
 mark=' function defenseRank48'
 # Capture actual body input and active draw transform, no render change.
 bodyline=re.search(r"  body\(c.kind,pose,pos.x,pos.y,size,face,moving,\{age:s.t\*1000\+clock[^\n]*\);",src).group()
 edit(bodyline,"  qaImpact.active={actor:s.cats.indexOf(c),room:c.room,kind:c.kind,raw:p,staged:stagedFoot48(c,time),foot:pos,size,face,moving,pose,attack,lead:typeof contactLead==='undefined'?true:contactLead};\n"+bodyline+"\n  qaImpact.active=null;")
 mark="  const cats=s.cats.filter(c=>!c.delay&&c.hp>0).sort((a,b)=>{const p=stagedFoot48(a),q=stagedFoot48(b);return p.y-q.y||Math.abs(p.x-worlds[a.room].gate.x)-Math.abs(q.x-worlds[b.room].gate.x);});"
 edit(mark,mark+"\n  qaImpact.targets=worlds.map(w=>({gate:project(w.gate),chef:project(w.chef)}));qaImpact.contactFeet=s.cats.map(c=>project(stagedFoot48(c,.24)));")
 # Attach a passive true receipt observer to both screen versions.
 mark="genShot.actorMeta=true;genShot.contactMeta=actor=>contactActors48.add(actor);"
 suffix="\n genShot.contactResultMeta=(actor,mark,detail)=>impactLedger.receive(actor,mark,detail);"
 if mark+suffix in src:mark+=suffix
 edit(mark,mark+"\n {const old=genShot.contactResultMeta;genShot.contactResultMeta=(actor,mark,detail)=>{if(window.qaBeat.t!==detail.t)window.qaBeat={t:detail.t,records:[]};qaBeat.records.push({actor:s.cats.indexOf(actor),...detail});old?.(actor,mark,detail);};}")
 mark="const leaf=zoom*(project.portrait49?11:10),doorH=zoom*(project.portrait49?33:28),shake="
 # Observe actual arguments to leaf draw; not an image/pixel read.
 gate=re.search(r"  if\(!gateArt\(closed\?\([^\n]+\)\)\{",src).group()
 edit(gate,"  qaImpact.wallRoom=i;qaImpact.wall.push({room:i,gate:b,closed,door:r.door,paintedDoor:typeof paintedDoor==='undefined'?r.door:paintedDoor,shake,leaf,doorH});\n"+gate)
 edit("const sw=art.width/2,sh=art.height/2;\n  g.drawImage(art,(cell%2)*sw,Math.floor(cell/2)*sh,sw,sh,x,y,w,h);","const sw=art.width/2,sh=art.height/2;\n  qaImpact.leaves.push({room:qaImpact.wallRoom,cell,rect:[x,y,w,h],source:[(cell%2)*sw,Math.floor(cell/2)*sh,sw,sh]});g.drawImage(art,(cell%2)*sw,Math.floor(cell/2)*sh,sw,sh,x,y,w,h);")
 mark="  if(age<0||age>=1)return;\n  if(!images.vfx34?.width)"
 edit(mark,"  if(age<0||age>=1)return;\n  qaImpact.fx.push({cell,x,y,size,age});\n  if(!images.vfx34?.width)")
 mark=" function chefMotion(pose,x,foot,size,preview=s.record.outfit||0,mode='idle',age=0,face=1,moving=false){"
 edit(mark,mark+"\n  if(mode==='stir')qaImpact.chefs.push({pose,x,foot,size});")
 edit("g.restore();env.frame(draw);","qaImpact.ui={page,clock,t:s.t,status:s.status,room,scenePaused,state:s};g.restore();env.frame(draw);")
 return src
HOOK=r"""(()=>{
const p=CanvasRenderingContext2D.prototype,fr=p.fillRect,ft=p.fillText,di=p.drawImage;
window.qaBeat={t:-1,records:[]};window.qaImpact={labels:[],cats:[],fx:[],wall:[],leaves:[],chefs:[]};
const main=g=>g.canvas===document.querySelector('canvas');
const pos=(g,x,y)=>{const m=g.getTransform(),k=360/g.canvas.width;return [(m.a*x+m.c*y+m.e)*k,(m.b*x+m.d*y+m.f)*k]};
p.fillRect=function(x,y,w,h){if(main(this)&&x===0&&y===0&&w===this.canvas.width&&h===this.canvas.height)qaImpact={labels:[],cats:[],fx:[],wall:[],leaves:[],chefs:[]};return fr.call(this,x,y,w,h)};
p.fillText=function(t,x,y,...a){if(main(this)){const q=pos(this,x,y),m=this.getTransform(),w=Math.min(this.measureText(t).width,a[0]??Infinity)*Math.abs(m.a)*360/this.canvas.width;qaImpact.labels.push({t:String(t),x:q[0]+(this.textAlign==='center'?0:['end','right'].includes(this.textAlign)?-w/2:w/2),y:q[1]})}return ft.call(this,t,x,y,...a)};
p.drawImage=function(im,...a){if(main(this)&&qaImpact.active&&a.length===8&&typeof assets!=='undefined'){
const key=Object.keys(assets).find(k=>assets[k]===im)||'?';const d0=pos(this,a[4],a[5]),d1=pos(this,a[4]+a[6],a[5]+a[7]);
qaImpact.cats.push({...qaImpact.active,key,source:a.slice(0,4),d0,d1,centerX:(d0[0]+d1[0])/2});
}return di.call(this,im,...a)};
})();"""
URL='http://impact.invalid/play.html';chrome=ROOT/'R49-browser-test/chrome-headless-shell-linux64/chrome-headless-shell'
def run(b,w,name,source,fixture):
 height=568 if w==320 else 844;page=b.new_page(viewport={'width':w,'height':height},device_scale_factor=2,has_touch=True)
 out={'type':'case','viewport':[w,height],'variant':name,'fixture':fixture['mode'],'samples':[],'touches':[],'errors':[],'pass':False}
 data=html.replace(screen,probe(source),1).replace(rules,receipt,1);assert data!=html
 page.route('**/*',lambda r:r.fulfill(status=200,content_type='text/html;charset=utf-8',body=data) if r.request.url==URL else r.abort())
 page.add_init_script("if(!localStorage.getItem('kitchen-room-v1'))localStorage.setItem('kitchen-room-v1',"+json.dumps(json.dumps(fixture['initial'],ensure_ascii=False,separators=(',',':')))+");"+HOOK)
 page.on('pageerror',lambda e:out['errors'].append(str(e)))
 try:
  page.goto(URL,wait_until='load');page.wait_for_function("Object.values(assets).every(a=>a.naturalWidth)")
  page.clock.install();page.clock.pause_at(page.evaluate('Date.now()/1000')+.25);page.clock.run_for(50)
  box=page.locator('canvas').bounding_box();scale=box['width']/360
  f=lambda:page.evaluate('qaImpact')
  def tap(t):
   q=[a for a in f()['labels'] if a['t']==t];assert q,(t,f()['ui']['page'])
   a=q[-1];page.touchscreen.tap(box['x']+a['x']*scale,box['y']+(a['y']-5)*scale);page.clock.run_for(34);out['touches'].append(t)
  def advance(ms):page.clock.run_for(ms)
  tap('继续守厨房');assert f()['ui']['page']=='workshop'
  for j in range(15):
   if f()['ui']['t']>=31:break
   page.clock.fast_forward(100)
  assert f()['ui']['t']==31 and f()['ui']['status']=='live'
  ev=page.evaluate('qaBeat');assert ev['t']==31 and ev['records']==fixture['events']
  # Verify rule results exactly against the controlled twin model, not
  # merely net door/chef HP. UI-only screen marker already present.
  st=f()['ui']['state'];assert st==fixture['after'],[k for k in st if st[k]!=fixture['after'].get(k)]
  out['events']=ev['records'];out['stateExact']=True
  def observe(tag):
   q=f();ui=q['ui'];assert ui['t']==31
   own=[v for v in q['cats'] if v['room']==0]
   assert len(own)==len(fixture['initial']['cats']),(len(own),len(fixture['initial']['cats']))
   row={'tag':tag,'clock':ui['clock'],'paused':ui['scenePaused'],'room':ui['room'],'targets':q['targets'],'contactFeet':q['contactFeet'],'cats':own,'wall':[v for v in q['wall'] if v['room']==0],'leaf':[v for v in q['leaves'] if v['room']==0 and v['cell']!=3],'chefs':q['chefs'],'fx':[v for v in q['fx'] if v['cell'] in (2,6)]}
   out['samples'].append(row);return row
  observe('commit')
  for target in (80,130,200,245,275,330,430,510,660,810):
   while f()['ui']['clock']<target:advance(17)
   observe('target '+str(target))
   if target==330 and name=='candidate' and fixture['mode']=='door6':
    tap('暂停');a=observe('pause start');advance(580);z=observe('pause held');assert a['clock']==z['clock'] and a['fx']==z['fx'] and a['cats']==z['cats'];out['pauseExact']=True;tap('继续守厨房')
  q=out['samples'];early=[v for v in q if 120<=v['clock']<240];contact=[v for v in q if 240<=v['clock']<280];restore=[v for v in q if 510<=v['clock']<650]
  assert early and contact and restore
  def group_expected(row):
   groups={}
   for e in ev['records']:
    if not e['actualTarget']:continue
    target=e['nominalTarget'];q=row['targets'][e['room']]['chef' if target=='chef' else 'gate']
    p=row['contactFeet'][e['actor']]
    dist=(p['x']-q['x'])**2+(p['y']-q['y'])**2
    groups.setdefault((e['room'],target),[]).append((dist,e['index'],e['actor']))
   return set(min([r for r in v if r[0]<=min(x[0] for x in v)+1e-9],key=lambda r:r[1])[2] for v in groups.values())
  expected=group_expected(contact[0]);out['expectedLeads']=sorted(expected)
  for row in contact:
   for c in row['cats']:
    if c['kind']=='橘猫':assert c['key']=='catMotion41' and c['source'][0]==384 and c['source'][1]==192,(c,row['clock'])
  shifted=[c['actor'] for c in contact[0]['cats'] if abs(c['centerX']-c['foot']['x'])>.01];out['shiftedAtContact']=shifted
  firstFx=next((v['clock'] for v in q if v['fx']),None);out['firstFxClock']=firstFx
  if name=='candidate':
   assert set(shifted)==expected,(shifted,expected)
   assert not any(v['fx'] for v in q if v['clock']<240)
   assert firstFx is not None and firstFx>=240
   for row in contact:
    assert set(c['actor'] for c in row['cats'] if c['lead'])==expected
    actual=set()
    for fx in row['fx']:
     d=[(abs(fx['x']-p['x'])+abs(fx['y']-p['y']),target) for target,p in (('door',row['targets'][0]['gate']),('chef',row['targets'][0]['chef']))]
     delta,target=min(d);assert delta<.001;actual.add((target,fx['cell']))
    wanted=set()
    for e in ev['records']:
     if e['appliedDamage']>0:wanted.add((e['nominalTarget'],6))
     if e['actualTarget']=='shield' or e['barrierAbsorbed']>0 or e['valveReduction']>0 or e['barrierJammedOff']>0:wanted.add((e['nominalTarget'],2))
    assert actual==wanted,(actual,wanted)
   for row in q:
    wall=row['wall'][0]
    if row['clock']<240:assert wall['shake']==0
    if fixture['mode'] in ('door6','mixed12'):
     assert row['leaf'][0]['cell']==(0 if row['clock']<240 else 1),(row['clock'],row['leaf'])
    chef=row['targets'][0]['chef'];own=min(row['chefs'],key=lambda c:abs(c['x']-chef['x'])+abs(c['foot']-chef['y']))
    assert abs(own['x']-chef['x'])+abs(own['foot']-chef['y'])<.001
    assert (own['pose']==2)==(fixture['mode']=='mixed12' and 240<=row['clock']<660),(row['clock'],own)
    if row['clock']>=510:assert all(c['pose']==0 for c in row['cats']),(row['clock'],[(c['kind'],c['pose']) for c in row['cats']])
   assert all(not v['fx'] for v in q if v['clock']>=800)
  else:assert len(shifted)>len(expected),(shifted,expected)
  if name=='candidate' and fixture['mode']=='door6':
   tap('暂停');tap('保存并返回标题');assert f()['ui']['page']=='title';tap('继续守厨房');advance(300)
   r=observe('title return first 300ms');out['returnGhost']=any(c['attack'] or c['pose']==2 for c in r['cats']);assert not out['returnGhost'] and not r['fx']
   page.reload(wait_until='load');page.wait_for_function("Object.values(assets).every(a=>a.naturalWidth)");advance(50);tap('继续守厨房');advance(300)
   r=observe('reload first 300ms');out['reloadGhost']=any(c['attack'] or c['pose']==2 and c['kind']=='橘猫' or c['source'][1]==192 and c['key']=='catMotion41' for c in r['cats']);out['reloadFx']=r['fx'];assert not out['reloadFx'] and not out['reloadGhost']
  out['pass']=not out['errors']
 except Exception as e:out.update(error=str(e)[:1200],traceback=traceback.format_exc()[-2400:])
 finally:page.close()
 return out
assert A.log.resolve().parent==D and A.log.suffix=='.jsonl'
with A.log.open('x',encoding='utf-8') as log:
 def emit(x):print(json.dumps(x,ensure_ascii=False),file=log,flush=True)
 emit({'type':'source','base':meta,'receiptRulesSHA':sha(receipt),'candidateScreen':sha(candidate),'candidateEntry':sha(html.replace(screen,candidate,1).replace(rules,receipt,1)),'probeSHA':sha(probe(candidate)+HOOK),'fixtures':[{k:v for k,v in x.items() if k not in ('initial','after','events')}|{'initialSHA':sha(json.dumps(x['initial'],sort_keys=True)),'expectedSHA':sha(json.dumps(x['after'],sort_keys=True))} for x in model]})
 with sync_playwright() as pw:
  b=pw.chromium.launch(executable_path=str(chrome),args=['--no-sandbox','--disable-dev-shm-usage'])
  try:
   for w in (320,390):
    for fixture in model:
     if A.only and fixture['mode']!=A.only:continue
     for name,source in ([('candidate',candidate)] if A.candidate_only else [('baseline',screen),('candidate',candidate)]):
      r=run(b,w,name,source,fixture);emit(r);print(w,fixture['mode'],name,r['pass'],r.get('expectedLeads'),r.get('shiftedAtContact'),r.get('firstFxClock'),r.get('error',''),flush=True)
  finally:b.close()
