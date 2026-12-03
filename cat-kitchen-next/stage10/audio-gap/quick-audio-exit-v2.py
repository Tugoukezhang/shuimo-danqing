"""Stage9 quick-night audio boundary actual H5. No media output or source copy.
Real trusted touchscreen, original HTMLMediaElement methods, numeric call
evidence and exact legal raw saved state only; no human hearing claim."""
from pathlib import Path
import argparse,hashlib,json,runpy,traceback,re
from playwright.sync_api import sync_playwright
P=argparse.ArgumentParser();P.add_argument('--log',type=Path,required=True);P.add_argument('--width',type=int,choices=[320,390]);P.add_argument('--candidate',action='store_true');P.add_argument('--stage10',type=Path);P.add_argument('--screen-sha');P.add_argument('--entry-sha');a=P.parse_args()
D=Path(__file__).resolve().parent;N=D.parents[1];ROOT=N.parent;B=ROOT/'R50-restored-clean';C=N/'restore-git-ui-8f2ad82';G=N/'restore-git-game-22c99c9';R=N/'restore-git-release-fbe67f5';T=N/'restore-git-ground-d1f15f9';V=N/'restore-git-causal-dfcf8d3';S=N/'restore-git-readable-e263e12'
sha=lambda s:hashlib.sha256(s if isinstance(s,bytes) else s.encode()).hexdigest()
BASE={'screenSHA256':'3b47a2870a8de858092d2f02fe522ee06d57e7b4e13fa7f810c8d3b4024e22e0','entrySHA256':'3e6bc7f5fd9e1d506bf01c52732f0ac252c4bc0f7fd995a2c71192458350770a','rulesSHA256':'8e91bde3ddbf76029493b14f2ae2b2e43501c01295b762400313e3a6fe25a941','hostSHA256':'4fce83a029913d0f824338d9fc5f769b606e49121b5670a50560d56d1aea41b2','nativeSHA256':'ed54f25576af07ec35a46275db41c72c14101bba7efe4b987411aaa5c14e7fa9'}
if a.stage10:
 html,m,parts=runpy.run_path(str(a.stage10/'assemble-stage10.py'))['build_sources'](B,C,a.stage10,game=G,release=R,ground=T,causal=V,readability=S)
 assert a.screen_sha==m['screenSHA256'] and a.entry_sha==m['entrySHA256']
 assert all(m[k]==BASE[k] for k in ('rulesSHA256','hostSHA256','nativeSHA256'))
else:
 html,m,parts=runpy.run_path(str(S/'assemble-readability.py'))['build_sources'](B,C,S,game=G,release=R,ground=T,causal=V)
 assert all(m[k]==v for k,v in BASE.items()),m
 if a.candidate:
  src=runpy.run_path(str(D/'quick-exit-adapter.py'))['adapt_screen'](parts['screen'],(D/'quick-exit.json').read_text())
  html=html.replace(parts['screen'],src,1);m={**m,'screenSHA256':sha(src),'entrySHA256':sha(html),'entryBytes':len(html.encode())}
 assert sha(html)==m['entrySHA256'] and m['embeddedMediaChecked']==45
HOOK=(N/'qa-natural/recovered-natural.py').read_text().split('HOOK=r"""',1)[1].split('"""',1)[0]
AUDIO=r"""(()=>{const M=HTMLMediaElement.prototype,p=M.play,q=M.pause,events=[];
 const name=v=>typeof cues!=='undefined'?Object.keys(cues).find(k=>cues[k]===v)||'other':'unknown';
 const state=v=>({name:name(v),time:v.currentTime,paused:v.paused,ended:v.ended,duration:Number.isFinite(v.duration)?v.duration:null,ready:v.readyState});
 const list=()=>typeof cues!=='undefined'?Object.values(cues).filter(Boolean).map(state):[];
 const record=(type,v,more={})=>events.push({type,...state(v),...more});
 M.play=function(...args){record('play',this);let z;try{z=p.apply(this,args)}catch(e){record('throw',this,{error:e.name});throw e}if(z&&typeof z.then==='function')z.then(()=>record('resolved',this),e=>record('rejected',this,{error:e.name}));return z};
 M.pause=function(...args){record('pause-before',this);const z=q.apply(this,args);record('pause-after',this);return z};
 window.quickAudioObserve=()=>({events:events.slice(),cues:list()});
 document.addEventListener('pointerup',e=>events.push({type:'pointerup',trusted:e.isTrusted,pointerType:e.pointerType,cues:list()}),false);
})()"""
url='http://stage10-quick-audio.invalid/play.html';chrome=ROOT/'R49-browser-test/chrome-headless-shell-linux64/chrome-headless-shell'
def run(br,w,h):
 ctx=br.new_context(viewport={'width':w,'height':h},device_scale_factor=2,has_touch=True)
 ctx.add_init_script(HOOK+';'+AUDIO);ctx.route('**/*',lambda r:r.fulfill(status=200,content_type='text/html;charset=utf-8',body=html) if r.request.url==url else r.abort())
 p=ctx.new_page();errors=[];p.on('pageerror',lambda e:errors.append(str(e)))
 o={'viewport':[w,h],'freshNoInjection':True,'steps':[],'touches':0,'trusted':0,'segments':[],'passed':False}
 try:
  def raw():return p.evaluate("localStorage.getItem('kitchen-room-v1')")
  def state():return json.loads(raw()) if raw() else None
  def media():return p.evaluate('quickAudioObserve()')
  def frame():return p.evaluate('({labels:naturalFrame.labels,targets:naturalFrame.targets})')
  def names():return [x['t'] for x in frame()['labels']]
  def boot(reload=False):
   if reload:
    o['trusted']+=p.evaluate('naturalTouches.filter(v=>v.trusted&&v.type==="touch").length')
    p.reload(wait_until='domcontentloaded')
   else:p.goto(url,wait_until='domcontentloaded')
   p.wait_for_function('Object.values(assets).every(v=>v.naturalWidth)',timeout=25000)
   p.clock.install();p.clock.pause_at(p.evaluate('Date.now()/1000')+.2);p.clock.run_for(70)
  def rect(label,first=False):
   f=frame();ls=[x for x in f['labels'] if x['t']==label];assert ls,('missing label',label,names())
   x=ls[0 if first else -1];cx=x['x']+x['w']/2;cy=x['y']-x['h']*.35
   ts=[r for r in f['targets'] if r['x']<=cx<r['x']+r['w'] and r['y']<=cy<r['y']+r['h']]
   assert ts,('missing actual target',label,x,f['targets'])
   return min(ts,key=lambda r:r['w']*r['h'])
  def click(label,ms=35,first=False):
   q=rect(label,first);p.touchscreen.tap(q['x']+q['w']/2,q['y']+q['h']/2);o['touches']+=1
   if ms:p.clock.run_for(ms)
  def count(v,typ):return sum(e['type']==typ for e in v['events'])
  def step(tag):
   s=state();v=media();o['steps'].append({'tag':tag,'rawSHA':sha(raw()) if raw() else None,'raid':s.get('raid')if s else None,'record':s.get('record')if s else None,'events':v['events'],'cues':v['cues'],'labels':names()});return v
  def hub():
   click('猫咪夜访');click('十二回合')
  def cue_then_exit(label):
   pre=media();s=state();click(label,16);mid=step('legal action '+label)
   assert state()['raid']['t']==s['raid']['t']+1 and count(mid,'play')>count(pre,'play')
   afterAction=raw();click('保存并返回',18);after=step('actual immediate title exit')
   assert raw()==afterAction and '猫咪夜访' in names()
   delta=after['events'][len(mid['events']):];up=next((e for e in reversed(delta) if e['type']=='pointerup'),None)
   assert up and up['trusted'] and up['pointerType']=='touch'
   o['segments'].append({'action':label,'cueNames':[e['name'] for e in mid['events'][len(pre['events']):] if e['type']=='play'],
    'stopDelta':count(after,'pause-after')-count(mid,'pause-after'),'exitUP':up,'sameRaw':True,'preExitCues':mid['cues']})
   return after
  boot();assert raw() is None
  # Title fresh record default; if muted, legal visible toggle.
  if '关' in names():click('关')
  hub();click('长舌猫',first=True);click('开始夜访');assert state()['raid']['t']==0 and not state()['record'].get('muted',False)
  step('fresh legal quick night');after=cue_then_exit('隔门取食');saved=raw();before=count(after,'play')
  hub();assert raw()==saved and count(media(),'play')==before
  # New legal action after re-entry: hide cue, not replay.
  cue_then_exit('贴墙躲藏');saved=raw();before=count(media(),'play')
  boot(True);assert raw()==saved and count(media(),'play')==0
  hub();assert raw()==saved and count(media(),'play')==0
  # New legal action post reload starts exactly one new cue; not replay.
  tick_before=state()['raid']['t'];cue_then_exit('贴墙躲藏');assert state()['raid']['t']==tick_before+1
  o['trusted']+=p.evaluate('naturalTouches.filter(v=>v.trusted&&v.type==="touch").length')
  assert o['trusted']==o['touches'] and not errors
  o['stopOnEachExit']=all(v['stopDelta']>0 and all(c['paused'] and c['time']==0 for c in v['exitUP']['cues']) for v in o['segments'])
  o['passed']=True
  if a.candidate or a.stage10:assert o['stopOnEachExit']
 except Exception as e:
  o.update(passed=False,error=str(e)[:1900],trace=traceback.format_exc()[-2000:])
  try:o['lastLabels']=names();o['lastState']=state();o['lastMedia']=media()
  except Exception:pass
 finally:o['pageErrors']=errors;ctx.close()
 return o
with a.log.open('x',encoding='utf-8') as f,sync_playwright() as pw:
 def emit(v):
  f.write(json.dumps(v,ensure_ascii=False)+'\n');f.flush()
  print(json.dumps({k:x for k,x in v.items() if k not in ['steps','lastMedia','lastState','trace','segments']},ensure_ascii=False)[:1800],flush=True)
 emit({'kind':'source','lock':BASE,'actualScreen':m['screenSHA256'],'actualEntry':m['entrySHA256'],'candidate':a.candidate,'method':'Trusted actual quick night touches, real HTMLMediaElement APIs, no media/pixel output.'})
 br=pw.chromium.launch(executable_path=str(chrome),args=['--no-sandbox','--disable-gpu-shader-disk-cache','--disable-cache','--disk-cache-size=1'])
 try:
  for w,h in [(320,568),(390,844)]:
   if a.width in (None,w):emit(run(br,w,h))
 finally:br.close()
