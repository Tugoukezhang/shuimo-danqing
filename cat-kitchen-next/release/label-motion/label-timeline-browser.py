"""Continuous actual native Canvas label timeline diagnostic, not a performance test.
Lawful model-created saves; fixed 20ms callback timestamps from first draw make
paired rule/visual trajectories reproducible. Real Rules.second advances as usual;
no runtime state injection after save, no screenshots/pixel reads/media.
"""
from pathlib import Path
import argparse,runpy,hashlib,json,re,subprocess,math,itertools,traceback,collections
from playwright.sync_api import sync_playwright
P=argparse.ArgumentParser();P.add_argument('--candidate',action='store_true');P.add_argument('--width',type=int,choices=[320,390]);P.add_argument('--case');P.add_argument('--edge',action='store_true');P.add_argument('--log',type=Path,required=True);A=P.parse_args()
D=Path(__file__).resolve().parent;ROOT=D.parents[2];N=ROOT/'kitchen-next-20261203';R=ROOT/'R50-restored-clean';C=N/'restore-git-ui-8f2ad82';G=N/'restore-git-game-22c99c9'
sha=lambda x:hashlib.sha256(x if isinstance(x,bytes) else x.encode()).hexdigest();jsha=lambda x:sha(json.dumps(x,ensure_ascii=False,separators=(',',':')))
html,meta,sources=runpy.run_path(str(G/'assemble-game.py'))['build_sources'](R,C,G);assert (meta['screenSHA256'],meta['rulesSHA256'],meta['entrySHA256'])==('7cee8b97974abf0dd0cbe8860ad717c090483c688ba29a4fd380e1e0feacd3bd','7537a8f6e987cffa7710d91b419e00c2a67ee67d83ffef019a06b5672eff7de9','8b90c281626eb13c356b8fe900c8aec272e1e6a45588e47420518321fcd1f639')
old=sources['screen'];src=runpy.run_path(str(D/'r50-label-motion-bridge.py'))['adapt_screen'](old,(D/'label-motion.js').read_text()) if A.candidate else old
entry=sha(html.replace(old,src,1));probe=src
F=N/'restore-git-ui-8f2ad82/ui/combat-labels/legal-label-fixtures.js';fixtures=json.loads(subprocess.run(['node',str(F)],input=(R/'wechat/trail.js').read_text()+'\n'+sources['rules'],text=True,capture_output=True,check=True).stdout)
def edit(a,b):
 global probe
 assert probe.count(a)==1,a[:100];probe=probe.replace(a,b,1)
def scope_function(start,end,scope,var):
 global probe
 x=probe.index(start);y=probe.index(end,x+len(start));chunk=probe[x:y];line=chunk.index('{',chunk.index(')')+1);chunk=chunk[:line+1]+f"const qaPrev=qaTimeline.{var};qaTimeline.{var}="+scope+';try{'+chunk[line+1:];last=chunk.rfind('}');chunk=chunk[:last]+f'}}finally{{qaTimeline.{var}=qaPrev;}}'+chunk[last:];probe=probe[:x]+chunk+probe[y:]
bodymark="body(c.kind,pose,pos.x,pos.y,size,face,moving,{age:s.t*1000+clock,actionAge:attack||!ordinaryMarker&&c.skillAt===s.t?Math.min(480,clock):undefined,hitAge:c.hitAt===s.t?Math.max(0,clock-280):undefined,dodge,fog:!!c.fog,contactLead});"
edit(bodymark,"qaTimeline.bodyActive={role:'cat',id:s.cats.indexOf(c),ref:qaTimeline.identity(c),kind:c.kind,room:c.room,root:pos,size,walk:!!c.walk};"+bodymark+"qaTimeline.bodyActive=null;")
scope_function(' function chefMotion(',' function cookingPose(', "{role:'chef',root:{x,y:foot},size,outfit:preview}",'bodyActive')
scope_function(' function gunArt(',' function projectile(', "{role:'facility',type,root:{x,y},size,key}",'bodyActive')
scope_function(' function fixtureGround50(',' function ', "{role:'facility',type,root:{x:cx,y:cy},size}",'bodyActive')
scope_function(' function paintCombatLabel(',' function ', "{role:label.role,id:label.id,root:label.root,room:label.room,level:label.level,type:label.type,rank:label.rank,captain:label.captain,hp:label.hp,maxHp:label.maxHp,count:label.count,ranks:label.ranks,ref:label.role==='rank'?qaTimeline.identity(s.cats[Number(label.id.split(':')[1])]):null,rect}",'labelActive')
edit('function panel(x,y,w,h,color,r=8){',"function panel(x,y,w,h,color,r=8){if(qaTimeline.active&&qaTimeline.labelActive)qaTimeline.panels.push({...qaTimeline.labelActive,painted:[x,y,w,h],color});")
edit('function draw(now){',"function draw(now){now=qaTimeline.step();")
mark='g.restore();env.frame(draw);';edit(mark,"qaTimeline.ui={page,room,map:s.map,t:s.t,clock,phase,status:s.status,viewH,clip:[0,sceneTop,360,sceneBottom-sceneTop],drawer:sceneDrawer?{kind:sceneDrawer.kind,slot:sceneDrawer.slot}:null,targets:buttons.map(b=>({x:b.x,y:b.y,w:b.w,h:b.h,custom:!!b.hit})),state:JSON.stringify(s)};if(qaTimeline.active)qaTimeline.finalize();"+mark)
html=html.replace(old,probe,1)
HOOK=r"""(()=>{
 const p=CanvasRenderingContext2D.prototype,fr=p.fillRect,ft=p.fillText,di=p.drawImage,P=Array.prototype.push,refs=new WeakMap();let next=0,tick=0;
 window.qaTimeline={active:false,sequence:0,labels:[],panels:[],arts:[],frames:[],bodyActive:null,labelActive:null,ui:null,touches:[],step:()=>tick+=20,identity:c=>{if(!c)return null;if(!refs.has(c))refs.set(c,++next);return refs.get(c);}};
 const q=qaTimeline,main=g=>g.canvas===document.querySelector('canvas');
 const pos=(g,x,y)=>{const m=g.getTransform(),k=360/g.canvas.width;return [(m.a*x+m.c*y+m.e)*k,(m.b*x+m.d*y+m.f)*k]};
 const cssRect=(g,x,y,w,h)=>{const m=g.getTransform(),b=g.canvas.getBoundingClientRect(),kx=b.width/g.canvas.width,ky=b.height/g.canvas.height;return {x:b.x+(m.a*x+m.c*y+m.e)*kx,y:b.y+(m.b*x+m.d*y+m.f)*ky,w:Math.abs(m.a*w)*kx,h:Math.abs(m.d*h)*ky};};
 q.finalize=()=>P.call(q.frames,{id:q.sequence,ui:q.ui,panels:q.panels,arts:q.arts,labels:q.labels});
 p.fillRect=function(x,y,w,h){if(main(this)&&x===0&&y===0&&w===this.canvas.width&&h===this.canvas.height){q.sequence++;q.labels=[];q.panels=[];q.arts=[];q.targets=[];q.targetActive=null;}return fr.call(this,x,y,w,h)};
 p.fillText=function(t,x,y,...a){if(main(this)){const n=Math.min(this.measureText(t).width,a[0]??Infinity),cx=x+(this.textAlign==='center'?-n/2:['right','end'].includes(this.textAlign)?-n:0),f=parseFloat((this.font.match(/[0-9.]+px/)||['0'])[0]);P.call(q.labels,{t:String(t),scope:q.labelActive?.id||null,...cssRect(this,cx,y,n,f)});}return ft.call(this,t,x,y,...a)};
 Array.prototype.push=function(...a){const r=a[0];if(a.length===1&&r&&typeof r.fn==='function'&&['x','y','w','h'].every(k=>Number.isFinite(r[k]))){const c=document.querySelector('canvas');if(c){if(q.targetActive!==this){q.targetActive=this;q.targets=[];}P.call(q.targets,{...cssRect(c.getContext('2d'),r.x,r.y,r.w,r.h),custom:typeof r.hit==='function'});}}return P.apply(this,a)};
 p.drawImage=function(im,...a){if(q.active&&main(this)&&a.length===8&&typeof assets!=='undefined'&&(q.bodyActive||im===assets.gateArt)){
  const points=[pos(this,a[4],a[5]),pos(this,a[4]+a[6],a[5]),pos(this,a[4],a[5]+a[7]),pos(this,a[4]+a[6],a[5]+a[7])],xs=points.map(x=>x[0]),ys=points.map(x=>x[1]),rect=[Math.min(...xs),Math.min(...ys),Math.max(...xs)-Math.min(...xs),Math.max(...ys)-Math.min(...ys)],key=Object.keys(assets).find(k=>assets[k]===im)||'?';
  if(im===assets.gateArt){const cell=Math.round(a[1]/a[3])*2+Math.round(a[0]/a[2]);if(cell!==3)P.call(q.arts,{role:'gate',cell,key,source:a.slice(0,4),rect});}
  else P.call(q.arts,{...q.bodyActive,key,source:a.slice(0,4),rect,alpha:this.globalAlpha});
 }return di.call(this,im,...a)};
 document.addEventListener('pointerup',e=>P.call(q.touches,{trusted:e.isTrusted,type:e.pointerType}),true);
})();"""
URL='http://stage6-label-motion.invalid/play.html';CHROME=ROOT/'R49-browser-test/chrome-headless-shell-linux64/chrome-headless-shell'
def intersect(a,b):return max(0,min(a[0]+a[2],b[0]+b[2])-max(a[0],b[0]))*max(0,min(a[1]+a[3],b[1]+b[3])-max(a[1],b[1]))
def union(rs):
 l=min(r[0] for r in rs);t=min(r[1] for r in rs);r=max(r[0]+r[2] for r in rs);b=max(r[1]+r[3] for r in rs);return [l,t,r-l,b-t]
def compact(v,stage):
 u=v['ui'];groups={}
 for p in v['panels']:groups.setdefault(p['id'],[]).append(p)
 labels=[]
 for id,ps in groups.items():
  p=ps[0];z={k:value for k,value in p.items() if k not in ('painted','color','rect')};z['rect']=union([x['painted'] for x in ps]);z['paintRect']=p['rect'];z['text']=[x['t'] for x in v['labels'] if x['scope']==id];labels.append(z)
 pair=sum(intersect(a['rect'],b['rect']) for a,b in itertools.combinations(labels,2));overlap=collections.Counter();hits=[]
 for a in labels:
  for b in v['arts']:
   if a['role']=='device' and b['role']=='facility' and a['root']==b.get('root'):continue
   area=intersect(a['rect'],b['rect']);
   if area>1e-6:overlap[b['role']]+=area;hits.append({'label':a['id'],'role':b['role'],'area':round(area,5)})
 outside=[a['id'] for a in labels if intersect(a['rect'],u['clip'])<a['rect'][2]*a['rect'][3]-1e-5]
 # Actual body draw transforms, source frame and roots; role ref ids are
 # diagnostic only and not included in cross-process geometry digest.
 arts=[{k:x for k,x in a.items() if k!='ref'} for a in v['arts']]
 return {'stage':stage,'frame':v['id'],'page':u['page'],'room':u['room'],'t':u['t'],'clock':u['clock'],'status':u['status'],'clip':u['clip'],'drawer':u['drawer'],'stateSHA':sha(u['state']),'targetsSHA':jsha(u['targets']),'artsSHA':jsha(arts),'labels':labels,'pairArea':pair,'bodyArea':sum(overlap.values()),'bodyByRole':dict(overlap),'outside':outside,'bodyHits':hits}
def continuity(frames):
 jumps=[];all_steps=[]
 for a,b in zip(frames,frames[1:]):
  if a['stage']!=b['stage'] or a['page']!=b['page'] or a['room']!=b['room'] or b['frame']!=a['frame']+1:continue
  old={z['id']:z for z in a['labels']}
  for q in b['labels']:
   p=old.get(q['id']);
   if not p or p['role']!=q['role'] or p['rect'][2:]!=q['rect'][2:] or p.get('ref')!=q.get('ref') or p.get('count')!=q.get('count') or p.get('ranks')!=q.get('ranks'):continue
   if not p.get('root') or not q.get('root'):continue
   dx=q['root']['x']-p['root']['x'];dy=q['root']['y']-p['root']['y'];bx=q['rect'][0]-p['rect'][0];by=q['rect'][1]-p['rect'][1];anchor=math.hypot(dx,dy);res=math.hypot(bx-dx,by-dy)
   if anchor<=6:
    e={'stage':b['stage'],'id':q['id'],'role':q['role'],'ref':q.get('ref'),'from':[a['t'],a['clock']],'to':[b['t'],b['clock']],'anchorDelta':[dx,dy],'plateDelta':[bx,by],'relativeJump':res,'before':p['rect'],'after':q['rect']};all_steps.append(res)
    if res>=12:jumps.append(e)
 return {'steps':len(all_steps),'jumpCount':len(jumps),'maxRelativeJump':max(all_steps,default=0),'jumps':sorted(jumps,key=lambda x:x['relativeJump'],reverse=True)}
def run(br,w,fixture):
 h=568 if w==320 else 844;state=json.dumps(fixture['state'],ensure_ascii=False,separators=(',',':'));out={'kind':'case','variant':'candidate' if A.candidate else 'baseline','viewport':[w,h],'spec':fixture['spec'],'fixtureSHA':sha(state),'frames':[],'actions':[],'errors':[],'pass':False}
 p=br.new_page(viewport={'width':w,'height':h},device_scale_factor=2,has_touch=True);p.route('**/*',lambda rr:rr.fulfill(status=200,content_type='text/html;charset=utf-8',body=html) if rr.request.url==URL else rr.abort());p.add_init_script("localStorage.setItem('kitchen-room-v1',"+json.dumps(state)+");"+HOOK);p.on('pageerror',lambda e:out['errors'].append(str(e)))
 try:
  p.goto(URL,wait_until='load');p.wait_for_function('Object.values(assets).every(a=>a.naturalWidth)');p.clock.install();p.clock.pause_at(p.evaluate('Date.now()/1000')+.25);p.clock.run_for(100)
  def frame():return p.evaluate('({labels:qaTimeline.labels,targets:qaTimeline.targets,ui:qaTimeline.ui})')
  def tap(x,y,label):p.touchscreen.tap(x,y);out['actions'].append({'label':label,'xy':[x,y]});p.clock.run_for(33)
  def click(text):
   f=frame();ls=[v for v in f['labels'] if v['t']==text];assert ls,(text,[x['t'] for x in f['labels']]);q=ls[-1];x=q['x']+q['w']/2;y=q['y']-q['h']*.35;rs=[r for r in f['targets'] if r['x']<=x<r['x']+r['w'] and r['y']<=y<r['y']+r['h']];assert rs,(text,q,f['targets']);r=min(rs,key=lambda r:r['w']*r['h']);tap(r['x']+r['w']/2,r['y']+r['h']/2,text)
  def capture(stage,ms,action=None):
   p.evaluate('qaTimeline.frames=[];qaTimeline.active=true');
   if action:action()
   p.clock.run_for(ms);raw=p.evaluate('qaTimeline.active=false;qaTimeline.frames');
   for v in raw:
    if v['ui']['page'] in ('workshop','district','ending'):out['frames'].append(compact(v,stage))
   return len(raw)
  click('继续守厨房');assert frame()['ui']['page']=='workshop';
  capture('district focus',1300,lambda:click('总图'));assert frame()['ui']['page'] in ('district','ending')
  if frame()['ui']['page']=='district':
   if any(x['t']=='全览' for x in frame()['labels']):capture('district fit reset',300,lambda:click('全览'))
   else:capture('district fit reset',300)
   if frame()['ui']['page']=='district':
    click('＋');capture('district zoom reset',300,lambda:click('＋'))
    if frame()['ui']['page']=='district' and any(x['t']=='全览' for x in frame()['labels']):click('全览')
    if frame()['ui']['page']=='district':
     click('回己灶');assert frame()['ui']['page']=='workshop';capture('workshop',1000)
  out['trustedTouch']=p.evaluate('qaTimeline.touches');assert len(out['trustedTouch'])==len(out['actions']) and all(x['trusted'] and x['type']=='touch' for x in out['trustedTouch']);out['pass']=not out['errors']
 except Exception as e:out.update(error=str(e)[:1500],traceback=traceback.format_exc()[-1800:])
 finally:p.close()
 out['continuity']=continuity(out['frames']);return out
assert A.log.resolve().parent==D and A.log.suffix=='.jsonl'
with A.log.open('x',encoding='utf8') as fp:
 def emit(q):fp.write(json.dumps(q,ensure_ascii=False,separators=(',',':'))+'\n');fp.flush()
 emit({'kind':'source','lock':meta,'actualScreen':sha(src),'actualEntry':entry,'probe':sha(probe+HOOK),'fixtureScriptSHA':sha(F.read_bytes()),'diagnosticCadence':20,'notPerf':True})
 with sync_playwright() as pw:
  br=pw.chromium.launch(executable_path=str(CHROME),args=['--no-sandbox','--disable-dev-shm-usage','--disk-cache-size=1','--media-cache-size=1'])
  try:
   for w in ([A.width] if A.width else (320,390)):
    for k in ([A.case] if A.case else ['six-mixed','twelve']+(['edge-danger-six'] if A.edge else [])):
     q=run(br,w,next(x for x in fixtures if x['spec']['id']==k));emit(q);print(w,k,q['pass'],len(q['frames']),q['continuity']['jumpCount'],q['continuity']['maxRelativeJump'],q.get('error',''),flush=True)
  finally:br.close()
