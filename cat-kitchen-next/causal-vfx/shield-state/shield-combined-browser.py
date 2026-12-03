"""Exact native Canvas protection-state audit. Legal saved states generated
through original rules; actual trusted touches resume, open shield, show map,
pause and persist. No screenshot, pixel read or generated HTML file."""
from pathlib import Path
import argparse,runpy,json,subprocess,re,hashlib,traceback
from playwright.sync_api import sync_playwright
A=argparse.ArgumentParser();A.add_argument('--variant',choices=['baseline','candidate'],required=True);A.add_argument('--width',type=int,choices=[320,390]);A.add_argument('--case');A.add_argument('--log',required=True);A.add_argument('--stage8',required=True,type=Path);A.add_argument('--screen-lock',required=True);A.add_argument('--rules-lock',required=True);A.add_argument('--entry-lock',required=True);args=A.parse_args();assert args.variant=='candidate' and args.width and args.case
D=Path(__file__).resolve().parent;N=D.parents[1];ROOT=N.parent;R=ROOT/'R50-restored-clean';C=N/'restore-git-ui-8f2ad82';T=N/'restore-git-ground-d1f15f9';G=N/'restore-git-game-22c99c9';U=N/'restore-git-release-fbe67f5'
sha=lambda v:hashlib.sha256(v if isinstance(v,bytes) else v.encode()).hexdigest()
html,meta,sources=runpy.run_path(str(T/'assemble-ground-effects.py'))['build_sources'](R,C,T,game=G,release=U)
assert (sha(sources['screen']),sha(sources['rules']),sha(html))==('4c11269643c2c7ba2cf5cefc762f72925160bed9f7f5a9c681f8c265cc5e2173','7537a8f6e987cffa7710d91b419e00c2a67ee67d83ffef019a06b5672eff7de9','167d0184ae4f6a294ee1b3a1ed7c3de0b789c425e65bf2f07766f5006907d519')
fixture_rules=sources['rules']
stage8=args.stage8.resolve()
html,meta,sources=runpy.run_path(str(stage8/'assemble-causal-vfx.py'))['build_sources'](R,C,stage8,game=G,release=U,ground=T)
assert (sha(sources['screen']),sha(sources['rules']),sha(html))==(args.screen_lock,args.rules_lock,args.entry_lock)
old=src=sources['screen']
probe=src
def edit(a,b):
 global probe
 assert probe.count(a)==1,a
 probe=probe.replace(a,b,1)
# Wrap actual renderer functions after declaration, before draw entry.
edit(' function draw(now){',""" const qaWrap=(fn,expr,key='body')=>function(...args){const prev=qaS[key];qaS[key]=expr(args);try{return fn(...args);}finally{qaS[key]=prev;}};
 chefMotion=qaWrap(chefMotion,a=>({role:'chef',root:[a[1],a[2]],size:a[3]}));
 gunArt=qaWrap(gunArt,a=>({role:'device',type:a[0],root:[a[1],a[2]],size:a[3]}));
 fixtureGround50=qaWrap(fixtureGround50,a=>({role:'device',type:a[0],root:[a[1],a[2]],size:a[3]}));
 paintCombatLabel=qaWrap(paintCombatLabel,a=>({role:a[0].role,rect:a[1]}),'labelScope');
 function draw(now){""")
# Real body scope uses actual renderer position, not guessed rule feet.
a='body(c.kind,pose,pos.x,pos.y,size,face,moving,'
i=probe.index(a);j=probe.index(';',i)
probe=probe[:i]+"qaS.body={role:'cat',kind:c.kind,root:[pos.x,pos.y],size};"+probe[i:j+1]+"qaS.body=null;"+probe[j+1:]
edit('genShot.contactResultMeta=(actor,mark,detail)=>{','genShot.contactResultMeta=(actor,mark,detail)=>{if(detail.activeShield||detail.valveReduction||detail.barrierAbsorbed||detail.barrierJammedOff)qaReceipts.push(JSON.parse(JSON.stringify(detail)));')
# Existing actual short absorption pulse cell, target and elapsed time.
a='function spriteFX('
i=probe.index(a);j=probe.index('{',i);sig=probe[i:j];print('pulse signature',sig,flush=True)
probe=probe[:j+1]+"qaS.pulses.push(Array.from(arguments));"+probe[j+1:]
edit('function panel(x,y,w,h,color,r=8){','function panel(x,y,w,h,color,r=8){if(qaS.labelScope)qaS.labelRects.push({role:qaS.labelScope.role,rect:[x,y,w,h]});')
if args.variant=='candidate':
 edit('if(v){KitchenProtectionState.paint(g,v,panel);occupied.push(v.rect);}',"qaS.protection.push({room:i,tokens,placed:v,obstacles:occupied.slice()});if(v){qaS.marker=true;KitchenProtectionState.paint(g,v,panel);qaS.marker=false;occupied.push(v.rect);}")
 edit('if(fallback.length){KitchenProtectionState.paintInline(g,fallback);occupied.push(...fallback.map(v=>v.rect));}',"qaS.inline=fallback;if(fallback.length){qaS.marker=true;KitchenProtectionState.paintInline(g,fallback);qaS.marker=false;occupied.push(...fallback.map(v=>v.rect));}")
else:
 edit('const obstacles=combatLabelObstacles(cats,project,local);','const obstacles=combatLabelObstacles(cats,project,local);qaS.obstacles=obstacles;')
edit('const centers=r.floor.map(c=>project(world.cell(c))),cook=project(world.chef),gate=project(world.gate);','const centers=r.floor.map(c=>project(world.cell(c))),cook=project(world.chef),gate=project(world.gate);qaS.geom={cook,gate,centers};')
edit('g.restore();env.frame(draw);',"""qaS.ui={page,room,t:s.t,status:s.status,clock,paused:scenePaused,drawer:sceneDrawer?.kind||null,clip:[0,sceneTop,360,sceneBottom-sceneTop],raw:JSON.stringify(s),targets:buttons.map(b=>[b.x,b.y,b.w,b.h,!!b.hit]),states:s.rooms.map((r,i)=>({i,active:R.trailRoomActive(s,i),hp:r.hp,door:r.door,food:r.food,shield:r.shield||0,barrier:r.barrier||0,ready:!!r.valveReady,ward:R.levels(r,'aegis'),valve:R.levels(r,'valve'),jam:r.wardJammedUntil||0}))};g.restore();env.frame(draw);""")
HOOK=r"""(()=>{const p=CanvasRenderingContext2D.prototype,fr=p.fillRect,ft=p.fillText,di=p.drawImage;window.qaReceipts=[];const fresh=()=>({texts:[],arts:[],labelRects:[],pulses:[],protection:[]});window.qaS=fresh();const main=g=>g.canvas===document.querySelector('canvas');const pos=(g,x,y)=>{const m=g.getTransform(),k=360/g.canvas.width;return [(m.a*x+m.c*y+m.e)*k,(m.b*x+m.d*y+m.f)*k]};
p.fillRect=function(x,y,w,h){if(main(this)&&x===0&&y===0&&w===this.canvas.width&&h===this.canvas.height)qaS=fresh();return fr.call(this,x,y,w,h)};
p.fillText=function(t,x,y,...a){if(main(this)){const q=pos(this,x,y),m=this.getTransform(),w=Math.min(this.measureText(t).width,a[0]??Infinity)*Math.abs(m.a)*360/this.canvas.width,l=q[0]-(this.textAlign==='center'?w/2:['end','right'].includes(this.textAlign)?w:0);qaS.texts.push({text:String(t),x:l+w/2,y:q[1],w,font:this.font,marker:!!qaS.marker});}return ft.call(this,t,x,y,...a)};
p.drawImage=function(im,...a){if(main(this)&&a.length===8&&typeof assets!=='undefined'&&(qaS.body||im===assets.gateArt)){const points=[pos(this,a[4],a[5]),pos(this,a[4]+a[6],a[5]),pos(this,a[4],a[5]+a[7]),pos(this,a[4]+a[6],a[5]+a[7])],xs=points.map(p=>p[0]),ys=points.map(p=>p[1]),rect=[Math.min(...xs),Math.min(...ys),Math.max(...xs)-Math.min(...xs),Math.max(...ys)-Math.min(...ys)];if(im===assets.gateArt){const cell=Math.round(a[1]/a[3])*2+Math.round(a[0]/a[2]);if(cell!==3)qaS.arts.push({role:'gate',cell,rect,source:a.slice(0,4)});}else qaS.arts.push({...qaS.body,rect,source:a.slice(0,4)});}return di.call(this,im,...a)};
})();"""
# All fixture provenance read locally. Rebuild 12 through exact rules + prior
# legal setup, then legitimate sell/build for the late-snapshot comparison.
fixture_list=[]
for typ in ['current','legacy']:
 js=(R/'wechat/trail.js').read_text()+'\n'+(fixture_rules if typ=='current' else runpy.run_path(str(C/'ui/assemble-ui.py'))['build_sources'](R,C,C/'ui')[2]['rules'])
 six=json.loads((D/f'shield-fixtures-{typ}.json').read_text())['fixtures']
 prev=json.loads(subprocess.run(['node',str(C/'ui/combat-labels/legal-label-fixtures.js')],input=js,text=True,capture_output=True,check=True).stdout)[1]
 twelve=json.loads(subprocess.run(['node',str(D/'shield-twelve.js'),json.dumps(prev,ensure_ascii=False)],input=js,text=True,capture_output=True,check=True).stdout)
 for v in six+[twelve]:v['generation']=typ;fixture_list.append(v)
subprocess.run(['node','--check'],input=probe,text=True,check=True)
entry=sha(html.replace(old,src,1));html=html.replace(old,probe,1)
URL='http://shield-local.invalid/play.html';chrome=ROOT/'R49-browser-test/chrome-headless-shell-linux64/chrome-headless-shell'
def overlap(a,b):
 return max(0,min(a[0]+a[2],b[0]+b[2])-max(a[0],b[0]))*max(0,min(a[1]+a[3],b[1]+b[3])-max(a[1],b[1]))
def run(b,w,fc):
 h=568 if w==320 else 844;p=b.new_page(viewport={'width':w,'height':h},device_scale_factor=2,has_touch=True)
 state=json.dumps(fc['state'],ensure_ascii=False,separators=(',',':'));out={'kind':'case','variant':args.variant,'viewport':[w,h],'spec':fc['spec'],'generation':fc['generation'],'marker':fc['state'].get('freezeRuleVersion'),'fixture':sha(state),'summary':fc['summary'],'samples':[],'actions':[],'errors':[]}
 p.route('**/*',lambda r:r.fulfill(status=200,content_type='text/html;charset=utf-8',body=html) if r.request.url==URL else r.abort())
 p.add_init_script("if(!sessionStorage.qaInit){localStorage.setItem('kitchen-room-v1',"+json.dumps(state)+");sessionStorage.qaInit='yes';}"+HOOK);p.on('pageerror',lambda e:out['errors'].append(str(e)))
 try:
  def boot(reload=False):
   if reload:p.reload(wait_until='load')
   else:p.goto(URL,wait_until='load')
   p.wait_for_function('Object.values(assets).every(a=>a.naturalWidth)')
   p.clock.install();p.clock.pause_at(p.evaluate('Date.now()/1000')+.2);p.clock.run_for(60)
  boot();box=p.locator('canvas').bounding_box();sc=box['width']/360
  f=lambda:p.evaluate('qaS')
  def tap(x,y,t):
   p.touchscreen.tap(box['x']+x*sc,box['y']+y*sc);out['actions'].append({'label':t,'xy':[x,y]});p.clock.run_for(32)
  def label(t):
   q=[x for x in f()['texts'] if x['text']==t and not x['marker']]
   assert q,(t,[x['text'] for x in f()['texts']]);z=q[-1];tap(z['x'],z['y']-4,t)
  def snap(tag):
   v=f();u=v['ui'];r=u['states'][fc['spec']['room']];raw=u.pop('raw');v['ruleSHA']=sha(raw);v['artsSHA']=sha(json.dumps(v['arts'],ensure_ascii=False,separators=(',',':')));v['targetSHA']=sha(json.dumps(u['targets'],separators=(',',':')));v['tag']=tag;v['own']=r
   v['markerOverlap']=[];v['markerCoverage']=[]
   for q in v['protection']:
    if q['placed']:
     rect=q['placed']['rect'];v['markerCoverage'].append({'room':q['room'],'rect':rect,'tokens':q['tokens']})
     for o in v['arts']+v['labelRects']:
      area=overlap(rect,o['rect'])
      if area>1e-4:v['markerOverlap'].append({'role':o['role'],'rect':o['rect'],'area':area,'room':q['room']})
   for it in v.get('inline',[]):
    for o in v['arts']+v['labelRects']:
     area=overlap(it['rect'],o['rect'])
     if area>1e-4:v['markerOverlap'].append({'role':o['role'],'rect':o['rect'],'area':area,'inline':True})
   # Keep compact numeric logs: text, actual source rectangle hashes and
   # overlap evidence, plus exact state digests/targets; no raw asset data.
   v.pop('arts',None);v.pop('obstacles',None);v.pop('labelRects',None)
   for x in v['protection']:x.pop('obstacles',None)
   out['samples'].append(v);return v
  label('继续守厨房');v=snap('initial');assert v['ui']['page']=='workshop'
  if not v['own']['shield']:
   q=v['geom']['gate'];tap(q['x'],q['y'],'actual room gate');v=snap('door drawer')
   q=[x for x in v['texts'] if re.fullmatch(r'护盾 \d+',x['text']) and not x['marker']]
   assert q,[x['text'] for x in v['texts']];label(q[-1]['text']);v=snap('native manual shield');assert v['own']['shield']>0
  if v['ui']['drawer']:
   # Actual pause closes any drawer, preserving current game state.
   label('暂停');v=snap('paused');assert v['ui']['paused']
  else:label('暂停');v=snap('paused')
  p.clock.run_for(1100);q=snap('paused 1100ms');assert q['ruleSHA']==v['ruleSHA'] and q['own']==v['own']
  label('保存并返回标题');saved=p.evaluate("localStorage.getItem('kitchen-room-v1')");out['saveSHA']=sha(saved)
  boot(True);assert p.evaluate("localStorage.getItem('kitchen-room-v1')")==saved
  label('继续守厨房');v=snap('actual reload');assert v['own']['shield']==q['own']['shield']
  # Actual fit/zoom return. No state injections.
  label('总图');v=snap('district');assert v['ui']['page']=='district'
  if any(t['text']=='全览' for t in v['texts']):label('全览');snap('fit')
  label('回己灶');v=snap('return own');assert v['ui']['page']=='workshop'
  last=v['ui']['t']
  for _ in range(52):
   p.clock.run_for(200);q=f()['ui']
   if q['t']!=last or q['status']!='live':
    v=snap('advanced tick');last=q['t']
   if q['status']!='live':break
  out['receipts']=p.evaluate('qaReceipts')
  out['pass']=not out['errors']
 except Exception as e:out.update(error=str(e)[:1300],trace=traceback.format_exc()[-1200:],**{'pass':False})
 finally:p.close()
 return out
log=D/args.log;assert log.parent==D and log.suffix=='.jsonl'
with log.open('x',encoding='utf8') as f:
 def emit(v):print(json.dumps(v,ensure_ascii=False),file=f,flush=True)
 emit({'kind':'source','screen':sha(src),'entry':entry,'rule':sha(sources['rules']),'probe':sha(probe+HOOK),'fixtures':[{k:v for k,v in o.items() if k!='state'} for o in fixture_list]})
 with sync_playwright() as pw:
  b=pw.chromium.launch(executable_path=str(chrome),args=['--no-sandbox','--disable-dev-shm-usage'])
  try:
   for w in ([args.width] if args.width else [320,390]):
    specs=[('six-map0','current'),('twelve-map0','legacy')] if w==320 else [('six-map18','legacy'),('twelve-map0','current')]
    for fc in fixture_list:
     if (fc['spec']['id'],fc['generation']) not in specs or (args.case and fc['spec']['id']!=args.case):continue
     q=run(b,w,fc);emit(q);print(w,fc['spec']['id'],fc['generation'],q['pass'],q.get('error',''),flush=True)
  finally:b.close()
