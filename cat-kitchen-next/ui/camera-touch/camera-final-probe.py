"""Actual final stage3 H5 native camera/touch numeric observation, exact lock and no media output."""
from pathlib import Path
import argparse,hashlib,json,re,runpy,subprocess,traceback
from playwright.sync_api import sync_playwright
P=argparse.ArgumentParser();P.add_argument('--log',type=Path,required=True)
P.add_argument('--ui',type=Path,required=True);P.add_argument('--screen-sha',required=True)
P.add_argument('--rules-sha',required=True);P.add_argument('--entry-sha',required=True)
P.add_argument('--width',type=int,choices=[320,390],default=390);P.add_argument('--only',choices=['classic','travel']);A=P.parse_args()
A.candidate=True
D=Path(__file__).resolve().parent;ROOT=D.parent.parent.parent;R=ROOT/'R50-restored-clean';C=ROOT/'kitchen-next-20261203/restore-git-combat-6a07'
sha=lambda x:hashlib.sha256(x.encode() if isinstance(x,str) else x).hexdigest()
UI=A.ui.resolve()
html,meta,blocks=runpy.run_path(str(UI/'assemble-ui.py'))['build_sources'](R,C,UI)
expected={'screenSHA256':A.screen_sha,'rulesSHA256':A.rules_sha,'entrySHA256':A.entry_sha}
assert all(meta[k]==v for k,v in expected.items()),meta
screen=blocks['screen'];rules=blocks['rules'];source=screen
assert sha(screen)==A.screen_sha and sha(rules)==A.rules_sha and sha(html)==A.entry_sha
assert html.count(screen)==1 and html.count(rules)==1 and meta['embeddedMediaChecked']==45 and not meta['savedMedia']
FIXTURE=r"""
const fs=require('node:fs'),Module=require('node:module'),path=require('node:path'),assert=require('node:assert/strict');
const file=path.resolve(process.argv[1]),mode=process.argv[2],m=new Module(file,module);m.filename=file;m.paths=Module._nodeModulePaths(path.dirname(file));m._compile(fs.readFileSync(0,'utf8'),file);const R=m.exports;
const s=R.create(18,false,{wins:0,rounds:0,muted:true});
if(mode==='travel'){assert(R.trailCalibrate(s,'novice',123));R.trailLobbyInit(s);}
R.seat(s,0);delete s.foyer;s.workshop=true;s.sceneUIVersion=42;s.rooms.forEach((r,i)=>{r.worldRoom=i;r.worldMap=s.map;r.layoutVersion=s.layoutVersion||1;});
console.log(JSON.stringify({state:s,quote:mode==='travel'?R.retreatQuote(s):null}));
"""
def fixture(mode):
 return json.loads(subprocess.check_output(['node','-e',FIXTURE,str(R/'wechat/rules.js'),mode],input=rules.encode()))
def probe(src):
 def edit(a,b):
  nonlocal src
  assert src.count(a)==1,a[:150]
  src=src.replace(a,b,1)
 mark=' function camera(i){return worldCamera(i);}'
 edit(mark,mark+"""
 function qaCaptureCamera(p,kind){qaCam.geom={kind,z:p.z,zy:p.zy||p.z,top:sceneTop,bottom:sceneBottom,rooms:worlds.map((w,i)=>({id:i,raw:[w.x,w.y,w.w,w.h],a:p(w),b:p({x:w.x+w.w,y:w.y+w.h}),gate:p(w.gate),chef:p(w.chef),cells:s.rooms[i].floor.map(n=>p(w.cell(n)))})),nodes:activeLayout.nodes.map(p)};}
 """)
 mark='const r=s.rooms[room],world=worlds[room],project=camera(room);'
 edit(mark,mark+"qaCaptureCamera(project,'workshop');")
 mark='const trail=R.trailActive(s),travelling=R.trailTravelling(s),project=overviewCamera(),z=project.z;'
 edit(mark,mark+"qaCaptureCamera(project,'district');")
 mark="const project=overviewCamera(),z=project.z;\n  stageClip(()=>{\n"
 # Stage2 mapSelect anchor still unique.
 edit(mark,"const project=overviewCamera(),z=project.z;qaCaptureCamera(project,'mapSelect');\n  stageClip(()=>{\n")
 edit("g.restore();env.frame(draw);","qaCam.ui={page,room,player:s.player,t:s.t,status:s.status,viewH,pageOffset,drawer:sceneDrawer,scenePaused,travel:s.trail?.travel||null,occupancy:s.trail?.occupancy||null,movesUsed:s.trail?.movesUsed||0,food:s.rooms.map(r=>r.food),slots:s.rooms.map(r=>r.slots),hp:s.rooms.map(r=>r.hp),view:{...mapViews.def,layout:undefined,session:undefined},buttons:buttons.map((b,index)=>({index,x:b.x,y:b.y,w:b.w,h:b.h,custom:!!b.hit}))};g.restore();env.frame(draw);")
 mark="const b=inputGuardStage3.pick(buttons,x,y,!!panInfo44(x,y));if(b){"
 edit(mark,mark+"qaTap={x,y,page,room,index:buttons.indexOf(b),rect:[b.x,b.y,b.w,b.h],custom:!!b.hit};")
 return src
HOOK=r"""(()=>{
const p=CanvasRenderingContext2D.prototype,fr=p.fillRect,ft=p.fillText;
window.qaCam={labels:[]};window.qaTap=null;
const main=g=>g.canvas===document.querySelector('canvas');
const pos=(g,x,y)=>{const m=g.getTransform(),k=360/g.canvas.width;return [(m.a*x+m.c*y+m.e)*k,(m.b*x+m.d*y+m.f)*k]};
p.fillRect=function(x,y,w,h){if(main(this)&&x===0&&y===0&&w===this.canvas.width&&h===this.canvas.height)qaCam={labels:[]};return fr.call(this,x,y,w,h)};
p.fillText=function(t,x,y,...a){if(main(this)){const q=pos(this,x,y),m=this.getTransform(),w=Math.min(this.measureText(t).width,a[0]??Infinity)*Math.abs(m.a)*360/this.canvas.width;qaCam.labels.push({t:String(t),x:q[0]+(this.textAlign==='center'?0:['end','right'].includes(this.textAlign)?-w/2:w/2),y:q[1]})}return ft.call(this,t,x,y,...a)};
})();"""
URL='http://camera-touch.invalid/play.html';chrome=ROOT/'R49-browser-test/chrome-headless-shell-linux64/chrome-headless-shell'
def run(b,w,mode):
 h=568 if w==320 else 844;page=b.new_page(viewport={'width':w,'height':h},device_scale_factor=2,has_touch=True)
 state=fixture(mode);out={'kind':'case','viewport':[w,h],'mode':mode,'candidate':A.candidate,'samples':[],'touches':[],'errors':[],'pass':False,'fixtureSHA':sha(json.dumps(state,sort_keys=True))}
 inst=probe(source);data=html.replace(screen,inst,1)
 page.route('**/*',lambda r:r.fulfill(status=200,content_type='text/html;charset=utf-8',body=data) if r.request.url==URL else r.abort())
 page.add_init_script("if(!localStorage.getItem('kitchen-room-v1'))localStorage.setItem('kitchen-room-v1',"+json.dumps(json.dumps(state['state'],ensure_ascii=False,separators=(',',':')))+");"+HOOK)
 page.on('pageerror',lambda e:out['errors'].append(str(e)))
 try:
  page.goto(URL,wait_until='load');page.wait_for_function("Object.values(assets).every(a=>a.naturalWidth)")
  page.clock.install();page.clock.pause_at(page.evaluate('Date.now()/1000')+.25);page.clock.run_for(70)
  canvas=page.locator('canvas').bounding_box();sc=canvas['width']/360;out['canvas']=canvas
  f=lambda:page.evaluate('qaCam')
  def ui():return f()['ui']
  def observe(tag):
   q=f();out['samples'].append({'tag':tag,**q});return q
  def tap(x,y,name):
   page.evaluate('qaTap=null')
   page.touchscreen.tap(canvas['x']+x*sc,canvas['y']+y*sc);page.clock.run_for(34)
   out['touches'].append({'name':name,'logical':[x,y],'actual':page.evaluate('qaTap'),'after':{'page':ui()['page'],'room':ui()['room'],'player':ui()['player'],'view':ui()['view'],'drawer':ui()['drawer'],'travel':ui()['travel']}})
  def label(t):
   values=[v for v in f()['labels'] if v['t']==t or v['t'].startswith(t)]
   assert values,(t,ui()['page'],[v['t'] for v in f()['labels']])
   q=next((v for v in values if v['t']==t),values[-1]);tap(q['x'],q['y']-5,t)
  def labels():return {v['t'] for v in f()['labels']}
  def fit():
   if '全览' in labels():label('全览')
   assert ui()['view']['mode']=='fit'
  def roomtap(i):
   q=f()['geom'];r=q['rooms'][i];x=(max(0,r['a']['x'])+min(360,r['b']['x']))/2;y=(max(q['top'],r['a']['y'])+min(q['bottom'],r['b']['y']))/2
   tap(x,y,'actual room '+str(i))
  label('继续守厨房');assert ui()['page']=='workshop' and ui()['room']==ui()['player']==0
  q=observe('own workshop');ge=q['geom'];r=ge['rooms'][0]
  assert all(0<=pt['x']<=360 and ge['top']<=pt['y']<=ge['bottom'] for pt in [r['gate'],r['chef'],*r['cells']])
  if mode=='classic':
   label('总图');observe('initial district');fit();observe('fit')
   roomtap(3);assert ui()['page']=='workshop' and ui()['room']==3;observe('ally workshop')
   label('总图');fit();observe('ally total')
   label('回己灶' if A.candidate else '回房');q=observe('header return');out['homeReturn']=(q['ui']['room']==q['ui']['player'])
   assert out['homeReturn']==A.candidate
   if A.candidate:assert q['ui']['view']['mode']=='fit'
   # Inspect bottom-right room and manually zoom the navigation rail above
   # a genuine room target. Test whether the visible decorative gap leaks.
   label('总图');fit();roomtap(3);assert ui()['room']==3
   label('总图');fit();label('聚焦');observe('ally focus')
   for j in range(4):
    label('＋');observe('zoom '+str(j+1))
   q=f();ge=q['geom'];gap=None
   for x in (249.5,308.5,204,353):
    for y in (ge['bottom']-41,ge['bottom']-26,ge['bottom']-7):
     if any(max(0,r['a']['x'])<=x<min(360,r['b']['x']) and max(ge['top'],r['a']['y'])<=y<min(ge['bottom'],r['b']['y']) for r in ge['rooms']):
      gap=(x,y);break
    if gap:break
   out['railGap']=gap
   if gap:
    before=ui()['view'];tap(*gap,'actual map nav rail gap');out['railLeak']=ui()['page']!='district';observe('after rail gap')
   if A.candidate:
    assert gap and not out['railLeak']
    actual=out['touches'][-1]['actual'];assert actual and actual['rect'][0] in (203,249.5,308.5) and actual['rect'][3]==44
    if ui()['view']['mode']=='fit':label('聚焦')
    assert ui()['view']['mode']=='focus';observe('manual ally focus before home')
    label('回己灶');assert ui()['room']==ui()['player']==0 and 'mode' not in ui()['view']
    observe('focus cleared on home')
    label('总图');q=observe('new own local focus');assert q['ui']['view']['mode']=='focus'
    g=q['geom'];world=g['rooms'][0]
    assert all(0<=pt['x']<=360 and g['top']<=pt['y']<=g['bottom'] for pt in [world['gate'],world['chef'],*world['cells']])
    out['focusReset']=True
    label('回己灶');q=observe('own local workshop')
    world=q['geom']['rooms'][0];cells=world['cells'];ids=sorted({0,min(range(len(cells)),key=lambda j:(cells[j]['x']-world['chef']['x'])**2+(cells[j]['y']-world['chef']['y'])**2)})
    out['cellTaps']=[]
    for j in ids:
     q=f();before=q['ui']['slots'];pt=q['geom']['rooms'][0]['cells'][j];tap(pt['x'],pt['y'],'actual empty slot '+str(j));assert ui()['drawer']['kind']=='build' and ui()['drawer']['slot']==j and ui()['slots']==before
     observe('actual slot '+str(j));out['cellTaps'].append(j);label('关闭');assert ui()['drawer'] is None
   # Map focus safe frame and actual build slot selection were observed
   # independently; real map navigation need not be tested by injecting state.
  else:
   assert state['quote']['allowed'];r=f()['geom']['rooms'][0];tap(r['chef']['x'],r['chef']['y']-84*.46,'actual chef');assert ui()['drawer']['kind']=='chef'
   label('撤离厨房');assert ui()['drawer']['kind']=='retreat';observe('retreat quote')
   food=ui()['food'][0];label('确认撤离');q=observe('real retreat started')
   assert ui()['page']=='district' and ui()['travel'] and ui()['movesUsed']==1 and ui()['food'][0]==food-state['quote']['cost']
   assert '找空灶' in labels() and '回房' not in labels() and '回己灶' not in labels()
   label('找空灶');assert ui()['view']['mode']=='fit';observe('travel fit')
   dest=state['quote']['destinations'][0];roomtap(dest);assert ui()['travel']['to']==dest;observe('real destination selected')
   for j in range(120):
    if not ui()['travel']:break
    page.clock.fast_forward(100)
   assert not ui()['travel'] and ui()['player']==dest and ui()['room']==dest and ui()['page']=='workshop';observe('real arrival')
   label('总图');fit();label('回己灶' if A.candidate else '回房');assert ui()['room']==dest and ui()['player']==dest
   out['migration']=True;observe('new own room')
  out['pass']=not out['errors']
 except Exception as e:out.update(error=str(e)[:1500],traceback=traceback.format_exc()[-2400:])
 finally:page.close()
 return out
assert A.log.resolve().parent==D and A.log.suffix=='.jsonl'
with A.log.open('x',encoding='utf-8') as log:
 def emit(x):print(json.dumps(x,ensure_ascii=False),file=log,flush=True)
 emit({'kind':'source','base':meta,'candidate':A.candidate,'screenSHA':sha(source),'entrySHA':sha(html.replace(screen,source,1)),'probeSHA':sha(probe(source)+HOOK)})
 with sync_playwright() as pw:
  b=pw.chromium.launch(executable_path=str(chrome),args=['--no-sandbox','--disable-dev-shm-usage'])
  try:
   for w in (A.width,):
    for mode in ('classic','travel'):
     if A.only and A.only!=mode:continue
     r=run(b,w,mode);emit(r);print(w,mode,r['pass'],r.get('homeReturn'),r.get('railGap'),r.get('railLeak'),r.get('migration'),r.get('error',''),flush=True)
  finally:b.close()
