"""Actual Stage8 night UI / native safe-area regression from exact source,
reusing the prior lawful 3-topology night-exit route. All observations numeric;
no screenshot, pixel readback, persisted complete H5, or post-entry injection."""
from pathlib import Path
import hashlib,sys
D=Path(__file__).resolve().parent;N=D.parents[1];H=N/'release-stage6/map-night-exit/night-exit-browser.py'
s=H.read_text();assert hashlib.sha256(s.encode()).hexdigest()=='6ff1d6f81a86441627a988498aa0b6cac876b97a74cd83d02a87d3352a8b320e'
a=s.index('html,meta,components=');b=s.index('entry=sha(',a)
s=s[:a]+'''N=ROOT/'kitchen-next-20261203'
S8=N/'restore-git-causal-dfcf8d3'
expected={'screenSHA256':'cac63b638232446a222f5ea40df67808646115359d0267b98820f961fe5ff03b','rulesSHA256':'8e91bde3ddbf76029493b14f2ae2b2e43501c01295b762400313e3a6fe25a941','entrySHA256':'888ecc169f4caa4a406e2321e9e57fb0ddebd382870059af20c6b839eae4bf88','hostSHA256':'4fce83a029913d0f824338d9fc5f769b606e49121b5670a50560d56d1aea41b2','nativeSHA256':'ed54f25576af07ec35a46275db41c72c14101bba7efe4b987411aaa5c14e7fa9'}
html,meta,components=runpy.run_path(str(S8/'assemble-causal-vfx.py'))['build_sources'](B,C,S8,game=G,release=N/'restore-git-release-fbe67f5',ground=N/'restore-git-ground-d1f15f9')
assert all(meta[k]==v for k,v in expected.items()),meta
assert all(sha(components[k])==expected[k+'SHA256'] for k in ('screen','rules','host','native')) and sha(html)==expected['entrySHA256']
parts=re.findall(r'<script(?:\s[^>]*)?>(.*?)</script>',html,re.S);old=components['screen']
src=runpy.run_path(str(D/'night-controls-adapter.py'))['adapt_screen'](old,(D/'night-controls.js').read_text()) if A.candidate else old
'''+s[b:]
def edit(a,b):
 global s
 assert s.count(a)==1,a[:90];s=s.replace(a,b,1)
edit("mark='const camera=nightCamera(n,focus,p,height),{sx,sy,ox,oy,scale,project}=camera;'","mark='const camera=nightCamera(n,focus,p,top,footer),{sx,sy,ox,oy,scale,project}=camera;' if A.candidate else 'const camera=nightCamera(n,focus,p,height),{sx,sy,ox,oy,scale,project}=camera;'")
edit("center:project({x:w.x+w.w/2,y:w.y+w.h/2}),door:","center:project({x:w.x+w.w/2,y:w.y+w.h/2}),screenRect:[project(w).x,project(w).y,w.w*sx,w.h*sy],door:")
edit('clip:[0,54,360,footer-54]', 'clip:[0,typeof top==="number"?top:54,360,footer-(typeof top==="number"?top:54)]')
edit("qaExit.page=page;qaExit.offset=pageOffset;","qaExit.page=page;qaExit.offset=pageOffset;qaExit.viewH=viewH;qaExit.raid=s.raid?JSON.parse(JSON.stringify(s.raid)):null;qaExit.stateSHAInput=JSON.stringify(s);")
# Record actual nightAction paint+touch rect and quick buttons in draw order.
anchor="mark='g.restore();env.frame(draw);'"
edit(anchor,r'''sub('  target(x,y,w,h,disabled?()=>{}:fn);','  qaExit.controls.push({label,x,y,w,h,disabled,kind:"nightAction"});target(x,y,w,h,disabled?()=>{}:fn);')
sub("  if(!disabled)target(x,y,w,h,fn);\n }","  if(page==='raid')qaExit.controls.push({label:t,x,y:y+pageOffset,w,h,disabled,kind:'quickButton'});if(!disabled)target(x,y,w,h,fn);\n }")
sub('  const nav=buttons.splice(start);','  if(kind==="night")qaExit.nav=buttons.slice(start).map((b,i)=>({label:["−",view.mode==="fit"?"聚焦":"全览","＋"][i],x:b.x,y:b.y,w:b.w,h:b.h}));const nav=buttons.splice(start);')
'''+anchor)
edit('desc:[],body:[],draws:0','desc:[],body:[],draws:0,controls:[]') if s.count('desc:[],body:[],draws:0')==1 else None
s=s.replace('desc:[],body:[],draws:0','desc:[],body:[],draws:0,controls:[]')
edit('y:q[1]})','y:q[1],w,font:this.font,top:q[1]-Math.max(1,this.measureText(t).actualBoundingBoxAscent*Math.abs(m.d)*360/this.canvas.width),bottom:q[1]+this.measureText(t).actualBoundingBoxDescent*Math.abs(m.d)*360/this.canvas.width})')
edit("def run(browser,w,map):\n h=568 if w==320 else 844;p=browser.new_page(viewport={'width':w,'height':h},device_scale_factor=2,has_touch=True)", """def run(browser,w,map,insets):
 h=568 if w==320 else 844;p=browser.new_page(viewport={'width':w,'height':h},device_scale_factor=2,is_mobile=True,has_touch=True)
 cd=p.context.new_cdp_session(p);cd.send('Emulation.setSafeAreaInsetsOverride',{'insets':dict(zip(('top','right','bottom','left'),insets))})""")
edit("'map':map,'samples':[]", "'map':map,'insets':insets,'samples':[]")
edit("out['canvas']=box;out['scale']=sc","""out['canvas']=box;out['scale']=sc;out['safeComputed']=p.evaluate('''()=>{const d=document.createElement("div");d.style.cssText="position:fixed;visibility:hidden;padding:env(safe-area-inset-top) env(safe-area-inset-right) env(safe-area-inset-bottom) env(safe-area-inset-left)";document.body.appendChild(d);const c=getComputedStyle(d),v=[c.paddingTop,c.paddingRight,c.paddingBottom,c.paddingLeft].map(parseFloat);d.remove();return v}''');assert tuple(out['safeComputed'])==tuple(insets)""")
edit("  assert f()['page']=='title'\n  label('猫咪夜访');label('实时潜入');","""  def controls(v):
   out=[]
   for c in v.get('controls',[])+v.get('nav',[]):
    r=[c['x'],c['y'],c['w'],c['h']];text=[q for q in v['labels'] if q['t']==c['label'] and r[0]<=q['x']<=r[0]+r[2] and r[1]<=q['y']<=r[1]+r[3]]
    matches=[q for q in v['targets'] if all(abs(q[k]-c[k])<.01 for k in ['x','y','w','h'])]
    out.append({**c,'css':[round(box['x']+r[0]*sc,3),round(box['y']+r[1]*sc,3),round(r[2]*sc,3),round(r[3]*sc,3)],'registered':bool(matches),'text':text,'below44':min(r[2],r[3])*sc<44})
   return out
  assert f()['page']=='title'
  label('猫咪夜访');label('十二回合');label('橘猫',first=True);label('独行');label('开始夜访');assert f()['page']=='raid'
  before=f()['raid'];out['quickInitial']={'controls':controls(f()),'raid':before}
  label('拍击门闩');q=f()['raid'];assert q['t']==before['t']+1
  label('贴墙躲藏');q2=f()['raid'];assert q2['t']==q['t']+1
  out['quickActual']={'before':before,'afterPaw':q,'afterHide':q2,'controls':controls(f())}
  label('保存并返回');assert f()['page']=='title';label('猫咪夜访');label('实时潜入');""")
edit("  if '全览' in names():label('全览')","""  out['liveInitial']={'controls':controls(f()),'clip':n()['clip'],'viewH':f()['viewH'],'z':n()['z'],'stateSHA':sha(f()['stateSHAInput'])}
  # Actual header overview and near view (no change to rule geometry).
  if '看近景' in names():label('看近景');assert n()['zoom'];label('看总图');assert not n()['zoom']
  # Actual nav buttons: focus -> fit, zoom+ -> zoom−, then ensure full fit.
  if '聚焦' in names():label('聚焦');assert '全览' in names()
  if '全览' in names():label('全览');assert '聚焦' in names()
  label('＋');assert '全览' in names();label('−')
  if '全览' in names():label('全览')
  out['liveFit']={'controls':controls(f()),'clip':n()['clip'],'viewH':f()['viewH'],'z':n()['z'],'stateSHA':sha(f()['stateSHAInput'])}
  # Freeze the actual logical rule timeline during pause.
  label('暂停');paused=f();assert paused['night']['paused'];tick(480);assert f()['raw']==paused['raw']
  label('继续夜访');assert not n()['paused'];out['pauseStable']=True
  if A.candidate:
   primary=[c for c in out['liveFit']['controls'] if c.get('kind')=='nightAction'];assert len(primary)==5 and all(c['registered'] and not c['below44'] for c in primary),primary
  if '全览' in names():label('全览')""")
edit("m['clip']=v['night']['clip'];out['samples'].append(m)","m['clip']=v['night']['clip'];m['controls']=controls(v);m['viewH']=v['viewH'];m['z']=v['night']['z'];m['roomScale']=[v['night']['sx'],v['night']['sy']];m['roomRects']=[r['screenRect'] for r in v['night']['rooms']];m['roomCoverage']=sum(overlap(r,m['clip']) for r in m['roomRects'])/(360*m['viewH']);m['clipCoverage']=m['clip'][3]/m['viewH'];out['samples'].append(m)")
edit("  snap('actual safe exit won')","  snap('actual safe exit won');out['winRecord']=f()['rule']['record'];label('返回夜访');assert f()['page']=='nightHub'")
# Add actual strict view/size case grid; no global time/performance claims.
edit("""   for m in ([A.map] if A.map is not None else (18,0,9)):
    for w in ([A.width] if A.width else (320,390)):
     r=run(b,w,m);emit(r);print(w,m,r['pass'],r.get('maxBodyRail'),r.get('railFootFrames'),r.get('railExitFrames'),r.get('maxGateToast'),r.get('toastExitFrames'),r.get('error',''),flush=True)
""","""   for m in ([A.map] if A.map is not None else (0,9,18)):
    for w in ([A.width] if A.width else (320,390)):
     safe=(44,4,34,4) if (m==0 and w==320 or m==18 and w==390) else (74,12,48,12)
     r=run(b,w,m,safe);emit(r);print(w,m,safe,r['pass'],r.get('maxBodyRail'),r.get('railFootFrames'),r.get('railExitFrames'),r.get('maxGateToast'),r.get('toastExitFrames'),r.get('error',''),flush=True)
""")
exec(compile(s,str(H),'exec'),{'__file__':str(__file__),'__name__':'__main__'})
