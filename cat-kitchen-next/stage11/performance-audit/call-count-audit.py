"""Read-only Stage10 exact-entry function and draw-command counts.
Functional virtual clock: not RAF/FPS or real hardware performance. No candidate,
no repeated full-render timing, no media/screenshot output."""
import argparse,hashlib,json,runpy,re,traceback,subprocess
from pathlib import Path
from playwright.sync_api import sync_playwright
P=argparse.ArgumentParser();P.add_argument('--log',required=True,type=Path);A=P.parse_args()
here=Path(__file__).resolve().parent;root=here.parents[2];d=root/'kitchen-next-20261203';stage=d/'restore-git-stage10-d6ddd4d'
html,meta,parts=runpy.run_path(str(stage/'assemble-stage10.py'))['build_sources'](root/'R50-restored-clean',d/'restore-git-ui-8f2ad82',stage,game=d/'restore-git-game-22c99c9',release=d/'restore-git-release-fbe67f5',ground=d/'restore-git-ground-d1f15f9',causal=d/'restore-git-causal-dfcf8d3',readability=d/'restore-git-readable-e263e12')
sha=lambda v:hashlib.sha256(v if isinstance(v,bytes) else v.encode()).hexdigest()
assert meta['screenSHA256']=='75e192607a29e953570ecad333a9190b51198891e5beb634abe1eada147fc897' and meta['entrySHA256']=='f45888803818722096dc8c1c2448a355921f687db8c328ce05803ea94dc62981'
assert meta['embeddedMediaChecked']==45 and meta['savedMedia'] is False
s=parts['screen']
def one(a,b):
 global s
 assert s.count(a)==1,(a,s.count(a));s=s.replace(a,b,1)
# Count exact function invocations and actual cache hits, not estimated FPS.
for name in ['worldCamera','overviewCamera','focusView44','projectedCorridor','roomPainting','stagedFoot48','deviceSize48','combatLabelObstacles','defenseCrowd48','nightCamera']:
 pattern=r'(function '+name+r'\([^\n]*\)\{)'
 # functions with default parentheses may need greedy line; anchor actual line start.
 matches=re.findall(pattern,s);assert len(matches)==1,(name,matches)
 a=matches[0];one(a,a+f'window.workAudit.bump("{name}");')
one("function syncLayout(){","function syncLayout(){const auditPrev=activeLayout;window.workAudit.bump('syncLayout');")
one("activeLayout=R.mapLayout(state.map??s.map,state.layoutVersion||1);worlds=activeLayout.worlds;",
    "activeLayout=R.mapLayout(state.map??s.map,state.layoutVersion||1);worlds=activeLayout.worlds;if(auditPrev!==activeLayout)window.workAudit.bump('layoutIdentityChanged');")
one("let mask=mapMasks.get(activeLayout);if(mask)return mask;","let mask=mapMasks.get(activeLayout);window.workAudit.bump(mask?'maskHit':'maskBuild');if(mask)return mask;")
one("for(const cx of axis(anchor.x,lim.xl,lim.xr,vw,mx,mx))for(const cy of axis(anchor.y,lim.yt,lim.yb,vh,mt,mb)){",
    "for(const cx of axis(anchor.x,lim.xl,lim.xr,vw,mx,mx))for(const cy of axis(anchor.y,lim.yt,lim.yb,vh,mt,mb)){window.workAudit.bump('focusCandidatePairs');")
one("const key=viewKey(kind),view=mapViews[key],{bounds}=mapGeometry44(),h=bottom-top,fit=Math.min(360/(bounds.r-bounds.l),h/(bounds.b-bounds.t));",
    "const key=viewKey(kind),view=mapViews[key],{bounds}=mapGeometry44(),h=bottom-top,fit=Math.min(360/(bounds.r-bounds.l),h/(bounds.b-bounds.t));window.workAudit.views.push({kind,top,bottom,h,oldHeight:view.height,layoutSame:view.layout===activeLayout,hadZ:!!view.z});")
# Count actual draw commands within only source functions, preserving exact
# original bodies and canvas state. No timing instrumentation.
def scope(name,tag):
 global s
 i=s.index('function '+name+'(');indent=s[s.rfind('\n',0,i)+1:i];part=s[i:]
 start=part.index('{',part.index(')')+1);close=re.search(r'\n'+re.escape(indent)+r'\}(?=\n|$)',part[start:]);assert close,(name,indent);end=start+close.start()+1+len(indent)
 s=s[:i]+part[:start+1]+f'const auditScope=window.workAudit.scope;window.workAudit.scope="{tag}";try{{'+part[start+1:end]+'}finally{window.workAudit.scope=auditScope;}'+part[end:]
scope('projectedCorridor','corridor');scope('roomPainting','room')
one("function draw(now){","function draw(now){window.workAudit.begin();")
one("g.restore();env.frame(draw);","window.workAudit.finish({page,t:s.t,status:s.status,clock,viewH,sceneTop,sceneBottom,layoutMap:s.map,night:s.night?{time:s.night.time,result:s.night.result,zoom:s.night.zoom}:null,localCats:s.cats.filter(c=>c.room===room&&!c.delay&&c.hp>0).length,canvas:[canvas.width,canvas.height],view:{mode:mapViews[page==='night'?'night':'def'].mode,z:mapViews[page==='night'?'night':'def'].z,height:mapViews[page==='night'?'night':'def'].height}});g.restore();env.frame(draw);")
subprocess.run(['node','--check','-'],input=s,text=True,capture_output=True,check=True)
qa=html.replace(parts['screen'],s,1).encode();meta['qaEntrySHA']=sha(qa)
URL='http://stage11-count-audit.invalid/play.html';chrome=root/'R49-browser-test/chrome-headless-shell-linux64/chrome-headless-shell'
HOOK=(d/'qa-natural/recovered-natural.py').read_text().split('HOOK=r"""',1)[1].split('"""',1)[0]
OBS=r"""(()=>{
 const audit=window.workAudit={counts:{},pending:{},views:[],frames:[],scope:null,inFrame:false,
  bump(k){const a=this.inFrame?this.counts:this.pending;a[k]=(a[k]||0)+1;},
  begin(){this.counts={...this.pending};this.pending={};this.views=[];this.inFrame=true;},
  finish(v){this.frames.push(JSON.parse(JSON.stringify({...v,counts:this.counts,views:this.views})));if(this.frames.length>180)this.frames.shift();this.inFrame=false;},
  take(){return this.frames.splice(0)}};
 const p=CanvasRenderingContext2D.prototype,I=p.drawImage,L=p.createLinearGradient;
 const main=g=>g.canvas===document.querySelector('canvas');
 p.drawImage=function(...a){if(main(this)&&audit.scope)audit.bump(audit.scope+'Image');return I.apply(this,a)};
 p.createLinearGradient=function(...a){if(main(this)&&audit.scope)audit.bump(audit.scope+'Gradient');return L.apply(this,a)};
})();"""
fixture=next(x['state'] for x in json.loads((d/'perf-stage5/bench/stable-fixtures.json').read_text())['fixtures'] if x['spec']['id']=='twelve')
def run(br,case):
 w,h=(390,844) if case=='defense' else (320,568);ctx=br.new_context(viewport={'width':w,'height':h},device_scale_factor=2,has_touch=True,is_mobile=True)
 init=HOOK+';'+OBS
 if case=='defense':init+=';localStorage.setItem("kitchen-room-v1",'+json.dumps(json.dumps(fixture,ensure_ascii=False))+');'
 ctx.add_init_script(init);ctx.route('**/*',lambda r:r.fulfill(status=200,content_type='text/html;charset=utf-8',body=qa) if r.request.url==URL else r.abort())
 p=ctx.new_page();err=[];p.on('pageerror',lambda e:err.append(str(e)));o={'case':case,'viewport':[w,h],'steps':[],'touches':0}
 try:
  if case=='night':
   cd=ctx.new_cdp_session(p);cd.send('Emulation.setSafeAreaInsetsOverride',{'insets':{'top':74,'right':12,'bottom':48,'left':12}})
  p.goto(URL,wait_until='domcontentloaded');p.wait_for_function('Object.values(assets).every(v=>v.naturalWidth)',timeout=25000)
  p.clock.install();p.clock.pause_at(p.evaluate('Date.now()/1000')+.2);p.clock.run_for(70)
  def frame():return p.evaluate('({labels:naturalFrame.labels,targets:naturalFrame.targets})')
  def click(label,ms=34,first=False):
   fr=frame();qs=[v for v in fr['labels'] if v['t']==label];assert qs,(label,[v['t'] for v in fr['labels']]);q=qs[0 if first else -1];x=q['x']+q['w']/2;y=q['y']-q['h']*.35
   ts=[r for r in fr['targets'] if r['x']<=x<r['x']+r['w'] and r['y']<=y<r['y']+r['h']];assert ts,(label,q)
   r=min(ts,key=lambda v:v['w']*v['h']);p.touchscreen.tap(r['x']+r['w']/2,r['y']+r['h']/2);o['touches']+=1;p.clock.run_for(ms)
  def take(tag):
   vs=p.evaluate('workAudit.take()');o['steps'].append({'tag':tag,'frames':vs});return vs
  take('title')
  if case=='defense':
   click('继续守厨房');p.clock.run_for(240);v=take('workshop rendered frames');assert any(x['page']=='workshop' for x in v)
   click('总图');p.clock.run_for(240);v=take('district initial focus and steady');assert any(x['page']=='district' for x in v)
   if any(v['t']=='全览' for v in frame()['labels']):click('全览')
   p.clock.run_for(180);take('district fit steady')
   click('聚焦');p.clock.run_for(160);take('explicit focus and steady')
  else:
   click('猫咪夜访');click('实时潜入');click('掘地猫',first=True);click('新手 · 1份');take('night picker before start')
   click('开始潜入');p.clock.run_for(240);vs=take('initial night and steady');assert any(v['page']=='night' for v in vs)
  o['trustedTouches']=p.evaluate('naturalTouches.filter(v=>v.trusted&&v.type==="touch").length');assert o['trustedTouches']==o['touches'] and not err
  o['pass']=True
 except Exception as e:o.update(pass_=False,error=str(e)[:1500],traceback=traceback.format_exc()[-2000:])
 finally:o['pageErrors']=err;ctx.close()
 return o
with A.log.open('x',encoding='utf8') as f:
 def emit(v):f.write(json.dumps(v,ensure_ascii=False)+'\n');f.flush();print({k:x for k,x in v.items() if k not in ('steps','assembly','traceback')},flush=True)
 emit({'kind':'metadata','assembly':meta,'method':'Exact Stage10 entry with numeric counters only, actual trusted touches, deterministic functional clock. Counters not timing, no performance claims or full render benchmark.'})
 with sync_playwright() as pw:
  br=pw.chromium.launch(executable_path=str(chrome),args=['--no-sandbox','--disable-gpu-shader-disk-cache','--disable-cache','--disk-cache-size=1','--media-cache-size=1'])
  try:
   for case in ('defense','night'):emit(run(br,case))
  finally:br.close()
