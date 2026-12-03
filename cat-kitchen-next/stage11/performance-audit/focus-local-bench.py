"""Bounded real-clock local focus search + input callback proxy only.
Same source A/A first, A/B/A only if preregistered local work worth testing.
No FPS, full-render timing or real-device claims, no media outputs."""
import argparse,hashlib,json,runpy,re,traceback,subprocess,statistics,time,os
from pathlib import Path
from playwright.sync_api import sync_playwright
P=argparse.ArgumentParser();P.add_argument('--log',required=True,type=Path);P.add_argument('--mode',choices=['aa','aba'],required=True);A=P.parse_args()
here=Path(__file__).resolve().parent;root=here.parents[2];d=root/'kitchen-next-20261203';stage=d/'restore-git-stage10-d6ddd4d'
html,meta,parts=runpy.run_path(str(stage/'assemble-stage10.py'))['build_sources'](root/'R50-restored-clean',d/'restore-git-ui-8f2ad82',stage,game=d/'restore-git-game-22c99c9',release=d/'restore-git-release-fbe67f5',ground=d/'restore-git-ground-d1f15f9',causal=d/'restore-git-causal-dfcf8d3',readability=d/'restore-git-readable-e263e12')
sha=lambda v:hashlib.sha256(v if isinstance(v,bytes) else v.encode()).hexdigest()
assert meta['screenSHA256']=='75e192607a29e953570ecad333a9190b51198891e5beb634abe1eada147fc897' and meta['entrySHA256']=='f45888803818722096dc8c1c2448a355921f687db8c328ce05803ea94dc62981'
assert meta['embeddedMediaChecked']==45 and meta['savedMedia'] is False
versions={'A':(html,parts['screen'],dict(meta))}
if A.mode=='aba':
 candidate=runpy.run_path(str(here/'r50-focus-cache.py'))['adapt_screen'](parts['screen'],(here/'focus-cache.js').read_text())
 h=html.replace(parts['screen'],candidate,1);versions['B']=(h,candidate,{**meta,'screenSHA256':sha(candidate),'entrySHA256':sha(h)})
data={};sources={}
for version,(h,s,m) in versions.items():
 # Probe start/end directly around the synchronous focus search. No per-pair
 # counter in timing: that would inflate the very work being measured.
 i=s.index('function focusView44(');indent=s[s.rfind('\n',0,i)+1:i];part=s[i:];beg=part.index('{',part.index(')')+1);close=re.search(r'\n'+re.escape(indent)+r'\}(?=\n|$)',part[beg:]);assert close;end=beg+close.start()+1+len(indent)
 pre="const auditStart=performance.now(),auditArgs={kind,top,bottom,anchor:{x:anchor.x,y:anchor.y,mx:anchor.mx||0},room,page};window.localFocus.search=false;try{"
 post="}finally{const auditView=mapViews[viewKey(kind)];window.localFocus.record({...auditArgs,ms:performance.now()-auditStart,search:window.localFocus.search,view:{mode:auditView.mode,z:auditView.z,cx:auditView.cx,cy:auditView.cy,height:auditView.height,manual:auditView.manual}});}"
 s=s[:i]+part[:beg+1]+pre+part[beg+1:end]+post+part[end:]
 a="const zs=[fit*1.25,fit*1.45";assert s.count(a)==1;s=s.replace(a,"window.localFocus.search=true;"+a,1)
 a="g.restore();env.frame(draw);";assert s.count(a)==1;s=s.replace(a,"window.localFocus.finish({page,t:s.t,status:s.status,room,mode:mapViews.def.mode,z:mapViews.def.z,cx:mapViews.def.cx,cy:mapViews.def.cy,height:mapViews.def.height,canvas:[canvas.width,canvas.height]});"+a,1)
 subprocess.run(['node','--check','-'],input=s,text=True,capture_output=True,check=True)
 qa=h.replace(versions[version][1],s,1).encode();m['qaEntrySHA']=sha(qa);data[version]=qa;sources[version]=m
fixture=next(x['pre'] for x in json.loads((d/'causal-vfx-stage8/production-flow/model-result.json').read_text())['results'] if x['spec']['id']=='economy')
URL='http://stage11-focus-local.invalid/play.html';chrome=root/'R49-browser-test/chrome-headless-shell-linux64/chrome-headless-shell'
HOOK=(d/'qa-natural/recovered-natural.py').read_text().split('HOOK=r"""',1)[1].split('"""',1)[0]
OBS=r"""(()=>{
 const q=window.localFocus={rows:[],responses:[],expected:null,search:false,record(v){this.rows.push(v)},arm(label,page,mode){this.expected={label,page,mode,stamp:null}},finish(v){this.last=v;const e=this.expected;if(e&&e.stamp!==null&&v.page===e.page&&(!e.mode||v.mode===e.mode)){this.responses.push({label:e.label,ms:performance.now()-e.stamp,actual:v});this.expected=null}}};
 document.addEventListener('pointerup',e=>{if(q.expected&&e.isTrusted&&e.pointerType==='touch')q.expected.stamp=performance.now()},true);
})();"""
def run(pw,version,idx):
 o={'version':version,'index':idx,'actions':[],'hostLoadBefore':os.getloadavg(),'browserProcessFresh':True}
 br=pw.chromium.launch(executable_path=str(chrome),args=['--no-sandbox','--disable-gpu-shader-disk-cache','--disable-cache','--disk-cache-size=1','--media-cache-size=1'])
 ctx=br.new_context(viewport={'width':390,'height':844},device_scale_factor=2,has_touch=True,is_mobile=True)
 ctx.add_init_script(HOOK+';'+OBS+';localStorage.setItem("kitchen-room-v1",'+json.dumps(json.dumps(fixture,ensure_ascii=False))+');')
 ctx.route('**/*',lambda r:r.fulfill(status=200,content_type='text/html;charset=utf-8',body=data[version]) if r.request.url==URL else r.abort())
 p=ctx.new_page();errors=[];p.on('pageerror',lambda e:errors.append(str(e)));touches=0
 try:
  p.goto(URL,wait_until='domcontentloaded');p.wait_for_function('Object.values(assets).every(v=>v.naturalWidth)&&localFocus.last',timeout=25000)
  o['chrome']=br.version;o['dpr']=p.evaluate('devicePixelRatio');o['css']=p.locator('canvas').bounding_box();o['assetsDimensionsReady']=True
  def click(label,page,mode=None):
   nonlocal touches
   p.wait_for_function('(t)=>naturalFrame.labels.some(v=>v.t===t)',arg=label,timeout=12000)
   fr=p.evaluate('({labels:naturalFrame.labels,targets:naturalFrame.targets})');q=[v for v in fr['labels'] if v['t']==label][-1];x=q['x']+q['w']/2;y=q['y']-q['h']*.35
   r=min([v for v in fr['targets'] if v['x']<=x<v['x']+v['w'] and v['y']<=y<v['y']+v['h']],key=lambda v:v['w']*v['h'])
   p.evaluate('x=>localFocus.arm(...x)',[label,page,mode])
   p.touchscreen.tap(r['x']+r['w']/2,r['y']+r['h']/2);touches+=1
   p.wait_for_function('localFocus.expected===null',timeout=12000)
   o['actions'].append(label)
  click('继续守厨房','workshop');click('总图','district','focus')
  for _ in range(2):click('全览','district','fit');click('聚焦','district','focus')
  o['rows']=p.evaluate('localFocus.rows');o['responses']=p.evaluate('localFocus.responses');o['touches']=touches;o['trusted']=p.evaluate('naturalTouches.filter(v=>v.trusted&&v.type==="touch").length');o['last']=p.evaluate('localFocus.last')
  assert touches==o['trusted']==6 and len(o['rows'])==3 and len(o['responses'])==6 and all(x['kind']=='def' and x['page']=='district' for x in o['rows']) and o['last']['status']=='live' and not errors
  assert all(x['view']==o['rows'][0]['view'] and x['anchor']==o['rows'][0]['anchor'] and x['room']==o['rows'][0]['room'] for x in o['rows'])
  assert o['last']['canvas']==[780,1688] and o['dpr']==2
  o['pass']=True
 except Exception as e:o.update(pass_=False,error=str(e)[:1200],traceback=traceback.format_exc()[-2200:])
 try:
  o.setdefault('rows',p.evaluate('localFocus.rows'));o.setdefault('responses',p.evaluate('localFocus.responses'))
 except:pass
 finally:o['pageErrors']=errors;ctx.close();br.close();o['hostLoadAfter']=os.getloadavg()
 return o
order=['A','A'] if A.mode=='aa' else ['A','B','A']
with A.log.open('x',encoding='utf8') as f:
 def emit(x):f.write(json.dumps(x,ensure_ascii=False)+'\n');f.flush();print({k:v for k,v in x.items() if k not in ('source','responses','traceback')},flush=True)
 emit({'kind':'metadata','order':order,'source':sources,'protocol':'Real clock single explicit local focus operation, fresh chromium process each, two fit/refocus repeats; not full render FPS. Count-only separate exact audit shows8456 candidate pairs per search. Gate AA median repeated local cost >=5ms before any B; B actual search eliminated each repeated toggle, local time vs bracket and observed AA absolute difference; actual camera exact and no input proxy degradation. No timing instrumentation inside search loop.'})
 with sync_playwright() as pw:
  for i,version in enumerate(order):
   emit(run(pw,version,i));time.sleep(.75)
