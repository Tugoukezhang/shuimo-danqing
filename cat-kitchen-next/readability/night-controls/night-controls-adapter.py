"""Exact Stage8 night-only control reflow; no shared rail or rule changes."""
from hashlib import sha256
BASE='cac63b638232446a222f5ea40df67808646115359d0267b98820f961fe5ff03b'
def adapt_screen(src,module_source):
 if sha256(src.encode()).hexdigest()!=BASE:raise ValueError('Unexpected Stage8 night control base')
 def one(a,b):
  nonlocal src
  if src.count(a)!=1:raise ValueError('Night control anchor mismatch: '+a[:120])
  src=src.replace(a,b,1)
 one(" let nightPaused=false,nightSession=null,nightNotice='',nightNoticeUntil=0,nightNoticeSource49='',nightInitialDismissed49=false;",
     " const nightControlMetrics9=KitchenNightControls.createMetrics(canvas);\n const nightControlLayout9=height=>KitchenNightControls.layout(height,nightControlMetrics9.read().hit);\n let nightPaused=false,nightSession=null,nightNotice='',nightNoticeUntil=0,nightNoticeSource49='',nightInitialDismissed49=false;")
 one("  if(!night&&!def)return null;const kind=night?'night':'def',top=night?54:sceneTop,bottom=night?viewH-62:sceneBottom;",
     "  if(!night&&!def)return null;const nightLayout=night?nightControlLayout9(viewH):null,kind=night?'night':'def',top=night?nightLayout.top:sceneTop,bottom=night?nightLayout.footer:sceneBottom;")
 # Same projection, route and pan math, with only the true reflowed stage
 # boundaries; no further reduction in map z or separate visual scale.
 one(' function nightCamera(n,focus,p,height){',' function nightCamera(n,focus,p,top,footer){')
 one("const base=n.zoom?worldCamera(focus,54,height-62):overviewCamera(54,height-62,'night')",
     "const base=n.zoom?worldCamera(focus,top,footer):overviewCamera(top,footer,'night')")
 one('const shiftY=n.zoom?Math.max(0,116-q.y)-Math.max(0,q.y-(height-112)):0;',
     'const shiftY=n.zoom?Math.max(0,top+62-q.y)-Math.max(0,q.y-(footer-50)):0;')
 one('  centerLabel(x,y+(options.note?19:h/2+3),w,label,14,disabled?', 
     '  const noteDy=options.note?Math.max(0,(h-52)/2):0;\n  centerLabel(x,y+(options.note?19+noteDy:h/2+3),w,label,14,disabled?')
 one('if(options.note)centerLabel(x,y+34,w,options.note,11,','if(options.note)centerLabel(x,y+34+noteDy,w,options.note,11,')
 a=src.index(' function nightHud(n,left,quota){');b=src.index('\n function ',a+5)
 old=src[a:b]
 assert old.count('nightAction(')==2,old[:100]
 new=""" function nightHud(n,left,quota,controls){
  const {top,statusW,group,dy,focus,pause}=controls;
  panel(0,0,360,top,'#304535',1);
  panel(0,top-3,360,3,'#c4a66f',1);
  fitText(12,20+dy,saveNoticeV1(true)||n.kind+' · '+nightTierName47(n),statusW-12,17,'#fff7e3',700);
  const groups=[{icon:1,value:n.hp+'/'+n.maxHp,ink:n.hp<=2?'#ffd4a9':'#fff5e2'},{icon:11,value:n.food+'/'+quota,ink:'#fff5e2'},{icon:0,value:left+'秒',ink:left<=10?'#ffd4a9':'#fff5e2'}];
  groups.forEach((v,i)=>{const x=11+i*group;hudIcon(v.icon,x,27+dy,20);fitText(x+23,43+dy,v.value,group-26,14,v.ink,700);});
  if(n.result==='live'&&!nightPaused){
   nightAction(focus.x,focus.y,focus.w,focus.h,n.zoom?'看总图':'看近景',()=>{n.zoom=!n.zoom;});
   nightAction(pause.x,pause.y,pause.w,pause.h,'暂停',()=>{nightPaused=true;env.save(s);});
  }
 }"""
 one(old,new)
 # Restrict these substitutions to the realtime night page, never the
 # defense/mapSelect/quick menu, shared nav, world rules, or host.
 a=src.index(' function nightPage(){');b=src.index(' const quickNightLabels46=',a)
 page=src[a:b]
 def local(x,y):
  nonlocal page
  if page.count(x)!=1:raise ValueError('Night page anchor mismatch: '+x[:105])
  page=page.replace(x,y,1)
 local('const height=viewH,footer=height-62,offset=(height-640)/2,map=n.map??s.map;',
       'const height=viewH,controls=nightControlLayout9(height),{top,footer}=controls,offset=(height-640)/2,map=n.map??s.map;')
 local('nightCamera(n,focus,p,height)','nightCamera(n,focus,p,top,footer)')
 local('project(p),!!n.zoom,54,footer)','project(p),!!n.zoom,top,footer)')
 local('t=Math.max(54,a.y)','t=Math.max(top,a.y)')
 local('g.rect(0,54,360,footer-54)','g.rect(0,top,360,footer-top)')
 local('nightBackdrop48(project,map,54,footer)','nightBackdrop48(project,map,top,footer)')
 local('labelTop=Math.max(57,a.y+4)','labelTop=Math.max(top+3,a.y+4)')
 local('nightHud(n,left,quota);','nightHud(n,left,quota,controls);')
 local("mapNavigation('night',54,footer)","mapNavigation('night',top,footer)")
 local("panel(0,54,360,height-54,'rgba(33,40,30,.64)'","panel(0,top,360,height-top,'rgba(33,40,30,.64)'")
 local("panel(0,54,360,height-54,'rgba(33,40,30,.59)'","panel(0,top,360,height-top,'rgba(33,40,30,.59)'")
 local('toastY=n.zoom?height-95:footer-78','toastY=n.zoom?footer-33:footer-78')
 local('toastY=Math.max(58,Math.min(toastY,actorTop-34))','toastY=Math.max(top+4,Math.min(toastY,actorTop-34))')
 local('nightAction(8,height-57,111,52,skillQuote.label,','nightAction(controls.actions[0].x,controls.actions[0].y,controls.actions[0].w,controls.actions[0].h,skillQuote.label,')
 local("nightAction(124,height-57,111,52,'返回出口',","nightAction(controls.actions[1].x,controls.actions[1].y,controls.actions[1].w,controls.actions[1].h,'返回出口',")
 local("nightAction(240,height-57,111,52,n.dodgeCd?","nightAction(controls.actions[2].x,controls.actions[2].y,controls.actions[2].w,controls.actions[2].h,n.dodgeCd?")
 src=src[:a]+page+src[b:]
 return module_source+'\n'+src
