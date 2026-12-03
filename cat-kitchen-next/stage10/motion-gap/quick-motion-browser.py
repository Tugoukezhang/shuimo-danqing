"""Exact Stage9 quick-night selected-card and ordinary/skill atlas audit.
Real title/pagination/touches, true R.raidTurn, actual Canvas source rectangles;
texts/numbers only, no screenshots/media/full embedded entry or post-entry injection."""
from pathlib import Path
import argparse,hashlib,json,runpy,re,subprocess,traceback
from datetime import datetime,timedelta,timezone
from playwright.sync_api import sync_playwright
P=argparse.ArgumentParser();P.add_argument('--candidate',action='store_true');P.add_argument('--log',required=True,type=Path);P.add_argument('--width',type=int,choices=[320,390]);A=P.parse_args()
D=Path(__file__).resolve().parent;N=D.parents[1];ROOT=D.parents[2];BASE=ROOT/'R50-restored-clean';S=N/'restore-git-readable-e263e12'
sha=lambda x:hashlib.sha256((x.encode() if isinstance(x,str) else x)).hexdigest()
EXPECTED={'screenSHA256':'3b47a2870a8de858092d2f02fe522ee06d57e7b4e13fa7f810c8d3b4024e22e0','rulesSHA256':'8e91bde3ddbf76029493b14f2ae2b2e43501c01295b762400313e3a6fe25a941','entrySHA256':'3e6bc7f5fd9e1d506bf01c52732f0ac252c4bc0f7fd995a2c71192458350770a','hostSHA256':'4fce83a029913d0f824338d9fc5f769b606e49121b5670a50560d56d1aea41b2','nativeSHA256':'ed54f25576af07ec35a46275db41c72c14101bba7efe4b987411aaa5c14e7fa9'}
html,meta,out=runpy.run_path(str(S/'assemble-readability.py'))['build_sources'](BASE,N/'restore-git-ui-8f2ad82',S,game=N/'restore-git-game-22c99c9',release=N/'restore-git-release-fbe67f5',ground=N/'restore-git-ground-d1f15f9',causal=N/'restore-git-causal-dfcf8d3')
assert all(meta[k]==v for k,v in EXPECTED.items()) and all(sha(out[k])==EXPECTED[k+'SHA256'] for k in ('screen','rules','host','native')) and sha(html)==EXPECTED['entrySHA256']
old=out['screen'];screen=runpy.run_path(str(D/'quick-motion-adapter.py'))['adapt_screen'](old,(D/'quick-motion.js').read_text()) if A.candidate else old
entry=html.replace(old,screen,1);probe=screen
def sub(a,b):
 global probe
 assert probe.count(a)==1,(a[:130],probe.count(a));probe=probe.replace(a,b,1)
sub('function nightPortrait46(x,y,w,h,kind,index){\n  const selected=nightChoice46===index;', 'function nightPortrait46(x,y,w,h,kind,index){\n  const selected=nightChoice46===index;qaQuick.cards.push({x,y,w,h,kind,index,selected});')
sub('catArt(kind,2,17,previewY+(previewH-artSize)/2,artSize);','catArt(kind,2,17,previewY+(previewH-artSize)/2,artSize);qaQuick.preview={kind,index:nightChoice46,draw:qaQuick.draws.at(-1)};')
sub('   const age=phase-raidActionAt;','   const age=phase-raidActionAt;qaQuick.main={kind:a.kind,pose,rulePose:a.pose,age,x,y,hitTurn:a.hitTurn??null,t:a.t};')
sub('   else catArt(a.kind,pose,x,y,125);','   else catArt(a.kind,pose,x,y,125);qaQuick.main.draw=qaQuick.draws.at(-1);')
sub('g.translate(0,pageOffset);g.fillStyle=\'#f3eddf\';g.fillRect(0,0,360,viewH);shotContact.beginFrame();','g.translate(0,pageOffset);g.fillStyle=\'#f3eddf\';g.fillRect(0,0,360,viewH);shotContact.beginFrame();qaQuick={draws:[],cards:[],labels:[],main:null,preview:null};')
sub('g.restore();env.frame(draw);','qaQuick.page=page;qaQuick.selected=R.cats[nightChoice46];qaQuick.catPage=catPage;qaQuick.raid=s.raid?JSON.parse(JSON.stringify(s.raid)):null;qaQuick.record=JSON.parse(JSON.stringify(s.record));qaQuick.state=JSON.stringify(s);qaQuick.phase=phase;qaQuick.offset=pageOffset;qaQuick.targets=buttons.map(b=>({x:b.x,y:b.y+pageOffset,w:b.w,h:b.h}));g.restore();env.frame(draw);')
parts=re.findall(r'<script(?:\s[^>]*)?>(.*?)</script>',html,re.S)
# Legal fresh map state, same real Rules APIs as Stage9. Init only.
model=parts[0]+'\n'+parts[1]+"\nconst boot=Rules.create(0,false,{wins:0,rounds:0,firstGuide:'skipped',muted:true});Rules.trailCalibrate(boot,'novice');console.log(JSON.stringify({state:boot,kinds:Rules.cats}));"
fixture=json.loads(subprocess.check_output(['node','-e',"const fs=require('fs'),vm=require('vm');vm.runInNewContext(fs.readFileSync(0,'utf8'),{console});"],input=model,text=True))
probeHTML=entry.replace(screen,probe,1)
HOOK=r"""(()=>{
 const C=CanvasRenderingContext2D.prototype,ft=C.fillText,di=C.drawImage;
 window.qaQuick={cards:[],draws:[],labels:[]};window.qaQuickTouches=[];
 const atlases=new Set(['founders','pantry','flight','stoveVisitors','kitchenVisitors','visitors','cats','catMotion41']);
 const main=g=>g.canvas===document.querySelector('canvas');
 const pos=(g,x,y)=>{const m=g.getTransform(),k=360/g.canvas.width;return [(m.a*x+m.c*y+m.e)*k,(m.b*x+m.d*y+m.f)*k]};
 C.fillText=function(t,x,y,...a){if(main(this)){const q=pos(this,x,y),m=this.getTransform(),w=Math.min(this.measureText(t).width,a[0]??Infinity)*Math.abs(m.a)*360/this.canvas.width;qaQuick.labels.push({t:String(t),x:q[0]+(this.textAlign==='center'?0:['end','right'].includes(this.textAlign)?-w/2:w/2),y:q[1]});}return ft.call(this,t,x,y,...a)};
 C.drawImage=function(im,...a){if(main(this)&&a.length===8&&typeof assets!=='undefined'){const key=Object.keys(assets).find(k=>assets[k]===im);if(atlases.has(key)){const q=pos(this,a[4],a[5]),r=pos(this,a[4]+a[6],a[5]+a[7]);qaQuick.draws.push({key,source:a.slice(0,4),artSize:[im.width,im.height],rect:[q[0],q[1],r[0]-q[0],r[1]-q[1]],alpha:this.globalAlpha});}}return di.call(this,im,...a)};
 document.addEventListener('pointerup',e=>qaQuickTouches.push({trusted:e.isTrusted,type:e.pointerType}),true);
})();"""
ATLAS={
 'founders':['橘猫','掘地猫','灵巧猫'],
 'pantry':['纸鸢猫','米袋猫','回声猫','雪团猫'],
 'flight':['穿堂猫','焖锅猫','长舌猫'],
 'stoveVisitors':['熄火猫','尝汤猫','锅盖猫'],
 'kitchenVisitors':['蒸汽猫','擀面猫','口袋猫'],
 'visitors':['海绵猫','糖浆猫','拨钟猫']}
assert set(fixture['kinds'])=={k for a in ATLAS.values() for k in a}
def expected_crop(kind,pose,d):
 key=next(k for k,v in ATLAS.items() if kind in v);row=ATLAS[key].index(kind);unit=176 if key=='founders' else d['artSize'][0]/4
 return key,[pose*unit,row*unit,unit,unit]
CHROME=ROOT/'R49-browser-test/chrome-headless-shell-linux64/chrome-headless-shell';URL='http://quick-motion.invalid/play.html'
def run(br,w):
 h=568 if w==320 else 844;p=br.new_page(viewport={'width':w,'height':h},device_scale_factor=2,is_mobile=True,has_touch=True)
 cd=p.context.new_cdp_session(p);cd.send('Emulation.setSafeAreaInsetsOverride',{'insets':{'top':44,'right':4,'bottom':34,'left':4}})
 r={'viewport':[w,h],'candidate':A.candidate,'actions':[],'cards':[],'paw':[],'skill':[],'errors':[],'pass':False}
 p.route('**/*',lambda q:q.fulfill(status=200,content_type='text/html;charset=utf-8',body=probeHTML) if q.request.url==URL else q.abort())
 p.add_init_script(HOOK);p.add_init_script("if(localStorage.getItem('kitchen-room-v1')===null)localStorage.setItem('kitchen-room-v1',"+json.dumps(json.dumps(fixture['state'],ensure_ascii=False,separators=(',',':')))+");")
 p.on('pageerror',lambda e:r['errors'].append(str(e)))
 try:
  p.goto(URL,wait_until='domcontentloaded');p.wait_for_function('Object.values(assets).every(a=>a.naturalWidth)',timeout=25000)
  origin=datetime(2026,1,1,tzinfo=timezone.utc);p.clock.install(time=origin);p.clock.pause_at(origin+timedelta(seconds=1));p.clock.run_for(100)
  box=p.locator('canvas').bounding_box();scale=box['width']/360;r['canvas']=box
  f=lambda:p.evaluate('qaQuick')
  def tap(x,y,name,ms=34):
   p.touchscreen.tap(box['x']+x*scale,box['y']+y*scale);r['actions'].append(name);p.clock.run_for(ms);assert p.evaluate('qaQuickTouches.at(-1)')=={'trusted':True,'type':'touch'}
  def label(t,first=False,ms=34):
   q=[v for v in f()['labels'] if v['t']==t];assert q,(t,[v['t'] for v in f()['labels']]);v=q[0] if first else q[-1];tap(v['x'],v['y']-4,t,ms)
  assert f()['page']=='title';label('猫咪夜访');label('十二回合');assert f()['page']=='raidPick'
  seen=[]
  for _ in range(3):
   cards=f()['cards'];assert cards
   for c in cards:
    tap(c['x']+c['w']/2,c['y']+c['h']/2,c['kind']);q=f();preview=q['preview']
    assert q['selected']==c['kind']==preview['kind'] and preview['index']==c['index']
    assert [v['kind'] for v in q['cards'] if v['selected']]==[c['kind']]
    actual=preview['draw'];key,src=expected_crop(c['kind'],2,actual);assert actual['key']==key and actual['source']==src,(c,actual,key,src)
    assert any(abs(t['x']-c['x'])<.01 and abs(t['y']-c['y'])<.01 and t['w']==c['w'] and t['h']==c['h'] for t in q['targets'])
    r['cards'].append({**c,'actualPreview':preview,'selected':q['selected'],'cardPage':q['catPage']});seen.append(c['kind'])
   label('下页')
  assert seen==fixture['kinds'] and f()['catPage']==0,seen
  c=next(v for v in f()['cards'] if v['kind']=='橘猫');tap(c['x']+c['w']/2,c['y']+c['h']/2,'橘猫');label('独行');label('开始夜访')
  q=f();assert q['page']=='raid' and q['raid']['kind']=='橘猫' and q['raid']['t']==0
  r['initial']={'raid':q['raid'],'stateSHA':sha(q['state']),'main':q['main']}
  def action(labelText,outkey):
   pre=f();label(labelText,ms=16);post=f();assert post['raid']['t']==pre['raid']['t']+1
   r[outkey+'Rule']={'before':pre['raid'],'after':post['raid'],'stateSHA':sha(post['state'])}
   for age in [16,130,250,370,500]:
    for _ in range(100):
     q=f();v=q['main'];assert v,(outkey,q['raid'])
     if v['age']>=age:break
     p.clock.run_for(16)
    assert q['raid']==post['raid'],(outkey,q['raid'],post['raid']);r[outkey].append(v)
  action('拍击门闩','paw')
  assert r['pawRule']['after']['pose']==1 and r['pawRule']['before']['door']>r['pawRule']['after']['door']
  # Paw turn1 is not a spray hit in this legal generated profile.
  assert r['pawRule']['after'].get('hitTurn',-1)!=1,r['pawRule']
  assert {v['draw']['source'][0] for v in r['paw'] if v['draw']['key']=='catMotion41'}=={0,192,384,576},r['paw']
  action('蓄力撞门','skill')
  a=r['skillRule']['after'];assert a['pose']==2 and a['cooldown']==2 and '蓄力撞门' in a['event'] and r['skillRule']['before']['door']>a['door']
  skill=[v for v in r['skill'] if 0<=v['age']<220 and v['pose']==2];assert skill,r['skill']
  if A.candidate:assert all(v['draw']['key']=='founders' and v['draw']['source']==[352,0,176,176] for v in skill),skill
  else:assert all(v['draw']['key']=='catMotion41' and v['draw']['source'][1]==192 for v in skill),skill
  # True save and reload: old action is not replayed as a new ordinary action.
  label('保存并返回');assert f()['page']=='title';saved=p.evaluate("localStorage.getItem('kitchen-room-v1')");assert json.loads(saved)['raid']==a
  preReload=sum(v['trusted'] and v['type']=='touch' for v in p.evaluate('qaQuickTouches'))
  p.reload(wait_until='domcontentloaded');p.wait_for_function('Object.values(assets).every(a=>a.naturalWidth)',timeout=25000);p.clock.install(time=origin);p.clock.pause_at(origin+timedelta(seconds=1));p.clock.run_for(100)
  assert p.evaluate("localStorage.getItem('kitchen-room-v1')")==saved
  label('猫咪夜访');label('十二回合');q=f();assert q['raid']==a and q['main']['draw']['key']=='founders'
  r['reload']={'savedSHA':sha(saved),'raid':q['raid'],'main':q['main'],'sameStore':True}
  r['trustedTouches']=preReload+sum(v['trusted'] and v['type']=='touch' for v in p.evaluate('qaQuickTouches'));r['pass']=r['trustedTouches']==len(r['actions']) and not r['errors']
 except Exception as e:
  r.update(error=str(e)[:1800],traceback=traceback.format_exc()[-1700:])
  try:r['last']={k:v for k,v in f().items() if k not in ('state','record')}
  except Exception:pass
 finally:p.close()
 return r
assert A.log.resolve().parent==D
with A.log.open('x',encoding='utf8') as log:
 def emit(v):log.write(json.dumps(v,ensure_ascii=False)+'\n');log.flush()
 emit({'kind':'source','fixedStage9':EXPECTED,'candidate':A.candidate,'screenSHA':sha(screen),'entrySHA':sha(entry),'fixtureSHA':sha(json.dumps(fixture['state'],ensure_ascii=False,separators=(',',':'))),'fixtureKinds':fixture['kinds']})
 with sync_playwright() as pw:
  br=pw.chromium.launch(executable_path=str(CHROME),args=['--no-sandbox','--disable-cache','--disable-gpu-shader-disk-cache'])
  try:
   for w in ([A.width] if A.width else [320,390]):
    r=run(br,w);emit(r);print(w,r['pass'],'cards',len(r['cards']),'paw',[(v['age'],v['draw']['key']) for v in r['paw']],'skill',[(v['age'],v['draw']['key']) for v in r['skill']],r.get('error',''),flush=True)
  finally:br.close()
