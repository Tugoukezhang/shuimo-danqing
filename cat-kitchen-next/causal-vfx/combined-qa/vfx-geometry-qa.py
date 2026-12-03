"""Actual Stage7/final Stage8 numeric ground-cue / combat-label geometry audit.
Existing exact model fixtures, actual browser touch, diagnostic 20ms RAF time.
No screenshot, pixel read, product edit, media or complete HTML write/export.
"""
from pathlib import Path
import argparse,hashlib,json,re,runpy,subprocess,traceback,collections,itertools,math
from datetime import datetime,timezone,timedelta
from playwright.sync_api import sync_playwright
P=argparse.ArgumentParser();P.add_argument('--stage-dir',type=Path,required=True);P.add_argument('--expected-json',required=True);P.add_argument('--log',type=Path,required=True);P.add_argument('--width',type=int,choices=(320,390));P.add_argument('--profile',choices=('shot','label','repair','protection'),default='shot');P.add_argument('--case');P.add_argument('--safe',action='store_true');P.add_argument('--layout-input',action='store_true');P.add_argument('--cue-call',action='append',default=[],help='Exact qualified call e.g. KitchenExample.paint=shield');A=P.parse_args()
D=Path(__file__).resolve().parent;ROOT=D.parents[2];K=ROOT/'kitchen-next-20261203';B=ROOT/'R50-restored-clean';C=K/'restore-git-ui-8f2ad82';G=K/'restore-git-game-22c99c9';R=K/'restore-git-release-fbe67f5';S7=K/'restore-git-ground-d1f15f9';stage=A.stage_dir.resolve();expected=json.loads(A.expected_json)
sha=lambda v:hashlib.sha256(v if isinstance(v,bytes) else v.encode()).hexdigest();jsha=lambda o:sha(json.dumps(o,ensure_ascii=False,separators=(',',':')))
# Future composer support must use the exact prior product, never a partial branch.
if (stage/'assemble-causal-vfx.py').is_file():
 fn=runpy.run_path(str(stage/'assemble-causal-vfx.py'))['build_sources'];html,meta,components=fn(B,C,stage,game=G,release=R,ground=S7)
elif (stage/'assemble-ground-effects.py').is_file():
 html,meta,components=runpy.run_path(str(stage/'assemble-ground-effects.py'))['build_sources'](B,C,stage,game=G,release=R)
else:raise ValueError('Expected exact Stage7 or Stage8 compositor')
assert set(expected)=={'screenSHA256','rulesSHA256','entrySHA256','hostSHA256','nativeSHA256'} and all(meta[k]==v for k,v in expected.items()),{k:meta.get(k) for k in expected};old=components['screen'];assert sha(old)==expected['screenSHA256'] and sha(html)==expected['entrySHA256'];probe=old
# Each scope observes actual rendering within an existing function, not guessed sprite bounds.
def edit(a,b):
 global probe
 assert probe.count(a)==1,a[:130];probe=probe.replace(a,b,1)
def scope(name,metadata,field):
 global probe
 i=probe.index('function '+name+'(');indent=probe[probe.rfind('\n',0,i)+1:i];assert not indent.strip();part=probe[i:];start=part.index('{',part.index(')')+1);close=re.search(r'\n'+re.escape(indent)+r'\}(?=\n|$)',part[start:]);assert close,(name,indent);end=start+close.start()+1+len(indent);assert end>start
 pre=f'const qaSaved=qa8.{field};qa8.{field}='+metadata+';try{';post=f'}}finally{{qa8.{field}=qaSaved;}}';probe=probe[:i]+part[:start+1]+pre+part[start+1:end]+post+part[end:]
# Capture actual cat body call after any ground cue layered before it.
i=probe.index('function defenseBody(');j=probe.find('\n function ',i+2);part=probe[i:j];m=re.search(r'body\(c\.kind,.*?\);',part,re.S);assert m;call=m.group(0)
edit(call,"qa8.actor={role:'cat',id:s.cats.indexOf(c),ref:qa8.identity(c),room:c.room,root:pos,size};"+call+"qa8.actor=null;")
scope('chefMotion',"{role:'chef',root:{x,y:foot},size,pose,face}",'actor')
scope('gunArt',"{role:'facility',type,key,root:{x,y},size}",'actor')
scope('fixtureGround50',"{role:'facility',type,root:{x:cx,y:cy},size}",'actor')
scope('paintCombatLabel',"{role:label.role,id:label.id,room:label.room,root:label.root,rank:label.rank,count:label.count,ranks:label.ranks,level:label.level,hp:label.hp,maxHp:label.maxHp,captain:!!label.captain,ref:label.role==='rank'?qa8.identity(s.cats[Number(label.id.split(':')[1])]):null,rect}",'label')
scope('mapLabel44',"{role:'mapLabel',id:'map:'+name,name,status,root:{x,y},rect:[x,y,w,h]}",'label')
# Existing sprite effect and projectile are separate baseline effects; nested cue scope takes precedence.
scope('spriteFX',"qa8.newCue(qa8.cue?.kind==='repairHealSource'?'repairHealTarget':qa8.cue?.kind||'existingFX',{cell,x,y,size,age,parent:qa8.cue?.meta})",'cue')
scope('projectile',"qa8.newCue(qa8.cue?.kind||'existingProjectile',{x,y,ice,scale,parent:qa8.cue?.meta})",'cue')
# New-stage exact cue call points. Observe arguments/paths without invoking extra paints.
for token,kind in [('KitchenKillFeedback.paint','kill'),('KitchenFrostState8.paint','frost'),('KitchenProtectionState.paint','protection')]+[tuple(x.split('=',1)) for x in A.cue_call]:
 n=probe.count(token+'(')
 if n:probe=probe.replace(token+'(',f"qa8.callCue('{kind}',{token},")
 elif any(x.startswith(token+'=') for x in A.cue_call):raise ValueError('Required actual cue call absent: '+token)
if 'function productionFlowMark(' in probe:
 probe,n=re.subn(r'(?<!function )\bproductionFlowMark\(',"qa8.callCue('productionFlow',productionFlowMark,",probe);assert n>0,n
if 'function drawRepairFeedback(' in probe:scope('drawRepairFeedback',"qa8.newCue('repairHealSource',{})",'cue')
# Input to the exact layout captured separately from output. Keep only actual identities and geometry.
bounds='[4,sceneTop+3,352,Math.max(18,sceneBottom-sceneTop-6)]'
layoutProbe=lambda placed: "if(qa8.active)qa8.layout={bounds:"+bounds+",inputs:labels.map(v=>({...v,ref:v.role==='rank'?qa8.identity(s.cats[Number(v.id.split(':')[1])]):null})),obstacles,placed:"+placed+".map(v=>({id:v.label.id,rect:v.rect}))};"
mark='for(const v of KitchenCombatLabels.layout(labels,obstacles,'+bounds+')){'
if probe.count(mark)==1:edit(mark,'const qaPlaced=KitchenCombatLabels.layout(labels,obstacles,'+bounds+');'+layoutProbe('qaPlaced')+'for(const v of qaPlaced){')
else:
 mark='const placedProtection8=KitchenCombatLabels.layout(labels,obstacles,'+bounds+');'
 edit(mark,mark+layoutProbe('placedProtection8'))
mark='function panel(x,y,w,h,color,r=8){';edit(mark,mark+"if(qa8.active&&qa8.label)qa8.panel(g,x,y,w,h,color);" )
mark='function draw(now){';edit(mark,mark+'now=qa8.step();')
mark='g.restore();env.frame(draw);';edit(mark,"qa8.ui={page,room,map:s.map,t:s.t,clock,phase,status:s.status,viewH,clip:[0,sceneTop,360,sceneBottom-sceneTop],drawer:sceneDrawer?{kind:sceneDrawer.kind,slot:sceneDrawer.slot}:null,targets:buttons.map(b=>({x:b.x,y:b.y,w:b.w,h:b.h,custom:!!b.hit})),state:JSON.stringify(s)};if(qa8.active)qa8.finalize();"+mark)
# Probe syntax validation is in memory. Error output shows only standard parser code diagnostics, not raw program.
subprocess.run(['node','--check'],input=probe,text=True,capture_output=True,check=True)
html=html.replace(old,probe,1).encode()
HOOK=r"""(()=>{
 const C=CanvasRenderingContext2D.prototype,refs=new WeakMap(),paths=new WeakMap();let next=0,tick=0;
 const q=window.qa8={active:false,sequence:0,labels:[],panels:[],arts:[],vfx:[],frames:[],actor:null,label:null,cue:null,layout:null,order:0,serial:0,ui:null,step:()=>tick+=20,identity:c=>{if(!c)return null;if(!refs.has(c))refs.set(c,++next);return refs.get(c);}};
 window.qaTouches=[];
 const main=g=>g.canvas===document.querySelector('canvas'),P=(g,x,y)=>{const m=g.getTransform(),k=360/g.canvas.width;return [(m.a*x+m.c*y+m.e)*k,(m.b*x+m.d*y+m.f)*k]};
 const bounds=ps=>{if(!ps.length)return null;const xs=ps.map(p=>p[0]),ys=ps.map(p=>p[1]),x=Math.min(...xs),y=Math.min(...ys);return [x,y,Math.max(...xs)-x,Math.max(...ys)-y]};
 const rect=(g,x,y,w,h)=>bounds([P(g,x,y),P(g,x+w,y),P(g,x,y+h),P(g,x+w,y+h)]);
 q.newCue=(kind,meta)=>({kind,meta,id:++q.serial});
 q.callCue=(kind,fn,...args)=>{const prev=q.cue,a=args[1],nums=args.slice(2).filter(Number.isFinite);let meta={nums};if(kind==='kill'&&a)meta={...meta,at:a.at,duration:a.duration,ice:a.ice,actor:refs.has(a.actor)?refs.get(a.actor):null,hasReceipt:!!a.receipt,target:a.target};else if(kind==='frost'&&a&&typeof a==='object'){meta={...meta,x:a.x,y:a.y,rect:a.rect,segments:a.segments,alpha:a.alpha}}else if(kind==='protection'&&a){meta={...meta,rect:a.rect,rows:a.rows}}else if(kind==='productionFlow'){meta={kind:args[0],x:args[1],y:args[2],size:args[3],age:args[4],shortage:args[5]}}q.cue=q.newCue(kind,meta);try{return fn(...args)}finally{q.cue=prev}};
 q.panel=(g,x,y,w,h,color)=>q.panels.push({...q.label,painted:rect(g,x,y,w,h),color,order:++q.order});
 q.finalize=()=>q.frames.push({id:q.sequence,ui:q.ui,labels:q.labels,panels:q.panels,arts:q.arts,vfx:q.vfx,layout:q.layout});
 const cue=g=>q.active&&main(g)&&q.cue;
 function path(g){let p=paths.get(g);if(!p||p.id!==q.cue?.id){p={id:q.cue?.id,ps:[]};paths.set(g,p)}return p}
 function add(g,x,y){path(g).ps.push(P(g,x,y))}
 function ellipse(g,x,y,rx,ry,rot=0){const m=g.getTransform(),k=360/g.canvas.width,cos=Math.cos(rot),sin=Math.sin(rot),cx=P(g,x,y),xx=k*Math.hypot((m.a*cos+m.c*sin)*rx,(-m.a*sin+m.c*cos)*ry),yy=k*Math.hypot((m.b*cos+m.d*sin)*rx,(-m.b*sin+m.d*cos)*ry);path(g).ps.push([cx[0]-xx,cx[1]-yy],[cx[0]+xx,cx[1]+yy]);}
 function mark(g,shape,v,extra={}){if(!cue(g)||!v)return;const cueCopy=q.cue;q.vfx.push({kind:cueCopy.kind,cueId:cueCopy.id,meta:cueCopy.meta,shape,rect:v,alpha:g.globalAlpha,order:++q.order,...extra});}
 const wrap=(name,fn)=>{const old=C[name];if(typeof old==='function')C[name]=function(...a){fn(this,a);return old.apply(this,a)}};
 wrap('fillRect',(g,a)=>{if(main(g)&&a[0]===0&&a[1]===0&&a[2]===g.canvas.width&&a[3]===g.canvas.height){q.sequence++;q.labels=[];q.panels=[];q.arts=[];q.vfx=[];q.layout=null;q.order=0;q.serial=0;}else if(cue(g))mark(g,'fillRect',rect(g,...a.slice(0,4)),{fill:g.fillStyle});});
 wrap('fillText',(g,a)=>{if(main(g)){const t=String(a[0]),m=g.getTransform(),k=360/g.canvas.width,n=Math.min(g.measureText(t).width,a[3]??Infinity),w=Math.abs(m.a)*n*k,xy=P(g,a[1],a[2]);q.labels.push({t,x:xy[0]+(g.textAlign==='center'?0:['end','right'].includes(g.textAlign)?-w/2:w/2),y:xy[1],scope:q.label?.id});}});
 wrap('beginPath',(g)=>{if(cue(g))paths.set(g,{id:q.cue.id,ps:[]})});
 for(const n of ['moveTo','lineTo'])wrap(n,(g,a)=>{if(cue(g))add(g,a[0],a[1])});
 wrap('rect',(g,a)=>{if(cue(g)){add(g,a[0],a[1]);add(g,a[0]+a[2],a[1]);add(g,a[0],a[1]+a[3]);add(g,a[0]+a[2],a[1]+a[3]);}});
 wrap('roundRect',(g,a)=>{if(cue(g)){add(g,a[0],a[1]);add(g,a[0]+a[2],a[1]);add(g,a[0],a[1]+a[3]);add(g,a[0]+a[2],a[1]+a[3]);}});
 wrap('arc',(g,a)=>{if(cue(g))ellipse(g,a[0],a[1],a[2],a[2])});
 wrap('ellipse',(g,a)=>{if(cue(g))ellipse(g,...a.slice(0,5))});
 wrap('quadraticCurveTo',(g,a)=>{if(cue(g))for(let i=0;i<4;i+=2)add(g,a[i],a[i+1])});
 wrap('bezierCurveTo',(g,a)=>{if(cue(g))for(let i=0;i<6;i+=2)add(g,a[i],a[i+1])});
 wrap('fill',(g)=>{if(cue(g))mark(g,'fill',bounds(path(g).ps),{fill:g.fillStyle});});
 wrap('stroke',(g)=>{if(cue(g)){const b=bounds(path(g).ps),m=g.getTransform(),k=360/g.canvas.width,w=Math.max(Math.hypot(m.a,m.b),Math.hypot(m.c,m.d))*g.lineWidth*k,ext=w/2;if(b)mark(g,'stroke',[b[0]-ext,b[1]-ext,b[2]+w,b[3]+w],{width:w,stroke:g.strokeStyle,lineJoin:g.lineJoin,lineCap:g.lineCap,miterLimit:g.miterLimit});}});
 wrap('drawImage',(g,a)=>{if(!q.active||!main(g)||a.length!==9||typeof assets==='undefined')return;const im=a[0],r=rect(g,...a.slice(5,9)),source=a.slice(1,5),key=Object.keys(assets).find(k=>assets[k]===im)||'?';if(q.cue){mark(g,'sprite',r,{key,source});return;}if(im===assets.gateArt){const cell=Math.round(a[2]/a[4])*2+Math.round(a[1]/a[3]);if(cell!==3)q.arts.push({role:'gate',cell,key,source,rect:r,order:++q.order,alpha:g.globalAlpha});}else if(q.actor)q.arts.push({...q.actor,key,source,rect:r,order:++q.order,alpha:g.globalAlpha});});
 document.addEventListener('pointerup',e=>qaTouches.push({trusted:e.isTrusted,type:e.pointerType}),true);
})();"""
# Actual lawful model fixtures; controlled density in shot case is explicitly not natural simultaneous spawn.
if A.profile=='shot':
 F=K/'ground-effects-stage7/shot-contact/shot-fixtures.js';srcfx=json.loads(subprocess.check_output(['node',str(F),str(ROOT)],text=True));assert srcfx['rulesSHA']=='7537a8f6e987cffa7710d91b419e00c2a67ee67d83ffef019a06b5672eff7de9';fixtures=[{'id':str(x['count']),'state':x['initial'],'controlled':True,'count':x['count'],'eventReceipts':x['shots']} for x in srcfx['fixtures']]
elif A.profile=='label':
 F=C/'ui/combat-labels/legal-label-fixtures.js';srcfx=json.loads(subprocess.run(['node',str(F)],input=(B/'wechat/trail.js').read_text()+'\n'+components['rules'],text=True,capture_output=True,check=True).stdout);fixtures=[{'id':x['spec']['id'],'state':x['state'],'count':x['spec']['count'],'controlled':False} for x in srcfx]
elif A.profile=='repair':
 F=K/'causal-vfx-stage8/repair-heal/fixtures-v1.json';srcfx=json.loads(F.read_text());assert srcfx['rulesSHA']=='7537a8f6e987cffa7710d91b419e00c2a67ee67d83ffef019a06b5672eff7de9';fixtures=[{'id':x['name'],'state':x['pre'],'count':len(x['pre']['cats']),'controlled':x['controlledInitial']} for x in srcfx['fixtures']]
elif A.profile=='protection':
 F=K/'causal-vfx-stage8/shield-state/shield-fixtures-current.json';srcfx=json.loads(F.read_text());fixtures=[{'id':x['spec']['id'],'state':x['state'],'count':x['spec']['count'],'controlled':False} for x in srcfx['fixtures']]
else:raise ValueError('Unknown exact fixture profile')
URL='http://stage8-geometry.invalid/play.html';CHROME=ROOT/'R49-browser-test/chrome-headless-shell-linux64/chrome-headless-shell'
def intersect(a,b):return max(0,min(a[0]+a[2],b[0]+b[2])-max(a[0],b[0]))*max(0,min(a[1]+a[3],b[1]+b[3])-max(a[1],b[1]))
def union(rs):
 x=min(a[0] for a in rs);y=min(a[1] for a in rs);X=max(a[0]+a[2] for a in rs);Y=max(a[1]+a[3] for a in rs);return [x,y,X-x,Y-y]
def compact(v,stage):
 u=v['ui'];group={}
 for p in v['panels']:group.setdefault(p['id'],[]).append(p)
 labels=[]
 for id,ps in group.items():
  p=ps[0];a={k:z for k,z in p.items() if k not in ('painted','color','rect','order')};a['rect']=union([x['painted'] for x in ps]);a['order']=min(x['order'] for x in ps);a['lastOrder']=max(x['order'] for x in ps);a['text']=[x['t'] for x in v['labels'] if x.get('scope')==id];labels.append(a)
 arts=v['arts'];cue=v['vfx'];stats={}
 for x in cue:
  a=x['rect'];z=stats.setdefault(x['kind'],{'shapes':0,'area':0,'outside':0,'overlap':{},'overdraw':{}});z['shapes']+=1;z['area']+=a[2]*a[3];z['outside']+=max(0,a[2]*a[3]-intersect(a,u['clip']))
  for y in [*arts,*labels]:
   role='label' if y in labels else y['role'];ov=intersect(a,y['rect']);
   if ov>1e-8:
    z['overlap'][role]=z['overlap'].get(role,0)+ov
    if x['order']>y.get('lastOrder',y['order']):z['overdraw'][role]=z['overdraw'].get(role,0)+ov
 f={'stage':stage,'id':v['id'],'page':u['page'],'room':u['room'],'t':u['t'],'clock':u['clock'],'status':u['status'],'clip':u['clip'],'stateSHA':sha(u['state']),'targetsSHA':jsha(u['targets']),'labels':labels,'arts':arts,'vfx':cue,'metrics':stats}
 if A.layout_input:f['layout']=v['layout']
 return f
def run(browser,w,fixture):
 h=568 if w==320 else 844;state=json.dumps(fixture['state'],ensure_ascii=False,separators=(',',':'));p=browser.new_page(viewport={'width':w,'height':h},device_scale_factor=2,is_mobile=True,has_touch=True);ses=p.context.new_cdp_session(p)
 o={'kind':'case','viewport':[w,h],'fixture':fixture['id'],'controlledDensity':fixture['controlled'],'count':fixture.get('count'),'fixtureSHA':sha(state),'frames':[],'actions':[],'errors':[],'pass':False};p.route('**/*',lambda rr:rr.fulfill(status=200,content_type='text/html;charset=utf-8',body=html) if rr.request.url==URL else rr.abort());p.add_init_script("if(localStorage.getItem('kitchen-room-v1')===null)localStorage.setItem('kitchen-room-v1',"+json.dumps(state)+");"+HOOK);p.on('pageerror',lambda e:o['errors'].append(str(e)))
 try:
  if A.safe:ses.send('Emulation.setSafeAreaInsetsOverride',{'insets':{'top':44,'right':4,'bottom':34,'left':4}})
  p.goto(URL,wait_until='load');p.wait_for_function("qa8.ui&&Object.values(assets).every(a=>a.naturalWidth)",timeout=20000)
  b=datetime(2026,1,1,tzinfo=timezone.utc);p.clock.install(time=b);p.clock.pause_at(b+timedelta(seconds=1));p.clock.run_for(100)
  box=p.locator('canvas').bounding_box();sc=box['width']/360;o['canvas']=box;o['scale']=sc
  if A.safe:assert box['y']>=43.9 and box['y']+box['height']<=h-34+.1,box
  def frame():return p.evaluate('({ui:qa8.ui,labels:qa8.labels})')
  def click(text):
   f=frame();ls=[x for x in f['labels'] if x['t']==text];assert ls,(text,[x['t'] for x in f['labels']]);q=ls[-1];x,y=q['x'],q['y']-4;assert any(a['x']<=x<=a['x']+a['w'] and a['y']<=y<=a['y']+a['h'] for a in f['ui']['targets']),(text,x,y);p.touchscreen.tap(box['x']+x*sc,box['y']+y*sc);o['actions'].append({'label':text,'xy':[x,y]});p.clock.run_for(34)
  def capture(tag,ms,action=None):
   p.evaluate('qa8.frames=[];qa8.active=true');
   if action:action()
   p.clock.run_for(ms);raw=p.evaluate('qa8.active=false;qa8.frames');o['frames'] += [compact(v,tag) for v in raw if v['ui']['page'] in ('workshop','district','ending')]
  click('继续守厨房');assert frame()['ui']['page']=='workshop'
  # Actual lazy art decode may finish between browser callbacks. Bounded real
  # wait to finish assets before diagnostic frame recording, no rule-state injection.
  p.wait_for_function('Object.values(assets).every(a=>a.naturalWidth)',timeout=20000)
  if A.profile in ('shot','repair'):
   capture('workshop actual committed FX',1100)
   if frame()['ui']['page']=='workshop':capture('district during retained FX',650,lambda:click('总图'))
  else:
   capture('workshop actual dense labels',650)
   if frame()['ui']['page']=='workshop':capture('district actual dense labels',1000,lambda:click('总图'))
  o['trustedTouch']=p.evaluate('qaTouches');assert len(o['trustedTouch'])==len(o['actions']) and all(x['trusted'] and x['type']=='touch' for x in o['trustedTouch']);o['pass']=not o['errors'] and bool(o['frames'])
 except Exception as e:o.update(error=str(e)[:700],traceback=traceback.format_exc()[-1500:])
 finally:p.close()
 sums={};maxima={}
 for f in o['frames']:
  for k,v in f['metrics'].items():
   z=sums.setdefault(k,{'frames':0,'shapes':0,'outside':0,'overlap':{},'overdraw':{}});z['frames']+=1;z['shapes']+=v['shapes'];z['outside']+=v['outside']
   for role in ('overlap','overdraw'):
    for a,b in v[role].items():z[role][a]=z[role].get(a,0)+b;maxima.setdefault(k,{}).setdefault(role,{});maxima[k][role][a]=max(maxima[k][role].get(a,0),b)
 o['summary']=sums;o['maxPerFrame']=maxima;return o
assert A.log.resolve().parent==D and A.log.suffix=='.jsonl'
with A.log.open('x',encoding='utf-8') as fp:
 def emit(q):fp.write(json.dumps(q,ensure_ascii=False,separators=(',',':'))+'\n');fp.flush()
 emit({'kind':'source','lock':expected,'actualScreen':sha(old),'actualEntry':sha(html) if False else meta['entrySHA256'],'probeSHA':sha(probe+HOOK),'fixtureScriptSHA':sha(F.read_bytes()),'diagnosticCadence':20,'safe':A.safe,'notPerf':True,'profile':A.profile})
 with sync_playwright() as pw:
  br=pw.chromium.launch(executable_path=str(CHROME),args=['--no-sandbox','--disable-dev-shm-usage','--disable-gpu-shader-disk-cache','--disk-cache-size=1','--media-cache-size=1'])
  try:
   for w in ([A.width] if A.width else (320,390)):
    for f in fixtures:
     if A.case and f['id']!=A.case:continue
     r=run(br,w,f);emit(r);print(w,f['id'],r['pass'],len(r['frames']),{k:v['shapes'] for k,v in r['summary'].items()},r.get('error',''),flush=True)
  finally:br.close()
