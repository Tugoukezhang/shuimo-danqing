"""Independent exact Stage9 and one locked Stage10 label candidate native
Canvas numeric parity gate. Fixed observational 20ms RAF time, not FPS.
Uses exclusively lawful fixed rule-model save + actual UI touch path.
No screenshots/pixel reads/HTML/media/export/product writing."""
from pathlib import Path
import argparse,hashlib,json,re,runpy,subprocess,traceback,itertools,math,collections
from datetime import datetime,timezone,timedelta
from playwright.sync_api import sync_playwright
P=argparse.ArgumentParser();P.add_argument('--log',type=Path,required=True);P.add_argument('--case');P.add_argument('--skip',action='append',default=[]);P.add_argument('--width',type=int,choices=[320,390]);P.add_argument('--candidate-module',type=Path);P.add_argument('--candidate-adapter',type=Path);P.add_argument('--candidate-screen-sha');P.add_argument('--candidate-entry-sha');P.add_argument('--adapter-fn',default='adapt_screen');A=P.parse_args()
D=Path(__file__).resolve().parent;N=D.parents[1];ROOT=N.parent;B=ROOT/'R50-restored-clean';C=N/'restore-git-ui-8f2ad82';G=N/'restore-git-game-22c99c9';U=N/'restore-git-release-fbe67f5';T=N/'restore-git-ground-d1f15f9';S=N/'restore-git-causal-dfcf8d3';V=N/'restore-git-readable-e263e12';P9=N/'readability-stage9/label-qa'
sha=lambda v:hashlib.sha256(v if isinstance(v,bytes) else v.encode()).hexdigest();jsha=lambda o:sha(json.dumps(o,ensure_ascii=False,separators=(',',':')))
BASE={'screenSHA256':'3b47a2870a8de858092d2f02fe522ee06d57e7b4e13fa7f810c8d3b4024e22e0','rulesSHA256':'8e91bde3ddbf76029493b14f2ae2b2e43501c01295b762400313e3a6fe25a941','entrySHA256':'3e6bc7f5fd9e1d506bf01c52732f0ac252c4bc0f7fd995a2c71192458350770a','hostSHA256':'4fce83a029913d0f824338d9fc5f769b606e49121b5670a50560d56d1aea41b2','nativeSHA256':'ed54f25576af07ec35a46275db41c72c14101bba7efe4b987411aaa5c14e7fa9'}
html,meta,parts=runpy.run_path(str(V/'assemble-readability.py'))['build_sources'](B,C,V,game=G,release=U,ground=T,causal=S)
assert all(meta[k]==v for k,v in BASE.items()) and sha(html)==BASE['entrySHA256'] and sha(parts['screen'])==BASE['screenSHA256'] and sha(parts['rules'])==BASE['rulesSHA256']
old=parts['screen'];src=old
if A.candidate_module:
 assert A.candidate_adapter and A.candidate_screen_sha and A.candidate_entry_sha
 import inspect
 fn=runpy.run_path(str(A.candidate_adapter.resolve()))[A.adapter_fn]
 src=(fn(old,A.candidate_module.read_text(),BASE['screenSHA256']) if len(inspect.signature(fn).parameters)==3 else fn(old,A.candidate_module.read_text()))
 assert sha(src)==A.candidate_screen_sha and sha(html.replace(old,src,1))==A.candidate_entry_sha
entry=sha(html.replace(old,src,1));probe=src
def edit(a,b):
 global probe
 assert probe.count(a)==1,a[:120];probe=probe.replace(a,b,1)
def scope(name,metadata,field):
 global probe
 i=probe.index('function '+name+'(');indent=probe[probe.rfind('\n',0,i)+1:i];assert not indent.strip();part=probe[i:];start=part.index('{',part.index(')')+1);close=re.search(r'\n'+re.escape(indent)+r'\}(?=\n|$)',part[start:]);assert close,(name,indent);end=start+close.start()+1+len(indent);assert end>start
 pre=f'const qaSaved=qa9.{field};qa9.{field}='+metadata+';try{';post=f'}}finally{{qa9.{field}=qaSaved;}}';probe=probe[:i]+part[:start+1]+pre+part[start+1:end]+post+part[end:]
i=probe.index('function defenseBody(');j=probe.find('\n function ',i+2);part=probe[i:j];m=re.search(r'body\(c\.kind,.*?\);',part,re.S);assert m;m=m.group(0)
edit(m,"qa9.actor={role:'cat',id:s.cats.indexOf(c),ref:qa9.identity(c),kind:c.kind,room:c.room,root:pos,size,walk:!!c.walk};"+m+"qa9.actor=null;")
scope('chefMotion',"{role:'chef',root:{x,y:foot},size,pose,face}",'actor')
scope('gunArt',"{role:'facility',type,key,root:{x,y},size}",'actor')
scope('fixtureGround50',"{role:'facility',type,root:{x:cx,y:cy},size}",'actor')
scope('paintCombatLabel',"{...label,ref:label.role==='rank'?qa9.identity(s.cats[Number(label.id.split(':')[1])]):null,members:qa9.members[label.id]||null,rect}",'label')
# Exact group membership snapshot taken where *actual* members are selected.
edit('function defenseCrowd48(project){','function defenseCrowd48(project){s.cats.forEach(c=>qa9.identity(c));')
mark="labels.push({role:'count',id:'count:'+i+':'+(part===walking?'walk':'near'),"
if A.candidate_module:mark="const v={role:'count',id:'count:'+i+':'+(part===walking?'walk':'near'),"
edit(mark,"qa9.members['count:'+i+':'+(part===walking?'walk':'near')]=rest.map(c=>qa9.identity(c)).sort((a,b)=>a-b);"+mark)
if A.candidate_module:
 mark="if(missing&&i===room&&local){const q=project(worlds[i].gate),v="
 edit(mark,"if(missing&&i===room&&local){qa9.members['missing:'+i]=missingActors.map(c=>qa9.identity(c)).sort((a,b)=>a-b);const q=project(worlds[i].gate),v=")
else:
 mark="if(missing&&i===room&&local){const q=project(worlds[i].gate);"
 edit(mark,mark+"qa9.members['missing:'+i]=group.filter(c=>!visible(c)).map(c=>qa9.identity(c)).sort((a,b)=>a-b);")
# Timing is true host monotonic captured before diagnostic clock install.
# Only label collection+placement and placement call; not full frame FPS.
mark="const local=page==='workshop'||page==='ending'&&sceneResultView==='workshop';"
edit(mark,"qa9.layoutStart=qa9.realNow();"+mark)
mark='const placedProtection8=labelSlot10.place(' if A.candidate_module else 'const placedProtection8=KitchenCombatLabels.layout('
edit(mark,"qa9.callStart=qa9.realNow();"+mark)
# After actual independent production layout and before existing paint. Also
# works with the promised unchanged output contract in the candidate.
mark='for(const v of placedProtection8){'
edit(mark,"qa9.layoutMs=qa9.realNow()-qa9.layoutStart;qa9.callMs=qa9.realNow()-qa9.callStart;if(qa9.active)qa9.layout={bounds:[4,sceneTop+3,352,Math.max(18,sceneBottom-sceneTop-6)],inputs:labels.map(v=>({...v,ref:v.role==='rank'?qa9.identity(s.cats[Number(v.id.split(':')[1])]):null,members:qa9.members[v.id]||null})),obstacles,placed:placedProtection8.map(v=>({label:{...v.label,ref:v.label.role==='rank'?qa9.identity(s.cats[Number(v.label.id.split(':')[1])]):null,members:qa9.members[v.label.id]||null},rect:v.rect}))};"+mark)
mark='KitchenProtectionState.paint(g,v,panel);'
edit(mark,"if(qa9.active)qa9.protection.push({room:i,rect:v.rect,rows:v.rows});"+mark)
mark='KitchenProtectionState.paintInline(g,fallback);'
edit(mark,"if(qa9.active)qa9.protection.push({room:i,inline:fallback});"+mark)
mark="fitText(x2+4,b-(protectedStatus?4:3),status,w2-8,protectedStatus?10:12,'#f1e3c3',650);"
edit(mark,"qa9.statusScope={name,status,protectedStatus,box:[x2,b-15,w2,15]};"+mark+"qa9.statusScope=null;")
edit('function panel(x,y,w,h,color,r=8){',"function panel(x,y,w,h,color,r=8){if(qa9.active&&qa9.label)qa9.panel(g,x,y,w,h,color);")
edit('function draw(now){','function draw(now){now=qa9.step();')
edit('g.restore();env.frame(draw);',"""qa9.ui={page,room,map:s.map,t:s.t,clock,phase,status:s.status,viewH,clip:[0,sceneTop,360,sceneBottom-sceneTop],drawer:sceneDrawer?{kind:sceneDrawer.kind,slot:sceneDrawer.slot}:null,targets:buttons.map(b=>({x:b.x,y:b.y,w:b.w,h:b.h,custom:!!b.hit})),state:JSON.stringify(s),cats:s.cats.map(c=>({ref:qa9.identity(c),room:c.room,hp:c.hp,maxHp:c.maxHp,kind:c.kind,rank:c.trailRank,captain:!!c.trailCaptain,delay:c.delay,walk:c.walk,inside:!!c.inside}))};if(qa9.active)qa9.finalize();g.restore();env.frame(draw);""")
subprocess.run(['node','--check'],input=probe,text=True,capture_output=True,check=True);html=html.replace(old,probe,1)
HOOK=r"""(()=>{
 const p=CanvasRenderingContext2D.prototype,fr=p.fillRect,ft=p.fillText,di=p.drawImage,refs=new WeakMap();let next=0,tick=0;
 const q=window.qa9={realNow:performance.now.bind(performance),active:false,seq:0,labels:[],panels:[],arts:[],protection:[],members:{},layout:null,frames:[],actor:null,label:null,ui:null,touches:[],step:()=>tick+=20,identity:c=>{if(!c)return null;if(!refs.has(c))refs.set(c,++next);return refs.get(c);}};
 const main=g=>g.canvas===document.querySelector('canvas');
 const pos=(g,x,y)=>{const m=g.getTransform(),k=360/g.canvas.width;return [(m.a*x+m.c*y+m.e)*k,(m.b*x+m.d*y+m.f)*k]};
 const rect=(g,x,y,w,h)=>{const ps=[pos(g,x,y),pos(g,x+w,y),pos(g,x,y+h),pos(g,x+w,y+h)],xs=ps.map(a=>a[0]),ys=ps.map(a=>a[1]);return [Math.min(...xs),Math.min(...ys),Math.max(...xs)-Math.min(...xs),Math.max(...ys)-Math.min(...ys)]};
 q.panel=(g,x,y,w,h,color)=>q.panels.push({label:q.label,rect:rect(g,x,y,w,h),color});
 q.finalize=()=>q.frames.push({id:q.seq,ui:q.ui,labels:q.labels,panels:q.panels,arts:q.arts,layout:q.layout,protection:q.protection,layoutMs:q.layoutMs,callMs:q.callMs});
 p.fillRect=function(x,y,w,h){if(main(this)&&x===0&&y===0&&w===this.canvas.width&&h===this.canvas.height){q.seq++;q.labels=[];q.panels=[];q.arts=[];q.layout=null;q.members={};q.protection=[];q.statusScope=null;}return fr.call(this,x,y,w,h)};
 p.fillText=function(t,x,y,...a){if(main(this)){const pt=pos(this,x,y),m=this.getTransform(),w=Math.min(this.measureText(t).width,a[0]??Infinity)*Math.abs(m.a)*360/this.canvas.width,l=pt[0]-(this.textAlign==='center'?w/2:['end','right'].includes(this.textAlign)?w:0);q.labels.push({t:String(t),scope:q.label?.id||null,x:l+w/2,y:pt[1],font:this.font,w,statusScope:q.statusScope||null});}return ft.call(this,t,x,y,...a)};
 p.drawImage=function(im,...a){if(q.active&&main(this)&&a.length===8&&typeof assets!=='undefined'&&(q.actor||im===assets.gateArt)){
  const r=rect(this,a[4],a[5],a[6],a[7]),key=Object.keys(assets).find(k=>assets[k]===im)||'?';
  if(im===assets.gateArt){const cell=Math.round(a[1]/a[3])*2+Math.round(a[0]/a[2]);if(cell!==3)q.arts.push({role:'gate',cell,key,source:a.slice(0,4),rect:r,alpha:this.globalAlpha});}
  else q.arts.push({...q.actor,key,source:a.slice(0,4),rect:r,alpha:this.globalAlpha});
 }return di.call(this,im,...a)};
 document.addEventListener('pointerup',e=>q.touches.push({trusted:e.isTrusted,type:e.pointerType}),true);
})();"""
F=P9/'legal-stage9-fixtures.json';fx=json.loads(F.read_text());fixtures=fx['fixtures'];URL='http://stage10-label-qa.invalid/play.html';CHROME=ROOT/'R49-browser-test/chrome-headless-shell-linux64/chrome-headless-shell'
def inter(a,b):return max(0,min(a[0]+a[2],b[0]+b[2])-max(a[0],b[0]))*max(0,min(a[1]+a[3],b[1]+b[3])-max(a[1],b[1]))
def union(rs):
 x=min(r[0] for r in rs);y=min(r[1] for r in rs);X=max(r[0]+r[2] for r in rs);Y=max(r[1]+r[3] for r in rs);return [x,y,X-x,Y-y]
def compact(v,stage):
 u=v['ui'];layout=v['layout'];groups={}
 for p in v['panels']:groups.setdefault(p['label']['id'],[]).append(p)
 labels=[]
 for k,ps in groups.items():
  z=ps[0]['label'];labels.append({**z,'drawRect':union([p['rect'] for p in ps]),'paintText':[(a['t'],a['font']) for a in v['labels'] if a['scope']==k]})
 arts=v['arts'];tot=collections.Counter();over=[]
 for a,b in itertools.combinations(labels,2):
  ov=inter(a['drawRect'],b['drawRect'])
  if ov>1e-7:tot['peer']+=ov;over.append({'label':a['id'],'role':'peer','obstacle':b['id'],'area':ov})
 for a in labels:
  r=a['drawRect'];tot['outside']+=max(0,r[2]*r[3]-inter(r,u['clip']))
  for b in arts:
   ov=inter(r,b['rect']);role=b['role']
   if ov<=1e-7:continue
   own=a['role']=='device' and role=='facility' and a.get('root')==b.get('root')
   tag='ownFacility' if own else role
   tot[tag]+=ov;over.append({'label':a['id'],'role':tag,'obstacle':b.get('ref',b.get('key')),'area':ov})
 # Existing production obstacles separate from actual art rects.
 if layout:
  for l in layout['placed']:
   k=l['label']['id']
   for o in layout['obstacles']:
    if o.get('id')==k:continue
    ov=inter(l['rect'],o['rect'])
    if ov<=1e-7:continue
    key='hardProxy' if o['weight']>=13 else 'softProxy';tot[key]+=ov;tot[key+'Weighted']+=ov*o['weight']
 # Exact original label root/role/info, actual source cell/rect transforms,
 # not effective pixels. Strip observer-specific reference from art SHA.
 artsha=jsha([{k:z for k,z in a.items() if k!='ref'} for a in arts])
 return {'stage':stage,'frame':v['id'],'page':u['page'],'room':u['room'],'t':u['t'],'clock':u['clock'],'status':u['status'],'clip':u['clip'],'drawer':u['drawer'],'stateSHA':sha(u['state']),'targetsSHA':jsha(u['targets']),'artsSHA':artsha,'actorRoots':list({a['ref']: {'ref':a['ref'],'root':a['root'],'room':a['room'],'size':a['size']} for a in arts if a['role']=='cat'}.values()),'cats':u['cats'],'labels':labels,'layout':layout,'protection':v['protection'],'area':dict(tot),'overlap':over,'mapStatusPaint':[a for a in v['labels'] if a.get('statusScope')],'layoutMs':v.get('layoutMs'),'callMs':v.get('callMs')}
def run(br,w,fixture):
 h=568 if w==320 else 844;state=json.dumps(fixture['state'],ensure_ascii=False,separators=(',',':'));o={'kind':'case','viewport':[w,h],'spec':fixture['spec'],'fixtureSHA':sha(state),'controlledDensity':False,'frames':[],'actions':[],'errors':[],'pass':False}
 p=br.new_page(viewport={'width':w,'height':h},device_scale_factor=2,is_mobile=True,has_touch=True);ses=p.context.new_cdp_session(p)
 p.route('**/*',lambda rr:rr.fulfill(status=200,content_type='text/html;charset=utf-8',body=html) if rr.request.url==URL else rr.abort());p.add_init_script("if(localStorage.getItem('kitchen-room-v1')===null)localStorage.setItem('kitchen-room-v1',"+json.dumps(state)+");"+HOOK);p.on('pageerror',lambda e:o['errors'].append(str(e)))
 try:
  p.goto(URL,wait_until='load');p.wait_for_function("qa9.ui&&Object.values(assets).every(a=>a.naturalWidth)",timeout=20000)
  dt=datetime(2026,1,1,tzinfo=timezone.utc);p.clock.install(time=dt);p.clock.pause_at(dt+timedelta(seconds=1));p.clock.run_for(100)
  box=p.locator('canvas').bounding_box();sc=box['width']/360;o['canvas']=box
  def frame():return p.evaluate('({ui:qa9.ui,labels:qa9.labels})')
  def click(text):
   f=frame();ls=[x for x in f['labels'] if x['t']==text];assert ls,(text,[x['t'] for x in f['labels']]);q=ls[-1];x,y=q['x'],q['y']-4;assert any(a['x']<=x<=a['x']+a['w'] and a['y']<=y<=a['y']+a['h'] for a in f['ui']['targets']),(text,x,y);p.touchscreen.tap(box['x']+x*sc,box['y']+y*sc);o['actions'].append({'label':text,'xy':[x,y]});p.clock.run_for(34)
  def drag():
   f=frame();clip=f['ui']['clip'];y=clip[1]+clip[3]*.55;start=(200,y);end=(148,y-32)
   def pt(q):return {'x':box['x']+q[0]*sc,'y':box['y']+q[1]*sc}
   ses.send('Input.dispatchTouchEvent',{'type':'touchStart','touchPoints':[pt(start)]})
   for i in range(1,5):
    z=(start[0]+(end[0]-start[0])*i/4,start[1]+(end[1]-start[1])*i/4);ses.send('Input.dispatchTouchEvent',{'type':'touchMove','touchPoints':[pt(z)]})
   ses.send('Input.dispatchTouchEvent',{'type':'touchEnd','touchPoints':[]});o['actions'].append({'label':'native pan','from':start,'to':end});p.clock.run_for(34)
  def capture(tag,ms,action=None):
   p.evaluate('qa9.frames=[];qa9.active=true');
   if action:action()
   p.clock.run_for(ms);raw=p.evaluate('qa9.active=false;qa9.frames');o['frames'] += [compact(v,tag) for v in raw if v['ui']['page'] in ('workshop','district','ending') and v['layout']]
  def live(page):return frame()['ui']['page']==page and frame()['ui']['status']=='live'
  def has(text):return any(x['t']==text for x in frame()['labels'])
  click('继续守厨房');assert live('workshop');p.wait_for_function('Object.values(assets).every(a=>a.naturalWidth)',timeout=20000)
  # Exact older 320/6 diagnostic timing reproduces the actual prior jump.
  # 12-cat direct room sampled longer; defeat is not prevented to reach UI.
  twelve=fixture['spec']['count']==12
  capture('workshop direct',650 if not twelve else 800)
  if live('workshop'):capture('district focus',1000 if not twelve else 300,lambda:click('总图'))
  if live('district'):
   if has('全览'):capture('district fit',230 if not twelve else 120,lambda:click('全览'))
   else:capture('district fit',230 if not twelve else 120)
   if live('district') and has('＋'):capture('district zoom',230 if not twelve else 120,lambda:click('＋'))
   if live('district') and has('＋'):click('＋')
   if live('district'):capture('district pan',230 if not twelve else 120,drag)
   if live('district') and has('全览'):capture('district refit',160,lambda:click('全览'))
   if live('district') and has('回己灶'):capture('workshop return',350 if not twelve else 120,lambda:click('回己灶'))
  o['end']=frame()['ui']['status'];o['trustedTouch']=p.evaluate('qa9.touches');assert o['trustedTouch'] and all(v['trusted'] and v['type']=='touch' for v in o['trustedTouch']);o['pass']=not o['errors'] and bool(o['frames'])
 except Exception as e:o.update(error=str(e)[:850],traceback=traceback.format_exc()[-1500:])
 finally:p.close()
 return o
assert A.log.resolve().parent==D and A.log.suffix=='.jsonl'
with A.log.open('x',encoding='utf-8') as f:
 def emit(x):f.write(json.dumps(x,ensure_ascii=False,separators=(',',':'))+'\n');f.flush()
 emit({'kind':'source','base':BASE,'actualScreen':sha(src),'actualEntry':entry,'rulesSHA':sha(parts['rules']),'probeSHA':sha(probe+HOOK),'fixturesSHA':sha(F.read_bytes()),'fixtureScriptSHA':sha((P9/'legal-stage9-fixtures.js').read_bytes()),'candidateModuleSHA':sha(A.candidate_module.read_bytes()) if A.candidate_module else None,'cadence':20,'notPerf':True,'fixtureFailures':fx['failures']})
 with sync_playwright() as pw:
  br=pw.chromium.launch(executable_path=str(CHROME),args=['--no-sandbox','--disable-dev-shm-usage','--disable-gpu-shader-disk-cache','--disk-cache-size=1','--media-cache-size=1'])
  try:
   for w in ([A.width] if A.width else [320,390]):
    select=['six-mixed','twelve']+(['middle-six'] if w==320 else ['edge-danger-six'])
    for fx1 in fixtures:
     k=fx1['spec']['id']
     if (A.case and k!=A.case) or (not A.case and k not in select) or str(w)+':'+k in A.skip:continue
     q=run(br,w,fx1);emit(q);print(w,k,q['pass'],len(q['frames']),[x['label'] for x in q['actions']],q.get('error',''),flush=True)
  finally:br.close()
