"""One native legal six-cat protection-status linkage check. Original
Stage7 lawful save (current marker) from previous actual C1 verification;
same real title/gate/manual-shield/focus/fit UI. Text geometry only."""
from pathlib import Path
import runpy,json,hashlib,subprocess,re,traceback
from playwright.sync_api import sync_playwright
D=Path(__file__).resolve().parent;N=D.parents[1];ROOT=N.parent;B=ROOT/'R50-restored-clean';C=N/'restore-git-ui-8f2ad82';G=N/'restore-git-game-22c99c9';U=N/'restore-git-release-fbe67f5';T=N/'restore-git-ground-d1f15f9';S=N/'restore-git-causal-dfcf8d3';ST=N/'readability-stage9'
sha=lambda v:hashlib.sha256(v if isinstance(v,bytes) else v.encode()).hexdigest()
h,m,p=runpy.run_path(str(ST/'assemble-readability.py'))['build_sources'](B,C,ST,game=G,release=U,ground=T,causal=S)
base='d9c775b12b4e57b3de5ffa2b40abc6f16f33ad0fc03cd94c57d466060054e87a';locked='3b47a2870a8de858092d2f02fe522ee06d57e7b4e13fa7f810c8d3b4024e22e0';entry='3e6bc7f5fd9e1d506bf01c52732f0ac252c4bc0f7fd995a2c71192458350770a'
old=p['screen']
if sha(old)==base:src=runpy.run_path(str(D/'protection-status-link.py'))['adapt_screen'](old,(D/'protection-status.json').read_text(),base);h=h.replace(old,src,1)
else:src=old
assert sha(src)==locked and sha(h)==entry and m['rulesSHA256']=='8e91bde3ddbf76029493b14f2ae2b2e43501c01295b762400313e3a6fe25a941'
probe=src
def edit(a,b):
 global probe
 assert probe.count(a)==1,a[:100];probe=probe.replace(a,b,1)
mark="fitText(x2+4,b-(protectedStatus?4:3),status,w2-8,protectedStatus?10:12,'#f1e3c3',650);"
edit(mark,"qaP.statusScope={name,status,protectedStatus,box:[x2,b-15,w2,15]};"+mark+"qaP.statusScope=null;")
edit('KitchenProtectionState.paint(g,v,panel);',"qaP.protection.push({room:i,rows:v.rows,rect:v.rect});KitchenProtectionState.paint(g,v,panel);")
edit('KitchenProtectionState.paintInline(g,fallback);',"qaP.protection.push({room:i,inline:fallback});KitchenProtectionState.paintInline(g,fallback);")
edit('const centers=r.floor.map(c=>project(world.cell(c))),cook=project(world.chef),gate=project(world.gate);','const centers=r.floor.map(c=>project(world.cell(c))),cook=project(world.chef),gate=project(world.gate);qaP.gate=gate;')
edit("g.restore();env.frame(draw);","qaP.ui={page,room,t:s.t,status:s.status,state:JSON.stringify(s),targets:buttons.map(b=>({x:b.x,y:b.y,w:b.w,h:b.h})),own:{shield:s.rooms[room].shield,barrier:s.rooms[room].barrier,ready:s.rooms[room].valveReady,hp:s.rooms[room].hp,door:s.rooms[room].door,food:s.rooms[room].food}};g.restore();env.frame(draw);")
subprocess.run(['node','--check'],input=probe,text=True,capture_output=True,check=True);h=h.replace(src,probe,1)
HOOK=r"""(()=>{const p=CanvasRenderingContext2D.prototype,fr=p.fillRect,ft=p.fillText;let q=window.qaP={texts:[],protection:[],statusScope:null};window.qaTouch=[];
const main=g=>g.canvas===document.querySelector('canvas'),pos=(g,x,y)=>{const m=g.getTransform(),k=360/g.canvas.width;return [(m.a*x+m.c*y+m.e)*k,(m.b*x+m.d*y+m.f)*k]};
p.fillRect=function(x,y,w,h){if(main(this)&&x===0&&y===0&&w===this.canvas.width&&h===this.canvas.height){q.texts=[];q.protection=[];q.statusScope=null;}return fr.call(this,x,y,w,h)};
p.fillText=function(t,x,y,...a){if(main(this)){const v=pos(this,x,y),m=this.getTransform(),w=Math.min(this.measureText(t).width,a[0]??Infinity)*Math.abs(m.a)*360/this.canvas.width,l=v[0]-(this.textAlign==='center'?w/2:['end','right'].includes(this.textAlign)?w:0);q.texts.push({t:String(t),x:l+w/2,left:l,y:v[1],w,font:this.font,scope:q.statusScope});}return ft.call(this,t,x,y,...a)};
document.addEventListener('pointerup',e=>qaTouch.push({trusted:e.isTrusted,type:e.pointerType}),true);
})();"""
F=N/'causal-vfx-stage8/shield-state/shield-fixtures-current.json';f=next(v for v in json.loads(F.read_text())['fixtures'] if v['spec']['id']=='six-map0');state=json.dumps(f['state'],ensure_ascii=False,separators=(',',':'));URL='http://stage9-protection-link.invalid/play.html';chrome=ROOT/'R49-browser-test/chrome-headless-shell-linux64/chrome-headless-shell'
o={'screen':locked,'entry':entry,'rules':m['rulesSHA256'],'probe':sha(probe+HOOK),'fixtureSHA':sha(state),'fixture':f['spec'],'samples':[],'actions':[],'errors':[],'pass':False}
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=str(chrome),args=['--no-sandbox','--disable-dev-shm-usage'])
 p=b.new_page(viewport={'width':320,'height':568},device_scale_factor=2,has_touch=True)
 p.route('**/*',lambda rr:rr.fulfill(status=200,content_type='text/html;charset=utf-8',body=h) if rr.request.url==URL else rr.abort());p.add_init_script("if(localStorage.getItem('kitchen-room-v1')===null)localStorage.setItem('kitchen-room-v1',"+json.dumps(state)+");"+HOOK);p.on('pageerror',lambda e:o['errors'].append(str(e)))
 try:
  p.goto(URL,wait_until='load');p.wait_for_function('Object.values(assets).every(a=>a.naturalWidth)');p.clock.install();p.clock.pause_at(p.evaluate('Date.now()/1000')+.2);p.clock.run_for(60)
  bx=p.locator('canvas').bounding_box();sc=bx['width']/360
  get=lambda:p.evaluate('qaP')
  def tap(x,y,name):
   p.touchscreen.tap(bx['x']+x*sc,bx['y']+y*sc);o['actions'].append({'label':name,'xy':[x,y]});p.clock.run_for(32)
  def label(t):
   q=[v for v in get()['texts'] if v['t']==t];assert q,(t,[v['t'] for v in get()['texts']]);v=q[-1];tap(v['x'],v['y']-4,t)
  def snap(tag):
   z=get();raw=z['ui'].pop('state');z['stateSHA']=sha(raw);z['tag']=tag;z['texts']=[v for v in z['texts'] if v.get('scope') or '盾' in v['t'] or '缓冲' in v['t'] or '阀' in v['t']];o['samples'].append(z);return z
  label('继续守厨房');v=snap('actual initial');assert v['ui']['own']['shield']==0
  gate=v['gate'];tap(gate['x'],gate['y'],'actual gate')
  q=[v['t'] for v in get()['texts'] if re.fullmatch(r'护盾 \d+',v['t'])];assert q;label(q[-1]);v=snap('actual manual shield');assert v['ui']['own']['shield']==5
  label('总图');v=snap('district focus');assert v['ui']['page']=='district'
  if any(t['t']=='全览' for t in get()['texts']):label('全览')
  v=snap('district fit')
  assert v['ui']['t']==f['spec']['t'] and v['ui']['own']['shield']==5
  status=[x for x in v['texts'] if x['scope']];own=[x for x in status if x['scope']['name'].startswith('我 ·')];assert len(own)==1 and own[0]['scope']['protectedStatus'] and '10px' in own[0]['font'],status
  others=[x for x in status if not x['scope']['name'].startswith('我 ·')];assert any(not x['scope']['protectedStatus'] and '12px' in x['font'] for x in others),others
  tokens=[a for x in v['protection'] for a in (x.get('inline') or [r for row in x.get('rows',[]) for r in row])];assert any(x['kind']=='shield' for x in tokens)
  o['trusted']=p.evaluate('qaTouch');assert all(e['trusted'] and e['type']=='touch' for e in o['trusted']);o['pass']=not o['errors']
 except Exception as e:o.update(error=str(e)[:1000],trace=traceback.format_exc()[-1400:])
 finally:p.close();b.close()
log=D/'protection-status-native.json';log.open('x').write(json.dumps(o,ensure_ascii=False,separators=(',',':')));print(o['pass'],o.get('error',''),flush=True)
