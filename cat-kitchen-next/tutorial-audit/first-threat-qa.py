"""First threat teaching flow, real purchases, constrained time and direct H5 touches; no raster output."""
from pathlib import Path
import argparse,hashlib,json,runpy,subprocess,traceback
from datetime import datetime,timezone,timedelta
from playwright.sync_api import sync_playwright
P=argparse.ArgumentParser();P.add_argument('--log',required=True,type=Path);P.add_argument('--width',type=int,choices=[320,390]);P.add_argument('--candidate',action='store_true');P.add_argument('--route',choices=['normal','shortage']);P.add_argument('--stage-root',type=Path,default=Path('stage-rail-restored-00912cf'));P.add_argument('--base',type=Path,default=Path('R50-restored-clean'));P.add_argument('--browser',type=Path,default=Path('R49-browser-test/chrome-headless-shell-linux64/chrome-headless-shell'));A=P.parse_args()
D=A.stage_root.resolve();BASE=A.base.resolve();ROOT=D.parent
html,meta,src=runpy.run_path(str(D/'tutorial-audit/assemble-wrong-slot-guide.py'))['build_sources'](BASE,D,D/'tutorial-audit')
sha=lambda x:hashlib.sha256(x if isinstance(x,bytes)else (x or '').encode()).hexdigest()
assert meta['screenSHA256']=='509a77994caefbd8dca1b2def8911c66fa1786996666353d40ed87e1b2c2a2df' and meta['entrySHA256']=='710bb58f8b333435eaeec2c15b971fd80c6e9074db1aac08cbe80183d3393c64' and meta['rulesSHA256']=='48c27f661f37c3eb3f772796b6021c55cf27917ca00e0ad2e8265cde96f724ae' and meta['embeddedMediaChecked']==45 and not meta['savedMedia']
screen=src['screen'];source=screen
EDITS=[["function sceneHint(r=null,foe=null,lobby=false){","function sceneHint(r=null,foe=null,lobby=false,firstGuideTargets=[]){"],["function workshop(){","function workshop(){\n  const firstGuideTargets=[];"],["openSceneDrawer(items[j]?'device':'build',j);}});}","openSceneDrawer(items[j]?'device':'build',j);}});if(guide&&x>=0&&x<360&&y>=sceneTop&&y<sceneBottom)firstGuideTargets.push({slot:j,x,y,button:buttons.at(-1)});}"],["  sceneHint(r,foe);","  sceneHint(r,foe,false,firstGuideTargets);"],["  panel(0,top,360,base-top,urgent?'#754a36':'#354c3d',1);","  // Preserve the exact ordinary threat line and leave emergencies/forecast/feedback alone.\n  // Only append an action when it corresponds to a real first-build target or UI path.\n  if(page==='workshop'&&teach&&foe&&!urgent&&!feedback&&!scenePaused&&r?.door&&r.hp>=25&&\n     !(trail&&R.trailTravelling(s))&&hint===foe.kind+' · '+(foe.walk?'沿走廊接近 '+foe.walk+'秒':foe.inside?'进入厨房':'正在攻击')){\n   const opts=firstBuildGuide.recommended(s,room),d=sceneDrawer;\n   const cheapest=qs=>qs.reduce((a,b)=>!a||b.price<a.price?b:a,null);\n   const shortage=q=>'喷'+q.price+'粮 差'+q.shortfall+' · 等产粮';\n   const cell=q=>q.nearDoor?'点金边':'点金格';\n   let next=null;\n   if(!d){\n    const visible=opts.filter(q=>firstGuideTargets.some(t=>t.slot===q.slot&&inputGuardStage3.pick(buttons,t.x,t.y)===t.button));\n    const q=cheapest(visible);\n    if(q)next=q.shortfall?shortage(q):cell(q)+' · 喷'+q.price+'粮'+(visible.some(v=>v.price!==q.price)?'起':'');\n   }else if(d.kind==='build'&&d.room===room&&r.slots[d.slot]===null&&opts.length){\n    const selected=opts.find(q=>q.slot===d.slot&&guide==='build'),q=selected||cheapest(opts);\n    if(!selected)next=d.quoteType?'返回列表→关闭':'关闭→'+cell(q);\n    else if(d.quoteType==='spray'){\n     const quote=commerceHud.quote(s,room,d.slot,'spray');\n     if(quote)next=q.shortfall?shortage(q):quote.allowed?'建造'+q.price+'粮':null;\n    }else if(d.quoteType)next='返回列表';\n    else if(!showGroups&&Object.keys(R.devices).filter(k=>R.categories[groupName]?.includes(k)).slice(shelf*3,shelf*3+3).includes('spray'))\n     next=q.shortfall?shortage(q):'点喷水器 · '+q.price+'粮';\n    else next='关闭→'+cell(q);\n   }\n   if(next){\n    const line=hint+' · '+next;\n    g.save();g.font='650 13px sans-serif';const fits=g.measureText(line).width<=315;g.restore();\n    if(fits)hint=line;\n   }\n  }\n  panel(0,top,360,base-top,urgent?'#754a36':'#354c3d',1);"]]
if A.candidate:
 for anchor,replacement in EDITS:
  assert source.count(anchor)==1,(anchor[:80],source.count(anchor))
  source=source.replace(anchor,replacement,1)
def probe(s):
 def edit(a,b):
  nonlocal s
  assert s.count(a)==1,(a[:100],s.count(a));s=s.replace(a,b,1)
 mark='function draw(now){';edit(mark,mark+"qaR={texts:[],paints:[],roles:[],rooms:[],cells:[],hint:null,scope:null};")
 for fn,scope in [('menu','title'),('prepareOverlay46','prepare'),('mapSelect','lobby'),('lobbyOverlay','lobbyMenu'),('sceneHint','hint'),('drawSceneDrawer','drawer')]:
  import re
  z=re.search(r'function '+fn+r'\([^)]*\)\{',s)
  mark=z.group(0); edit(mark,mark+"qaR.scope='"+scope+"';")
 mark='const {x,y,w,h}=roomOnCamera(i,project);wall(i,project,z,true);'
 edit(mark,"const {x,y,w,h}=roomOnCamera(i,project);qaR.rooms.push({i,x,y,w,h,owner:f.owners[i]});wall(i,project,z,true);")
 mark='floorMount48(x,y,cellW,cellH,selected,guide,true,!!item);'
 edit(mark,mark+"qaR.cells.push({j,x,y,selected,guide,item:item?.type??null,near:R.nearDoor(r,j)});")
 mark="fitText(35,top+19,hint,showSkip?251:315,13,'#fff2d4',650);"
 edit(mark,mark+"qaR.hint={text:hint,urgent,showSkip,teaching,top};qaR.scope=null;")
 mark='g.restore();env.frame(draw);';edit(mark,"qaR.ui={page,viewH,status:s.status,room,player:s.player,t:s.t,map:s.map,guide:s.record.firstGuide,available:page==='workshop'?firstBuildGuide.recommended(s,room):[],door:s.rooms[s.player]?.door??null,food:s.rooms[s.player]?.food??null,foes:s.cats.filter(c=>c.room===s.player&&c.hp>0).map(c=>({kind:c.kind,walk:c.walk,delay:c.delay,inside:c.inside})),drawer:sceneDrawer?{...sceneDrawer}:null,groups:showGroups,groupName,feedback,foyer:s.foyer?{time:s.foyer.time,owners:s.foyer.owners,goal:s.foyer.player.goal}:null,lobbyMenu,paused:scenePaused,state:JSON.stringify(s),buttons:buttons.map(b=>({x:b.x,y:b.y,w:b.w,h:b.h}))};"+mark)
 mark='const b=inputGuardStage3.pick(buttons,x,y,!!panInfo44(x,y));if(b){';edit(mark,mark+"qaRtap={x,y,rect:[b.x,b.y,b.w,b.h]};")
 return s
HOOK=r"""(()=>{
const p=CanvasRenderingContext2D.prototype,ft=p.fillText,di=p.drawImage;
window.qaR={texts:[],roles:[],mapArgs:[],paints:[],mapPlates:[],combatPlates:[],obstacles:[],protect:[]};window.qaRtap=null;
let main=g=>g.canvas===document.querySelector('canvas');
const rect=(m,k,x,y,w,h)=>[(m.a*x+m.c*y+m.e)*k,(m.b*x+m.d*y+m.f)*k,w*Math.abs(m.a)*k,h*Math.abs(m.d)*k];
p.fillText=function(t,x,y,...a){
 if(main(this)){const m=this.getTransform(),k=360/this.canvas.width,mm=this.measureText(String(t)),q=Math.min(1,(a[0]??Infinity)/(mm.width||1)),sz=+(this.font.match(/([\d.]+)px/)||[])[1],v=rect(m,k,x-mm.actualBoundingBoxLeft*q,y-mm.actualBoundingBoxAscent,(mm.actualBoundingBoxLeft+mm.actualBoundingBoxRight)*q,mm.actualBoundingBoxAscent+mm.actualBoundingBoxDescent),w=mm.width*q* Math.abs(m.a)*k,pt=rect(m,k,x,y,0,0);
 qaR.texts.push({text:String(t),font:sz*Math.abs(m.d)*k,fontSource:sz,ink:v,baseline:pt[1],x:pt[0]+(this.textAlign==='center'?0:['end','right'].includes(this.textAlign)?-w/2:w/2),width:w,cap:a[0]??null,compression:q,fill:this.fillStyle,scope:qaR.scope||null});}
 return ft.call(this,t,x,y,...a);
};
p.drawImage=function(im,...a){if(main(this)&&a.length===8){const [sx,sy,sw,sh,x,y,w,h]=a;if(sw>0&&sh>0)qaR.paints.push({source:[im.naturalWidth||im.width,im.naturalHeight||im.height,sx,sy,sw,sh],dest:rect(this.getTransform(),360/this.canvas.width,x,y,w,h)});}return di.call(this,im,...a)};
window.addEventListener('pointerup',e=>window.qaRpointer={trusted:e.isTrusted,kind:e.pointerType,x:e.clientX,y:e.clientY},true);
})();"""
inst=probe(source);subprocess.run(['node','--check'],input=inst,text=True,capture_output=True,check=True);entry=html.replace(screen,inst,1)
URL='http://teaching-audit.invalid/play.html'
def run(br,w,route):
 h=568 if w==320 else 844;r={'width':w,'height':h,'route':route,'samples':[],'touches':[],'errors':[]}
 p=br.new_page(viewport={'width':w,'height':h},device_scale_factor=2,has_touch=True,is_mobile=True)
 p.route('**/*',lambda a:a.fulfill(status=200,content_type='text/html;charset=utf-8',body=entry) if a.request.url==URL else a.abort())
 p.add_init_script("(()=>{let k=654321;Math.random=()=>((k=(Math.imul(1664525,k)+1013904223)>>>0)/4294967296)})();"+HOOK)
 p.on('pageerror',lambda e:r['errors'].append(str(e)))
 try:
  p.goto(URL,wait_until='load');p.wait_for_function("Object.keys(assets).length===36&&Object.values(assets).every(a=>a.naturalWidth)&&qaR.texts.some(a=>a.text==='开始守灶')",timeout=20000)
  origin=datetime(2026,1,1,tzinfo=timezone.utc);p.clock.install(time=origin);p.clock.pause_at(origin+timedelta(seconds=1));p.clock.run_for(100)
  can=p.locator('canvas').bounding_box();sc=can['width']/360;r['canvas']=can;r['scale']=sc
  def q():return p.evaluate('qaR')
  def tap(x,y,name):
   p.evaluate('qaRtap=null');p.touchscreen.tap(can['x']+x*sc,can['y']+y*sc);p.clock.run_for(40);u=q()['ui'];r['touches'].append({'name':name,'pointer':p.evaluate('qaRpointer'),'picked':p.evaluate('qaRtap'),'page':u['page'],'guide':u['guide'],'drawer':u['drawer']})
  def label(t,scope=None):
   vals=[v for v in q()['texts']if v['text']==t and (scope is None or v['scope']==scope)];assert vals,(t,[v['text']for v in q()['texts']])
   a=vals[-1];tap(a['x'],a['baseline']-5,t)
  def sample(tag):
   z=q();u=z['ui'];u['ruleSHA']=sha(u.pop('state'));u['saveSHA']=sha(p.evaluate("localStorage.getItem('kitchen-room-v1')"));z['paintsSHA']=sha(json.dumps(z.pop('paints'),separators=(',',':'),ensure_ascii=False))
   for t in z['texts']:t['cssFont']=t['font']*sc;t['cssInk']=[v*sc for v in t['ink']]
   r['samples'].append(dict(tag=tag,**z));return z
  sample('fresh title');label('开始守灶');sample('prepare');label('选房入座','prepare');a=sample('lobby')
  rr=next(rr for rr in a['rooms'] if not rr['owner'])
  x=(max(0,rr['x'])+min(360,rr['x']+rr['w']))/2;y=(max(54,rr['y'])+min(a['ui']['viewH']-28,rr['y']+rr['h']))/2
  tap(x,y,'actual room center')
  for i in range(20):
   if q()['ui']['page']=='workshop':break
   p.clock.run_for(250)
  a=sample('defense entry');assert a['ui']['page']=='workshop' and a['ui']['guide']=='edge' and any(c['guide']for c in a['cells'])
  def tick_until(predicate,limit=270):
   for _ in range(limit):
    z=p.evaluate('({t:qaR.ui.t,foes:qaR.ui.foes,door:qaR.ui.door,status:qaR.ui.status,hint:qaR.hint,food:qaR.ui.food,feedback:qaR.ui.feedback})')
    if predicate(z):return z
    assert z['status']=='live',z
    p.clock.fast_forward(250)
   raise AssertionError('Bounded real-clock sample not reached')
  def slot(c,name):tap(c['x'],c['y'],name)
  if route=='shortage':
   tick_until(lambda z:z['t']>=28)
   a=sample('before legal spending');wrong=next(c for c in a['cells']if not c['near'] and not c['guide'] and c['item'] is None)
   slot(wrong,'wrong slot for alternate facility');a=sample('alternate list')
   label('分类 · 攻击','drawer');a=sample('category list')
   label('维修','drawer');a=sample('repair category')
   label('温汤台','drawer');a=sample('broth quote');before=a['ui']['food']
   label('建造 32','drawer');a=sample('broth build');assert a['ui']['food']==before-32 and a['ui']['guide']=='edge' and a['cells'][wrong['j']]['item']=='broth'
   c=a['cells'][wrong['j']];slot(c,'broth upgrade');a=sample('broth upgrade list')
   print(w,route,'upgrade labels',[t['text']for t in a['texts']if t['scope']=='drawer'],flush=True)
   before=a['ui']['food'];label('升级 64','drawer');a=sample('broth upgrade committed');assert a['ui']['food']==before-64 and a['ui']['guide']=='edge' and a['ui']['food']<27
  tick_until(lambda z:z['foes'] and not z['feedback'])
  a=sample('first available threat');print(w,route,'arrival',a['ui']['t'],a['ui']['food'],a['hint']['text'],flush=True)
  tick_until(lambda z:z['door']<90 and not z['feedback'])
  a=sample('first door harm');assert a['ui']['door']<90 and a['ui']['guide']=='edge' and any(c['guide']for c in a['cells'])
  print(w,route,'harm',a['ui']['t'],a['ui']['food'],a['hint']['text'],flush=True)
  if route=='normal':
   wrong=next(c for c in a['cells']if not c['near'] and not c['guide'] and c['item'] is None)
   slot(wrong,'wrong unmarked slot during threat');a=sample('wrong list');assert a['ui']['drawer']['slot']==wrong['j'] and a['ui']['guide']=='edge'
   label('喷水器','drawer');a=sample('wrong quote');assert a['ui']['drawer']['quoteType']=='spray'
   label('返回列表','drawer');sample('wrong quote back')
   label('关闭','drawer');a=sample('wrong closed');assert a['ui']['drawer'] is None and any(c['guide']for c in a['cells'])
  gold=next(c for c in a['cells']if c['guide']);slot(gold,'correct marked slot');a=sample('correct list');assert a['ui']['guide']=='build'
  label('喷水器','drawer');a=sample('correct spray quote');assert a['ui']['drawer']['quoteType']=='spray'
  print(w,route,'quote labels',[t['text']for t in a['texts']if t['scope']=='drawer'],flush=True)
  if route=='normal':
   before=a['ui']['food'];label('建造 27','drawer');a=sample('actual first purchase');assert a['ui']['food']==before-27 and a['ui']['guide']=='done' and a['ui']['drawer'] is None and any(c['item']=='spray' for c in a['cells'])
   label('暂停');a=sample('pause after purchase');assert a['ui']['paused']
   label('保存并返回标题');a=sample('saved title');assert a['ui']['page']=='title' and a['ui']['guide']=='done'
   p.reload(wait_until='load')
   for _ in range(30):
    p.clock.run_for(100)
    if p.evaluate("Object.keys(assets).length===36&&Object.values(assets).every(a=>a.naturalWidth)&&qaR.texts.some(a=>a.text==='继续守厨房')"):break
   else:raise AssertionError('Reload failed to become ready')
   a=sample('reloaded title');assert a['ui']['guide']=='done' and a['ui']['food']==before-27
   label('继续守厨房');a=sample('resume after reload');assert a['ui']['page']=='workshop' and a['ui']['guide']=='done' and any(c['item']=='spray' for c in a['cells'])
  else:
   assert a['ui']['food']<27 and not any(c['item']=='spray' for c in a['cells'])
   btns=[t for t in a['texts']if t['scope']=='drawer' and ('缺' in t['text'] or '差' in t['text'])]
   print(w,route,'short controls',[v['text'] for v in btns],flush=True)
   # A disabled CTA, if drawn as one row, must not debit or install anything.
   c=next((t for t in btns if ('建造' in t['text'] or '差' in t['text']) and len(t['text'])<18),None)
   if c:
    before=a['ui']['food'];tap(c['x'],c['baseline']-5,'insufficient quote tap');a=sample('short quote tap');assert a['ui']['food']==before and not any(c['item']=='spray' for c in a['cells'])
   if a['ui']['drawer'] and a['ui']['drawer'].get('quoteType'):label('返回列表','drawer');sample('short quote back')
   if q()['ui']['drawer']:label('关闭','drawer');a=sample('short closed')
   tick_until(lambda z:z['hint'] and z['hint']['urgent'],limit=60)
   a=sample('real urgent priority');assert a['hint']['urgent']
   print(w,route,'urgent',a['ui']['t'],a['hint']['text'],flush=True)
  r['pass']=not r['errors'] and all(t['pointer']['trusted'] and t['pointer']['kind']=='touch' for t in r['touches'])
 except Exception as e:r.update(error=str(e)[:1600] or 'Assertion failed',trace=traceback.format_exc()[-1700:]);r['pass']=False
 finally:p.close()
 return r
assert A.log.resolve().parent==D/'map-audit'
with A.log.open('x',encoding='utf-8') as f,sync_playwright() as pw:
 f.write(json.dumps({'screenSHA':sha(source),'entrySHA':sha(html.replace(screen,source,1)),'candidate':A.candidate,'probeSHA':sha(inst+HOOK)},ensure_ascii=False)+'\n');f.flush()
 br=pw.chromium.launch(executable_path=str(A.browser.resolve()),args=['--no-sandbox','--disable-dev-shm-usage','--disable-gpu-shader-disk-cache','--disable-cache','--disk-cache-size=1'])
 try:
  for w in (320,390):
   if A.width not in (None,w):continue
   for route in ('normal','shortage'):
    if A.route not in (None,route):continue
    r=run(br,w,route);f.write(json.dumps(r,ensure_ascii=False,separators=(',',':'))+'\n');f.flush()
    print(w,route,r['pass'],len(r['samples']),r.get('error','')[:1000],flush=True)
 finally:br.close()
