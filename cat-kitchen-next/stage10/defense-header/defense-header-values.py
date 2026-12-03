"""Real CDP mobile safe insets, exact assembled game in memory.
Observes final actual target list, native trusted touches & camera state;
functional virtual time only, no screenshot/media output or user save changes."""
import argparse,hashlib,json,runpy,traceback
from pathlib import Path
from playwright.sync_api import sync_playwright
P=argparse.ArgumentParser();P.add_argument('--log',required=True,type=Path);P.add_argument('--width',type=int,choices=[320,390]);P.add_argument('--inset',choices=['zero','extreme']);P.add_argument('--skip-severe320',action='store_true');A=P.parse_args()
here=Path(__file__).resolve().parent;root=here.parents[2];d=root/'kitchen-next-20261203';stage=d/'restore-git-readable-e263e12'
original,meta,parts=runpy.run_path(str(stage/'assemble-readability.py'))['build_sources'](root/'R50-restored-clean',d/'restore-git-ui-8f2ad82',stage,game=d/'restore-git-game-22c99c9',release=d/'restore-git-release-fbe67f5',ground=d/'restore-git-ground-d1f15f9',causal=d/'restore-git-causal-dfcf8d3')
sha=lambda v:hashlib.sha256(v if isinstance(v,bytes) else v.encode()).hexdigest()
assert meta['entrySHA256']=='3e6bc7f5fd9e1d506bf01c52732f0ac252c4bc0f7fd995a2c71192458350770a'
assert sha(parts['screen'])=='3b47a2870a8de858092d2f02fe522ee06d57e7b4e13fa7f810c8d3b4024e22e0'
assert meta['embeddedMediaChecked']==45 and meta['savedMedia'] is False
source=(here/'defense-header.js').read_text();new=runpy.run_path(str(here/'r50-defense-header.py'))['adapt_screen'](parts['screen'],source)
candidate=original.replace(parts['screen'],new,1);candMeta={**meta,'screenSHA256':sha(new),'entrySHA256':sha(candidate),'entryBytes':len(candidate.encode())}
model=json.loads((d/'causal-vfx-stage8/production-flow/model-result.json').read_text());fix=next(r['pre'] for r in model['results'] if r['spec']['id']=='economy')
# Legitimate historical optional marker absence; no fabricated actor/HP/food.
fix.pop('freezeRuleVersion',None)
# Deliberately controlled schema-valid display stress, not a naturally
# earned wallet/inventory/HP or a gameplay/financial assertion.
r=fix['rooms'][fix['player']];r['food']=12345;r['door']=24;r['hp']=18
r['slots']=[{'type':'power','level':3},{'type':'power','level':3}]+[{'type':'ice','level':4} for _ in range(4)]+[None]*(len(r['slots'])-6)
probe="g.restore();env.frame(draw);\n }"
observer="window.safeControlQA.capture(g,{page,room,viewH,sceneTop,sceneBottom,pageOffset,scenePaused,lobbyMenu,drawer:sceneDrawer?.kind??null,clock,view:mapViews[viewKey('def')],buttons});"
entries={}
for mode,h,scr,info in [('base',original,parts['screen'],meta),('candidate',candidate,new,candMeta)]:
 assert scr.count(probe)==1;obs=scr.replace(probe,observer+probe,1);data=h.replace(scr,obs,1).encode();info['qaEntrySHA256']=sha(data);entries[mode]=data
URL='http://defense-header-values.invalid/play.html';chrome=root/'R49-browser-test/chrome-headless-shell-linux64/chrome-headless-shell'
HOOK=(d/'qa-natural/recovered-natural.py').read_text().split('HOOK=r"""',1)[1].split('"""',1)[0]
HOOK=HOOK.replace('t:String(t),...rect','t:String(t),ink:String(this.fillStyle),...rect')
OBS=r"""window.safeControlQA={capture(g,q){
 const c=g.canvas,b=c.getBoundingClientRect(),m=g.getTransform(),kx=b.width/c.width,ky=b.height/c.height,project=(x,y)=>({x:b.x+(m.a*x+m.c*y+m.e)*kx,y:b.y+(m.b*x+m.d*y+m.f)*ky});
 const o=project(0,0),unit=project(1,1),sx=unit.x-o.x,sy=unit.y-o.y,v=q.view||{};
 this.last={page:q.page,room:q.room,viewH:q.viewH,sceneTop:q.sceneTop,sceneBottom:q.sceneBottom,pageOffset:q.pageOffset,scenePaused:q.scenePaused,lobbyMenu:q.lobbyMenu,drawer:q.drawer,clock:q.clock,
  view:{mode:v.mode,z:v.z,cx:v.cx,cy:v.cy,manual:v.manual,height:v.height},
  canvas:{x:b.x,y:b.y,w:b.width,h:b.height,backing:[c.width,c.height]},origin:o,scale:[sx,sy],
  targets:q.buttons.map((a,i)=>({...project(a.x,a.y),w:a.w*sx,h:a.h*sy,lx:a.x,ly:a.y,lw:a.w,lh:a.h,custom:typeof a.hit==='function',fnSource:Function.prototype.toString.call(a.fn),i})),
  labels:naturalFrame.labels.slice()};
}};"""
MEASURE=r"""()=>{let d=document.querySelector('#safe-probe');if(!d){d=document.createElement('div');d.id='safe-probe';d.style.cssText='position:fixed;visibility:hidden;pointer-events:none;padding:env(safe-area-inset-top,0px) env(safe-area-inset-right,0px) env(safe-area-inset-bottom,0px) env(safe-area-inset-left,0px)';document.body.appendChild(d)}const s=getComputedStyle(d);return {env:[s.paddingTop,s.paddingRight,s.paddingBottom,s.paddingLeft].map(parseFloat),viewport:[innerWidth,innerHeight],dpr:devicePixelRatio,visual:[visualViewport.width,visualViewport.height],meta:document.querySelector('meta[name=viewport]').content};}"""
def run(br,mode):
 ctx=br.new_context(viewport={'width':320,'height':568},device_scale_factor=2,has_touch=True,is_mobile=True)
 ctx.add_init_script(HOOK+';'+OBS+';localStorage.setItem("kitchen-room-v1",'+json.dumps(json.dumps(fix,ensure_ascii=False))+');')
 ctx.route('**/*',lambda r:r.fulfill(status=200,content_type='text/html;charset=utf-8',body=entries[mode]) if r.request.url==URL else r.abort())
 p=ctx.new_page();cdp=ctx.new_cdp_session(p);errors=[];p.on('pageerror',lambda e:errors.append(str(e)));o={'mode':mode,'controlledDisplayOnly':True}
 try:
  cdp.send('Emulation.setSafeAreaInsetsOverride',{'insets':{'top':74,'right':12,'bottom':48,'left':12}})
  p.goto(URL,wait_until='domcontentloaded');p.wait_for_function('Object.values(assets).every(v=>v.naturalWidth)',timeout=25000)
  p.clock.install();p.clock.pause_at(p.evaluate('Date.now()/1000')+.2);p.clock.run_for(70)
  def last():return p.evaluate('safeControlQA.last')
  q=last();v=next(v for v in q['labels'] if v['t']=='继续守厨房');x=v['x']+v['w']/2;y=v['y']-v['h']*.35
  r=min([r for r in q['targets'] if r['x']<=x<r['x']+r['w'] and r['y']<=y<r['y']+r['h']],key=lambda r:r['w']*r['h']);p.touchscreen.tap(r['x']+r['w']/2,r['y']+r['h']/2);p.clock.run_for(18)
  q=last();assert q['page']=='workshop'
  raw=p.evaluate("localStorage.getItem('kitchen-room-v1')");state=json.loads(raw);r=state['rooms'][state['player']]
  supply=p.evaluate('(r)=>Rules.energy(r)',r);assert r['food']==12345 and supply=={'made':13,'need':16,'ice':13}
  vs=[v for v in q['labels'] if (v['y']-q['origin']['y'])/q['scale'][1]<=q['sceneTop']]
  labels={v['t']:v for v in vs}
  assert set(['12345','13/16','24/90','18/65','铜壶工坊','101秒'])<=set(labels)
  o.update(labels=labels,footer=[v for v in q['labels'] if (v['y']-q['origin']['y'])/q['scale'][1]>=q['sceneBottom']],frame=q,stateSHA=sha(raw),supply=supply,trusted=p.evaluate('naturalTouches.filter(v=>v.trusted&&v.type==="touch").length'),pass_=not errors)
  assert o['trusted']==1 and not errors
 except Exception as e:o.update(pass_=False,error=str(e)[:1500],traceback=traceback.format_exc()[-2000:])
 finally:o['pageErrors']=errors;ctx.close()
 return o
with A.log.open('x',encoding='utf8') as f:
 def emit(v):f.write(json.dumps(v,ensure_ascii=False)+'\n');f.flush()
 emit({'kind':'metadata','baseline':meta,'candidate':candMeta,'method':'Explicit controlled schema-valid display stress only (not naturally acquired), actual game renderer on two fresh contexts, one trusted continue each.'})
 with sync_playwright() as pw:
  br=pw.chromium.launch(executable_path=str(chrome),args=['--no-sandbox','--disable-gpu-shader-disk-cache','--disable-cache','--disk-cache-size=1','--media-cache-size=1'])
  try:b=run(br,'base');c=run(br,'candidate');emit(b);emit(c)
  finally:br.close()
 if b.get('pass_') and c.get('pass_'):
  a=b['labels'];z=c['labels'];same=set(a)==set(z);shrunk=[t for t in a.keys()&z.keys() if z[t]['h']<a[t]['h']-.005 or z[t]['w']<a[t]['w']-.005];ink=[t for t in a.keys()&z.keys() if a[t].get('ink')!=z[t].get('ink')];q={'kind':'pair','pass':same and not shrunk and not ink and b['stateSHA']==c['stateSHA'] and b['footer']==c['footer'],'sameLabels':same,'shrunk':shrunk,'inkChanges':ink,'sameRaw':b['stateSHA']==c['stateSHA'],'actualValues':{t:[a[t]['w'],a[t]['h'],z[t]['w'],z[t]['h'],a[t].get('ink'),z[t].get('ink')] for t in ('12345','13/16','24/90','18/65','铜壶工坊','101秒')}}
 else:q={'kind':'pair','pass':False,'base':b.get('error'),'candidate':c.get('error')}
 emit(q);print(json.dumps(q,ensure_ascii=False),flush=True)
