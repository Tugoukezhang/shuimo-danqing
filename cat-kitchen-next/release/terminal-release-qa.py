"""Legal-history near-terminal fixture; actual assembled play.html, native touch.
Observe canvas call order and rule/save state only, no screenshots/media output.
"""
import argparse,pathlib,runpy,re,json,hashlib,traceback,sys
from playwright.sync_api import sync_playwright
A=argparse.ArgumentParser();A.add_argument('--log',required=True,type=pathlib.Path);A.add_argument('--candidate',action='store_true');A.add_argument('--width',type=int,choices=[320,390]);A.add_argument('--case',choices=['win','loss']);A.add_argument('--integrated',type=pathlib.Path);A.add_argument('--combat',type=pathlib.Path);A.add_argument('--stage3',type=pathlib.Path);A.add_argument('--stage4',type=pathlib.Path);A.add_argument('--release',type=pathlib.Path);A.add_argument('--game',type=pathlib.Path);A.add_argument('--manifest',type=pathlib.Path);A.add_argument('--checkout',type=pathlib.Path);A.add_argument('--integrated-args',default='[true,true]');A.add_argument('--entry-sha');A.add_argument('--screen-sha');A.add_argument('--hide',action='store_true');A.add_argument('--geometry-guard',action='store_true');A=A.parse_args()
here=pathlib.Path(__file__).resolve().parent;root=here.parents[1];base=root/'R50-restored-clean';checkout=here.parent/'restore-git-4a2830f'
joint=bool(A.integrated or A.combat or A.stage3 or A.stage4 or A.release)
if joint:
 assert not A.candidate and A.entry_sha and A.screen_sha
 if A.release:
  release=A.release.resolve();checkout=(A.checkout or here.parent/'restore-git-ui-8f2ad82').resolve();game=(A.game or here.parent/'restore-git-game-22c99c9').resolve()
  assembly=runpy.run_path(str(release/'assemble-release.py'))
  html,meta=assembly['build'](base,checkout,release,json.loads(A.manifest.read_text()) if A.manifest else None,game=game)
 elif A.stage4:
  stage4=A.stage4.resolve();checkout=(A.checkout or here.parent/'restore-git-ui-8f2ad82').resolve()
  assembly=runpy.run_path(str(stage4/'assemble-game.py'))
  html,meta=assembly['build'](base,checkout,stage4,json.loads(A.manifest.read_text()) if A.manifest else None)
 elif A.stage3:
  stage3=A.stage3.resolve();checkout=(A.checkout or here.parent/'restore-git-combat-6a07').resolve()
  assembly=runpy.run_path(str(stage3/'assemble-ui.py'))
  html,meta=assembly['build'](base,checkout,stage3,json.loads(A.manifest.read_text()) if A.manifest else None)
 elif A.combat:
  combat=A.combat.resolve()
  html,meta=runpy.run_path(str(combat/'assemble-combat.py'))['build'](base,checkout,combat)
 else:
  checkout=A.integrated.resolve()
  args=json.loads(A.integrated_args)
  html,meta=runpy.run_path(str(checkout/'tools/assemble-r50.py'))['build'](base,checkout,*args)
else:
 html,meta=runpy.run_path(str(checkout/'tools/assemble-r50.py'))['build'](base,checkout,True,True)
sha=lambda x:hashlib.sha256(x.encode() if isinstance(x,str) else x).hexdigest()
assert meta['entrySHA256']==(A.entry_sha if joint else '66382ee3bba48a282bcfbd5510b2786ae509651b95712c01e324e63b1c5690a3')
parts=re.findall(r'<script(?:\s[^>]*)?>(.*?)</script>',html,re.S)
assert sha(parts[2])==(A.screen_sha if joint else '7615204232b7c79eeed451e47bed6df0b6851977dfbf7ec45853e200bb57f3c2')
if A.candidate:
 new=runpy.run_path(str(here/'r50-terminal-adapter.py'))['adapt_screen'](parts[2],(here/'terminal-tail.js').read_text());html=html.replace(parts[2],new,1);meta.update(screenSHA256=sha(new),entrySHA256=sha(html),entryBytes=len(html.encode()))
html=html.encode();URL='http://terminal-qa.invalid/play.html';chrome=root/'R49-browser-test/chrome-headless-shell-linux64/chrome-headless-shell'
natural=(here.parent/'qa-natural/recovered-natural.py').read_text();HOOK=natural.split('HOOK=r"""',1)[1].split('"""',1)[0]
# Capture exact paint order for the *main* canvas, not screenshots. Terminal raw
# state is observed at the first full canvas clear, strictly after rule save.
OBS=r"""(()=>{
 const C=CanvasRenderingContext2D.prototype,F=C.fillRect,G=C.fill,I=C.drawImage,S=C.stroke;
 const raf=window.requestAnimationFrame;let ts=0,terminal=null,frames=[],frame=null;
 window.requestAnimationFrame=function(cb){return raf.call(this,t=>{ts=t;cb(t)})};
 const main=g=>g.canvas===document.querySelector('canvas');
 const note=(g,k,d)=>{if(main(g)&&frame)frame.calls.push([k,d])};
 C.fillRect=function(x,y,w,h){if(main(this)&&x===0&&y===0&&w===this.canvas.width&&h===this.canvas.height){
  if(frame){frame.labels=naturalFrame.labels.map(v=>v.t);frames.push(frame)};
  const raw=localStorage.getItem('kitchen-room-v1');const q=raw&&JSON.parse(raw);
  ts=performance.now();if(terminal===null&&q&&['won','lost'].includes(q.status)){terminal=ts;frames=[]}
  frame=terminal===null?null:{age:ts-terminal,rawStatus:q?.status,t:q?.t,record:q?.record, calls:[]};
 }return F.call(this,x,y,w,h)};
 C.fill=function(...a){if(String(this.fillStyle)==='rgba(30, 45, 35, 0.7)')note(this,'modal',this.fillStyle);return G.apply(this,a)};
 C.stroke=function(...a){if(['rgba(164, 218, 234, 0.42)','rgba(169, 223, 235, 0.42)'].includes(String(this.strokeStyle)))note(this,'flight',this.strokeStyle);return S.apply(this,a)};
 C.drawImage=function(img,...a){if(typeof assets!=='undefined'){
  if(img===assets.vfx34||img===assets.vfx)note(this,'fx',a.slice(0,4));
  if(img===assets.endings)note(this,'ending-art',a.slice(0,4));
  if([assets.founders,assets.pantry,assets.flight,assets.cats,assets.stoves,assets.finalCats,assets.actors,assets.chefMotion41].includes(img))note(this,'actor',a.slice(0,4));
 }return I.call(this,img,...a)};
 window.terminalEvidence=()=>({origin:terminal,frames:frames.filter(v=>v.age<950),current:frame});
})()"""
GEOM=r"""(()=>{
 const old=CanvasRenderingContext2D.prototype.drawImage;
 const meta=[],main=g=>g.canvas===document.querySelector('canvas');
 CanvasRenderingContext2D.prototype.drawImage=function(img,...a){
  if(main(this)&&typeof assets!=='undefined'&&a.length===8&&terminalEvidence().origin!==null){
   const key=['founders','catMotion41','chefMotion41','actors','vfx34'].find(k=>img===assets[k]);
   if(key){const m=this.getTransform(),b=this.canvas.getBoundingClientRect(),kx=b.width/this.canvas.width,ky=b.height/this.canvas.height;
    const dest=(x,y)=>[b.x+(m.a*x+m.c*y+m.e)*kx,b.y+(m.b*x+m.d*y+m.f)*ky];
    meta.push({age:performance.now()-terminalEvidence().origin,key,source:a.slice(0,4),dst:a.slice(4),
      root:dest(0,0),center:dest(a[4]+a[6]/2,a[5]+a[7]/2),alpha:this.globalAlpha});
   }
  }return old.call(this,img,...a);
 }
 window.terminalGeometry=()=>meta.filter(x=>x.age<950);
})()"""
if A.geometry_guard:OBS+=';'+GEOM
RECORD=r"""(()=>{const original=Rules.second;window.ruleTerminal=null;Rules.second=function(s,visual){
 const before={t:s.t,status:s.status,record:{...s.record},room:s.rooms[s.player].hp,door:s.rooms[s.player].door};
 const shots=[],contacts=[],contactResults=[],shotResults=[];
 const cb=e=>{shots.push({kind:e.actor?.kind,room:e.room,miss:e.miss,slots:e.slots,actorHp:e.actor?.hp,point:e.worldPoint});return visual?.(e)};
 Object.assign(cb,visual);cb.contactMeta=(a,m)=>{contacts.push({kind:a.kind,room:a.room,hp:a.hp,mark:m});return visual?.contactMeta?.(a,m)};
 cb.contactResultMeta=(a,m,d)=>{contactResults.push({kind:a.kind,mark:m,detail:d});return visual?.contactResultMeta?.(a,m,d)};
 cb.shotResultMeta=(a,e,d)=>{shotResults.push({kind:a.kind,detail:d});return visual?.shotResultMeta?.(a,e,d)};
 const value=original(s,cb);
 if(before.status==='live'&&s.status!=='live')window.ruleTerminal={before,after:JSON.parse(JSON.stringify(s)),shots,contacts,contactResults,shotResults};return value;
}})()"""
hist=[json.loads(l) for l in (here.parent/'qa-natural/recovered-natural-first.jsonl').read_text().splitlines()][1:]
FIXTURE=r"""({initial,actions,loss})=>{const s=Rules.restore(initial),history=[];let last=null;for(let i=0;i<140&&s.status==='live';i++){
 if(!loss)for(const a of actions.filter(a=>a.t===s.t&&a.t!==0)){
  const ok=a.action.startsWith('stove')?Rules.action(s,s.player,'stove'):Rules.build(s,s.player,a.slot,a.action.split(' ')[1]);
  if(!ok)throw Error('legal historical action failed '+JSON.stringify(a));history.push(a);
 }
 last=JSON.parse(JSON.stringify(s));const shots=[],contacts=[];const cb=e=>shots.push({room:e.room,kind:e.actor?.kind,miss:e.miss,slots:e.slots});cb.actorMeta=true;cb.contactMeta=(c,m)=>contacts.push({room:c.room,kind:c.kind,mark:m});
 Rules.second(s,cb);
 if(s.status!=='live')return {pre:last,post:JSON.parse(JSON.stringify(s)),shots,contacts,history};
}throw Error('no terminal');}"""
def run(br,w,h,loss):
 ctx=br.new_context(viewport={'width':w,'height':h},device_scale_factor=2,has_touch=True);ctx.add_init_script(HOOK+';'+OBS);ctx.route('**/*',lambda r:r.fulfill(status=200,content_type='text/html;charset=utf-8',body=html) if r.request.url==URL else r.abort())
 p=ctx.new_page();err=[];p.on('pageerror',lambda e:err.append(str(e)));o={'viewport':[w,h],'case':'loss' if loss else 'win','controlledLegalHistory':True}
 try:
  def boot():
   p.wait_for_function('Object.values(assets).every(v=>v.naturalWidth)',timeout=25000);p.clock.install();p.clock.pause_at(p.evaluate('Date.now()/1000')+.2);p.clock.run_for(70)
  p.goto(URL,wait_until='domcontentloaded');boot()
  prior=hist[0];init=prior['steps'][0 if loss else 1]['state']
  fix=p.evaluate(FIXTURE,{'initial':init,'actions':prior['actions'],'loss':loss})
  assert fix['post']['status']==('lost' if loss else 'won'),fix['post']['status']
  if A.stage4 or A.release:assert 'freezeRuleVersion' not in fix['pre'] and 'freezeRuleVersion' not in fix['post']
  o.update(pre=fix['pre'],expected=fix['post'],fixtureShots=fix['shots'],fixtureContacts=fix['contacts'],history=fix['history'])
  ctx.close();ctx=br.new_context(viewport={'width':w,'height':h},device_scale_factor=2,has_touch=True);ctx.add_init_script(HOOK+';'+OBS);ctx.add_init_script("localStorage.setItem('kitchen-room-v1',"+json.dumps(json.dumps(fix['pre'],ensure_ascii=False))+")");ctx.route('**/*',lambda r:r.fulfill(status=200,content_type='text/html;charset=utf-8',body=html) if r.request.url==URL else r.abort());p=ctx.new_page();p.on('pageerror',lambda e:err.append(str(e)));p.goto(URL,wait_until='domcontentloaded');boot();p.evaluate(RECORD)
  def labels():return p.evaluate('naturalFrame.labels.map(v=>v.t)')
  def click(label):
   fr=p.evaluate('({labels:naturalFrame.labels,targets:naturalFrame.targets})');q=[v for v in fr['labels'] if v['t']==label][-1];x=q['x']+q['w']/2;y=q['y']-q['h']*.35;ts=[r for r in fr['targets'] if r['x']<=x<r['x']+r['w'] and r['y']<=y<r['y']+r['h']];assert ts,(label,q,fr['targets']);r=min(ts,key=lambda r:r['w']*r['h']);p.touchscreen.tap(r['x']+r['w']/2,r['y']+r['h']/2);p.clock.run_for(45)
  for _ in range(8):
   if '继续守厨房' in labels():break
   p.clock.run_for(100)
  o['loadedLabels']=labels()
  assert '继续守厨房' in labels(),labels()
  click('继续守厨房')
  def raw():return p.evaluate("localStorage.getItem('kitchen-room-v1')")
  for _ in range(90):
   if json.loads(raw())['status']!='live':break
   p.clock.run_for(34)
  actual=json.loads(raw());assert actual['status']==fix['post']['status'];o.update(actual=actual,ruleTerminal=p.evaluate('ruleTerminal'))
  if A.stage4:assert 'freezeRuleVersion' not in actual
  o['sameTerminalState']=actual==fix['post'];o['rawSHA']=sha(raw());o['earlyLabels']=labels()
  # Native touch during pre-existing 750ms inert result transition; must
  # neither reselect nor mutate. Use actual gameplay pause area if present.
  p.touchscreen.tap(w*.87,h*.055);p.clock.run_for(45);assert sha(raw())==o['rawSHA']
  o['earlyTouchSameRaw']=True
  if A.stage3 or A.stage4 or A.release:
   # Terminal HUD is deliberately noninteractive and never forecasts play.
   assert '本局结束 · 无需继续操作' in o['earlyLabels'] and not any(x in o['earlyLabels'] for x in ['暂停','总图','回己灶']),o['earlyLabels']
   assert not any('秒后' in x or '来客临近' in x for x in o['earlyLabels']),o['earlyLabels']
   assert ('厨房失守' if loss else '守灶成功') in o['earlyLabels'] and '已结算' in o['earlyLabels'],o['earlyLabels']
   r=actual['rooms'][actual['player']];assert f"房门 {r['door']}/90 · 主厨 {r['hp']}/65" in o['earlyLabels'],o['earlyLabels']
  if A.geometry_guard:
   # Wait until the actual card is drawn but the original 750ms gate is
   # still closed. Native touch the displayed result button, not a guessed
   # control. Advance the clock only after dispatch; result page must remain.
   for _ in range(55):
    if '返回标题' in labels():break
    p.clock.run_for(16)
   cap=p.evaluate('({now:performance.now(),start:terminalEvidence().origin,frameAge:terminalEvidence().current.age})')
   o['guardTapWallAge']=cap['now']-cap['start'];o['guardTapAge']=cap['frameAge']
   assert 0<=o['guardTapAge']<750,(o['guardTapAge'],o['guardTapWallAge'],labels())
   click('返回标题');assert '返回标题' in labels() and sha(raw())==o['rawSHA']
   o['actualResultGuardHeld']=True
  if A.hide:
   assert A.candidate or joint
   # Actual screen host boundary call, not a claim of native OS background.
   p.evaluate('game.hide()');p.clock.run_for(34)
   o['hostHideClearsTail']='返回标题' in labels() and '本局已结算 · 末次反馈' not in labels()
   assert o['hostHideClearsTail'] and sha(raw())==o['rawSHA']
  p.clock.run_for(900)
  o['evidence']=p.evaluate('terminalEvidence()');
  if A.geometry_guard:o['geometry']=p.evaluate('terminalGeometry()')
  o['finalLabels']=labels();o['sameRawAfterTail']=sha(raw())==o['rawSHA'];assert o['sameRawAfterTail'] and '返回标题' in labels()
  click('返回标题');assert sha(raw())==o['rawSHA'];o['trustedTouches']=p.evaluate('naturalTouches.filter(v=>v.trusted&&v.type==="touch").length')
  assert not err and o['trustedTouches']==(4 if A.geometry_guard else 3)
  frames=o['evidence']['frames'];modal=[v for v in frames if any(k=='modal' for k,d in v['calls'])]
  impact=[v for v in frames if any(k=='fx' for k,d in v['calls'][:next((i for i,(k,d) in enumerate(v['calls']) if k=='modal'),len(v['calls']))])]
  flights=[v for v in frames if any(k=='flight' for k,d in v['calls'])]
  o['firstModalAge']=modal[0]['age'];o['firstImpactAge']=impact[0]['age'] if impact else None;o['impactFramesBeforeModal']=sum(v['age']<modal[0]['age'] for v in impact);o['firstFlightAge']=flights[0]['age'] if flights else None
  assert o['sameTerminalState'] and (impact or A.hide)
  if A.hide:
   assert o['firstModalAge']<200
  elif A.candidate or joint:
   assert 400<=o['firstModalAge']<=755 and o['impactFramesBeforeModal']>0,(o['firstModalAge'],o['impactFramesBeforeModal'])
   if joint and loss:
    assert o['firstImpactAge']>=240 and o['firstImpactAge']<280 and o['firstModalAge']>=720
    assert any(x['detail'].get('fatalChef') for x in o['ruleTerminal']['contactResults'])
   assert '本局已结算 · 末次反馈' in o['earlyLabels'] and '返回标题' not in o['earlyLabels']
  else:assert o['firstModalAge']<=20 and o['impactFramesBeforeModal']==0
  o['passed']=True
 except Exception as e:o.update(passed=False,error=str(e)[:1400],traceback=traceback.format_exc()[-2000:])
 finally:o['pageErrors']=err;ctx.close()
 return o
with A.log.open('x',encoding='utf8') as f:
 def emit(v):
  f.write(json.dumps(v,ensure_ascii=False)+'\n');f.flush()
  if 'evidence' in v:
   frames=v['evidence']['frames'];short=[(round(q['age'],1),[k for k,d in q['calls'] if k!='actor']) for q in frames]
   print({k:v[k] for k in ['viewport','case','passed','sameTerminalState','sameRawAfterTail']},'events',v['fixtureShots'],v['fixtureContacts'],'first',next((x for x in short if 'modal' in x[1]),None),'fx',next((x for x in short if 'fx' in x[1] or 'flight' in x[1]),None),flush=True)
  else:print({k:v[k] for k in v.keys() & {'kind','assembly','viewport','case','passed','error','loadedLabels','pageErrors'}},flush=True)
 emit({'kind':'metadata','assembly':meta,'actualEntrySHA':sha(html),'method':'Controlled legitimate rule replay from previously observed actual t0, no HP/time/status injection, observer-only rules wrapper; native touchscreen real continue and title; virtual RAF time, not performance.'})
 with sync_playwright() as pw:
  br=pw.chromium.launch(executable_path=str(chrome),args=['--no-sandbox','--disable-gpu-shader-disk-cache','--disable-cache','--disk-cache-size=1','--media-cache-size=1'])
  try:
   for w,h in [(320,568),(390,844)]:
    if A.width is None or A.width==w:
     for loss in [False,True]:
      if A.case is None or A.case==('loss' if loss else 'win'):emit(run(br,w,h,loss))
  finally:br.close()
