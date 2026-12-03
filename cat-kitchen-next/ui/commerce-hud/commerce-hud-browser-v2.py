"""Native exact restored combat H5 commerce/HUD audit. Numeric-only observation.
No screenshots, pixels, asset exports, or complete entry persistence.
"""
from pathlib import Path
import argparse,hashlib,json,runpy,re,subprocess,traceback
from datetime import datetime,timezone,timedelta
from playwright.sync_api import sync_playwright
P=argparse.ArgumentParser();P.add_argument('--candidate',action='store_true');P.add_argument('--log',required=True,type=Path);P.add_argument('--width',type=int,choices=(320,390));P.add_argument('--case',choices=('commerce','guide','danger','slots'));A=P.parse_args()
D=Path(__file__).resolve().parent;ROOT=D.parents[2];B=ROOT/'R50-restored-clean';C=ROOT/'kitchen-next-20261203/restore-git-combat-6a07'
sha=lambda x:hashlib.sha256(x.encode() if isinstance(x,str) else x).hexdigest()
html,meta=runpy.run_path(str(C/'combat/assemble-combat.py'))['build'](B,C,C/'combat')
assert meta['screenSHA256']=='864898d9a67344ad5076b1e00cccc057f96ee8ab43857efb9d82c8ac572d68d7'
assert meta['rulesSHA256']=='a93153ecd1dfaeeec048f2a91d7c8b82a37f535b30387216c59dfeacb74f3ff5'
assert meta['entrySHA256']=='e96770c19638a7d6ee7db4ce0133747be3a6ef41747c672c18b5e53a3c3441a0'
parts=re.findall(r'<script(?:\s[^>]*)?>(.*?)</script>',html,re.S);old=parts[2];assert sha(old)==meta['screenSHA256'] and sha(parts[1])==meta['rulesSHA256']
src=runpy.run_path(str(D/'r50-commerce-hud-bridge.py'))['adapt_screen'](old,(D/'commerce-hud.js').read_text()) if A.candidate else old
entry=sha(html.replace(old,src,1));probe=src
def sub(a,b):
 global probe
 assert probe.count(a)==1,a
 probe=probe.replace(a,b,1)
mark='const rect=sceneContextRect(d,height),y=rect.y,end=y+rect.h;'
sub(mark,mark+"""qaFrame.drawer={kind:d.kind,room:d.room,slot:d.slot,quoteType:d.quoteType||null,group:groupName,shelf,showGroups,rect};""")
mark='g.restore();env.frame(draw);'
sub(mark,"qaFrame.page=page;qaFrame.offset=pageOffset;qaFrame.top=sceneTop;qaFrame.bottom=sceneBottom;qaFrame.room=room;qaFrame.targets=buttons.map(b=>({x:b.x,y:b.y+pageOffset,w:b.w,h:b.h,custom:!!b.hit}));qaFrame.rule=JSON.stringify(s);"+mark)
html=html.replace(old,probe,1).encode()
HOOK=r"""(()=>{
 const C=CanvasRenderingContext2D.prototype,fr=C.fillRect,ft=C.fillText,sr=C.strokeRect;
 window.qaFrame={id:0,labels:[],warnings:[]};window.qaTouch=[];
 const main=g=>g.canvas===document.querySelector('canvas');
 C.fillRect=function(x,y,w,h){if(main(this)&&x===0&&y===0&&w===this.canvas.width&&h===this.canvas.height)qaFrame={id:qaFrame.id+1,labels:[],warnings:[]};return fr.call(this,x,y,w,h)};
 C.fillText=function(t,x,y,...a){if(main(this)){const m=this.getTransform(),k=360/this.canvas.width,tm=this.measureText(t),raw=tm.width,n=Math.min(raw,a[0]??Infinity),cx=x+(this.textAlign==='center'?0:['end','right'].includes(this.textAlign)?-n/2:n/2),left=(m.a*cx+m.c*y+m.e)*k-n*Math.abs(m.a)*k/2,top=(m.b*cx+m.d*y+m.f)*k-(tm.actualBoundingBoxAscent||0)*Math.abs(m.d)*k;qaFrame.labels.push({t:String(t),x:left+n*Math.abs(m.a)*k/2,y:(m.b*cx+m.d*y+m.f)*k,left,top,w:n*Math.abs(m.a)*k,h:((tm.actualBoundingBoxAscent||0)+(tm.actualBoundingBoxDescent||0))*Math.abs(m.d)*k,rawW:raw*Math.abs(m.a)*k,font:parseFloat((this.font.match(/\d+(?:\.\d+)?px/)||['0'])[0]),compression:raw>n+1,color:this.fillStyle});}return ft.call(this,t,x,y,...a)};
 C.strokeRect=function(x,y,w,h){if(main(this)&&this.strokeStyle==='#e9b18c')qaFrame.warnings.push({x,y,w,h,color:this.strokeStyle,lineWidth:this.lineWidth});return sr.call(this,x,y,w,h)};
 document.addEventListener('pointerup',e=>qaTouch.push({trusted:e.isTrusted,kind:e.pointerType}),true);
})();"""
# Real exact Rules-generated battle fixture, not manually modified HP/door/food.
# Only world metadata/UI seat fields match the actual screen seat transition.
fixture_js=parts[0]+'\n'+parts[1]+"""\nlet t=Rules.create(0,false,{wins:0,rounds:0,firstGuide:'skipped'});Rules.trailCalibrate(t,'novice');Rules.seat(t,3);t.rooms.forEach((r,j)=>{r.worldRoom=j;r.worldMap=0;r.layoutVersion=2});t.sceneUIVersion=42;t.workshop=true;let trace=[];while(t.status==='live'&&t.rooms[3].hp>=25){Rules.second(t);if(t.t>=36)trace.push([t.t,t.rooms[3].door,t.rooms[3].hp,t.rooms[3].food]);}console.log(JSON.stringify({state:t,trace}));"""
fixture=json.loads(subprocess.check_output(['node','-e',"const fs=require('fs'),vm=require('vm');vm.runInNewContext(fs.readFileSync(0,'utf8'),{console});"],input=fixture_js,text=True))
assert fixture['state']['t']==48 and fixture['state']['rooms'][3]['hp']==20 and fixture['state']['rooms'][3]['door']==0
URL='http://commerce-hud.invalid/play.html';chrome=ROOT/'R49-browser-test/chrome-headless-shell-linux64/chrome-headless-shell'
def run(browser,w,case):
 h=568 if w==320 else 844;p=browser.new_page(viewport={'width':w,'height':h},device_scale_factor=2,has_touch=True)
 out={'case':case,'viewport':[w,h],'candidate':A.candidate,'samples':[],'actions':[],'errors':[],'pass':False,'negative':[]}
 p.route('**/*',lambda r:r.fulfill(status=200,content_type='text/html;charset=utf-8',body=html) if r.request.url==URL else r.abort());p.add_init_script(HOOK);p.on('pageerror',lambda e:out['errors'].append(str(e)))
 if case=='danger':p.add_init_script("if(localStorage.getItem('kitchen-room-v1')===null)localStorage.setItem('kitchen-room-v1',"+json.dumps(json.dumps(fixture['state'],ensure_ascii=False,separators=(',',':')))+");")
 try:
  p.goto(URL,wait_until='load');p.wait_for_function("Object.values(assets).every(a=>a.naturalWidth)",timeout=20000)
  origin=datetime(2026,1,1,tzinfo=timezone.utc);p.clock.install(time=origin);p.clock.pause_at(origin+timedelta(seconds=1));p.clock.run_for(100)
  box=p.locator('canvas').bounding_box();sc=box['width']/360;out['canvas']=box;out['scale']=sc
  f=lambda:p.evaluate('qaFrame');state=lambda:json.loads(f()['rule']);names=lambda:[v['t'] for v in f()['labels']]
  def tick(ms):p.clock.run_for(ms)
  def tap(x,y,name,ms=34):
   p.touchscreen.tap(box['x']+x*sc,box['y']+y*sc);out['actions'].append({'label':name,'xy':[x,y]});tick(ms)
  def label(t,exact=True,ms=34):
   q=[v for v in f()['labels'] if v['t']==t or not exact and t in v['t']];assert q,(t,names())
   v=q[-1];tap(v['x'],v['y']-4,t,ms)
  def snapshot(tag):
   v=f();s=json.loads(v.pop('rule'));r=s['rooms'][s['player']] if s['player']>=0 else None
   v.update(tag=tag,rawSHA=sha(json.dumps(s,ensure_ascii=False,separators=(',',':'))),actualRecord=s['record'],food=r['food'] if r else None,t=s['t'],door=r['door'] if r else None,hp=r['hp'] if r else None,slots=r['slots'] if r else None)
   v['hudLabels']=[{**q,'cssFont':q['font']*sc} for q in v['labels'] if q['y']<=v['top']]
   v['hudTargets']=[{**q,'cssW':q['w']*sc,'cssH':q['h']*sc} for q in v['targets'] if q['y']+q['h']<=v['top']+.01]
   if v.get('drawer'):
    d=v['drawer']['rect'];v['drawerLabels']=[{**q,'cssFont':q['font']*sc} for q in v['labels'] if d['x']-.1<=q['x']<=d['x']+d['w']+.1 and d['y']<=q['y']<=d['y']+d['h']]
    v['drawerTargets']=[{**q,'cssW':q['w']*sc,'cssH':q['h']*sc} for q in v['targets'] if q['x']>=d['x']-.1 and q['x']+q['w']<=d['x']+d['w']+.1 and q['y']>=d['y'] and q['y']+q['h']<=d['y']+d['h']+.1]
   out['samples'].append(v);return v
  if case=='danger':
   label('继续守厨房');assert f()['page']=='workshop'
   z=snapshot('actual dangerous own room')
   assert z['t']==48 and z['door']==0 and z['hp']==20
   assert any('房门已破' in t for t in names())
   label('巡览' if '巡览' in names() else '总图');assert f()['page']=='district'
   snapshot('actual dangerous district')
   if A.candidate:assert all(q['font']>=13 for q in z['hudLabels'] if q['t'] in ('0/90','20/65','146','0/0'))
  else:
   label('开始守灶');assert f()['page']=='prepare'
   label('选房入座');assert f()['page']=='mapSelect'
   rooms=[q for q in f()['targets'] if q['w']>100 and q['h']>100 and not q['custom']];assert len(rooms)==4,rooms
   q=rooms[3];tap(q['x']+q['w']/2,q['y']+q['h']/2,'actual room3')
   for _ in range(150):
    if state()['status']=='live' and f()['page']=='workshop' and f()['targets']:break
    tick(34)
   assert state()['player']==3 and state()['t']==0 and state()['rooms'][3]['food']==50
   snapshot('real seated initial HUD')
   if case=='commerce':label('跳过')
   def tile(j):
    ft=f();tt=[q for q in ft['targets'] if q['custom'] and abs(q['w']-62)<.1 and abs(q['h']-52)<.1];assert len(tt)==8,tt
    q=tt[j];tap(q['x']+q['w']/2,q['y']+q['h']/2,'slot'+str(j))
    assert f()['drawer']['slot']==j and f()['drawer']['kind']=='build'
   def preview(name,price,short=0):
    before=state();label(name)
    if A.candidate:
     assert f()['drawer']['quoteType'] is not None and state()==before
     z=snapshot('preview '+name);assert any('价格 '+str(price) in t or '价'+str(price) in t for t in names()),names()
     assert any('己粮' in t for t in names())
     if short:assert any('缺'+str(short) in t or '缺 '+str(short) in t for t in names())
     return z
   if case=='slots':
    # Same legal room3 native touches, probe all actual context placements until
    # a horizontal tray is naturally selected. Never force a geometry/state.
    for j in range(8):
     tile(j);v=snapshot('actual geometry slot'+str(j))
     if not v['drawer']['rect'].get('side'):
      preview('喷水器',27)
      v=snapshot('actual bottom preview')
      assert v['drawer']['rect'].get('side') is None
      assert not any(q['compression'] for q in v['drawerLabels'] if '价格' in q['t'] or '建造' in q['t'] or '己粮' in q['t'])
      before=state()['rooms'][3]['food'];label('建造 27')
      v=snapshot('bottom real payment');assert v['slots'][j]['type']=='spray' and v['food']==before-27
      out['bottomSlot']=j;break
     label('关闭')
    else:out['negative'].append('no naturally selected bottom tray in room3; branch not verified')
   elif case=='guide':
    tile(5);z=snapshot('tutorial recommended list')
    if A.candidate:
     preview('喷水器',27);assert state()['record']['firstGuide']=='build';label('返回列表');assert f()['drawer']['quoteType'] is None and f()['drawer']['group']=='攻击'
     preview('喷水器',27);assert state()['record']['firstGuide']=='build'
     label('建造 27')
    else:label('喷水器')
    z=snapshot('actual first spray');assert z['actualRecord']['firstGuide']=='done' and z['food']==23 and z['slots'][5]['type']=='spray'
   else:
    tile(5);snapshot('attack shop initial list');label('分类 · 攻击',False);label('维修')
    z=snapshot('repair list');before=state()
    if A.candidate:
     preview('维修机器人',32)
     label('返回列表');assert f()['drawer']['quoteType'] is None and f()['drawer']['group']=='维修' and state()==before
     preview('维修机器人',32);label('建造 32')
    else:label('维修机器人')
    z=snapshot('actual repair');assert z['food']==18 and z['t']==0 and z['slots'][5]['type']=='repair'
    tile(0);z=snapshot('low wallet attack list')
    if A.candidate:
     preview('喷水器',27,9);before=state();label('缺 9 食材');assert state()==before
     snapshot('insufficient confirm no charge')
     label('返回列表');assert f()['drawer']['group']=='攻击'
     label('分类 · 攻击',False);label('建造')
     for _ in range(4):
      if '援建泥刀' in names():break
      label('下一页',False)
     assert '援建泥刀' in names()
     preview('援建泥刀',23,5);snapshot('complex effect true quote');label('返回列表')
     assert f()['drawer']['group']=='建造'
     label('分类 · 建造',False);label('攻击');preview('喷水器',27,9)
    else:
     assert '差 9' in names();out['negative'].append('non-guide low-wallet shows only shortfall, no actual price; side has no purpose; card buys without detailed purpose')
    while state()['rooms'][3]['food']<27:tick(250)
    z=snapshot('affordable by real production')
    if A.candidate:label('建造 27')
    else:label('喷水器')
    z=snapshot('actual spray paid');assert z['food']==1 and z['slots'][0]['type']=='spray'
  out['trustedTouches']=sum(q['trusted'] and q['kind']=='touch' for q in p.evaluate('qaTouch'))
  out['pass']=not out['errors'] and out['trustedTouches']==len(out['actions'])
 except Exception as e:
  out.update(error=str(e)[:1300],traceback=traceback.format_exc()[-1600:])
  try:out['last']=f();out['last'].pop('rule',None)
  except Exception:pass
 finally:p.close()
 return out
assert A.log.resolve().parent==D and A.log.suffix=='.jsonl'
with A.log.open('x',encoding='utf-8') as log:
 def emit(o):print(json.dumps(o,ensure_ascii=False),file=log,flush=True)
 emit({'kind':'source','lock':meta,'candidate':A.candidate,'actualScreen':sha(src),'actualEntry':entry,'probe':sha(probe+HOOK),'fixtureSHA':sha(json.dumps(fixture['state'],ensure_ascii=False,separators=(',',':'))),'fixtureTrace':fixture['trace']})
 with sync_playwright() as pw:
  b=pw.chromium.launch(executable_path=str(chrome),args=['--no-sandbox','--disable-dev-shm-usage','--disable-gpu-shader-disk-cache','--disable-cache','--disk-cache-size=1','--media-cache-size=1'])
  try:
   for w in ([A.width] if A.width else (320,390)):
    for c in ([A.case] if A.case else ('commerce','guide','danger')):
     r=run(b,w,c);emit(r);print(w,c,r['pass'],r.get('negative'),r.get('error',''),flush=True)
  finally:b.close()
