"""Exact Stage8 defense UI reflow; night and result controls untouched."""
import hashlib
BASE='cac63b638232446a222f5ea40df67808646115359d0267b98820f961fe5ff03b'
def adapt_screen(old,source,expectedSHA=BASE):
    assert hashlib.sha256(old.encode()).hexdigest()==expectedSHA
    s=old
    def once(a,b):
        nonlocal s
        assert s.count(a)==1,(a,s.count(a))
        s=s.replace(a,b,1)
    once("let viewH=640,sceneTop=70,sceneBottom=612,pageOffset=0;",
         "let viewH=640,sceneTop=70,sceneBottom=612,pageOffset=0;\n  const readSafeControlMetrics=KitchenSafeControls.createMetrics();let safeControlMetrics=readSafeControlMetrics(canvas);")
    # Keep existing night zoom implementation literally unchanged; defense uses
    # its own wide protected rail and inert spacing between real buttons.
    once("function mapNavigation(kind,top,bottom){", """function defenseMapNavigation(top,bottom){
   const view=mapViews[viewKey('def')];overviewCamera(top,bottom,'def');
   const fit=mapGeometry44().bounds,low=Math.min(360/(fit.r-fit.l),(bottom-top)/(fit.b-fit.t));
   const rail=KitchenSafeControls.rail(safeControlMetrics.hit,bottom),r=rail.rect,{y,w,h,xs}=rail,start=buttons.length;
   panel(r.left,r.top,r.right-r.left,r.bottom-r.top,'rgba(33,49,39,.9)',9);
   sceneControl(xs[0],y,w,h,'−',()=>{view.z=Math.max(low,view.z/1.26);view.mode=view.z<=low+.01?'fit':'focus';view.manual=true;},{quiet:true});
   sceneControl(xs[1],y,w,h,view.mode==='fit'?'聚焦':'全览',()=>{if(view.mode==='fit')focusView44('def',top,bottom);else{view.mode='fit';view.manual=true;}},{quiet:true});
   sceneControl(xs[2],y,w,h,'＋',()=>{if(view.mode==='fit')view.mode='focus';view.z=Math.min(3.15,view.z*1.26);view.manual=true;},{quiet:true});
   const nav=buttons.splice(start);
   // Actual non-overlapping controls first; rail backdrop is inert and
   // blocks accidental world selection/pan in the visible spacing.
   buttons.unshift(...nav,{x:r.left,y:r.top,w:r.right-r.left,h:r.bottom-r.top,fn:()=>{}});
  }
  function mapNavigation(kind,top,bottom){
   if(kind==='def')return defenseMapNavigation(top,bottom);""")
    once("function sceneHeader(title,subtitle,overview=false,lobby=false){", """function safeStatusTile(x,y,w,h,icon,value,ratio,warning,fn){
   panel(x+1,y+1,w-2,h-2,warning?'#654a3a':'#365043',5);
   if(warning){g.save();g.strokeStyle='#e9b18c';g.lineWidth=1.3;g.strokeRect(x+2,y+2,w-4,h-4);g.restore();}
   hudIcon(icon,x+(w-21)/2,y+4,21);
   centerLabel(x,y+h-12,w,value,15,warning?'#ffd0ae':'#fff4dc');
   panel(x+8,y+h-7,w-16,3,'#152c22',1);if(ratio>0)panel(x+8,y+h-7,(w-16)*Math.max(0,Math.min(1,ratio)),3,warning?'#e3a17c':'#a5c78c',1);
   pressShade49(x,y,w,h);target(x,y,w,h,fn);
  }
  function safeNavTile(x,y,w,h,label,icon,fn){
   panel(x+1,y+1,w-2,h-2,'#395344',6);
   if(label==='总图')miniMap46(activeLayout,x+(w-27)/2,y+6,27,24,false);
   else hudIcon(icon,x+(w-25)/2,y+5,25);
   centerLabel(x,y+h-9,w,label,14,'#fff4dc');
   pressShade49(x,y,w,h);target(x,y,w,h,fn);
  }
  function safeDefenseHeader(title,subtitle,overview,lobby){
   const hit=safeControlMetrics.hit;
   panel(0,0,360,sceneTop,overview||lobby?'#304a3b':'#283f32',1);
   panel(0,sceneTop-2,360,2,'#c6aa78',1);
   if(lobby){
    const w=Math.max(68,hit),x=352-w;
    fitText(11,22,title,x-18,18,'#fff4da',700);fitText(11,43,saveNoticeV1()||subtitle,x-18,12,'#e8dcc0',600);
    sceneControl(x,4,w,hit,'菜单',()=>{lobbyMenu=!lobbyMenu;},{quiet:true,iconId:4});return;
   }
   if(overview&&R.trailTravelling(s)){
    const tr=s.trail.travel,left=Math.max(0,120-s.t),x=352-2*hit-7;
    fitText(8,19,'迁灶途中',102,17,'#fff4da',700);hudIcon(0,110,3,20);fitText(134,19,left+'秒',Math.max(53,x-138),13,'#fff4da',650);
    hudIcon(1,9,25,22);fitText(34,43,tr.hp+'/65',65,14,'#fff4da',650);fitText(101,43,travelStatus48(tr,true),x-106,12,'#d9ecc3',650);
    sceneControl(x,4,hit,hit,'找空灶',()=>{const v=mapViews.def;v.mode='fit';v.manual=true;},{quiet:true});
    sceneControl(x+hit+7,4,hit,hit,'暂停',()=>{closeSceneDrawer();scenePaused=true;},{quiet:true});return;
   }
   const row=KitchenSafeControls.row(hit),{x,y,w,h}=row,v=commerceHud.statuses(s,room),left=Math.max(0,120-s.t);
   fitText(9,17,title,214,15,'#fff2d5',700);
   fitText(9,30,saveNoticeV1(true)||(overview?roomName(room):difficultyLabel47(s)),224,13,'#d2e4bf',600);
   hudIcon(0,254,3,21);fitText(278,18,left+'秒',73,17,'#fff2d5',700);
   panel(254,26,98,3,'#142c21',1);if(left)panel(254,26,98*left/120,3,'#d5bb79',1);
   panel(x[0]+1,y+1,w-2,h-2,'#365043',5);
   const half=Math.floor(h/2);
   hudStatusCommerce(x[0]+1,y+1,w-2,half-1,3,v.wallet,null,false,null);
   hudStatusCommerce(x[0]+1,y+half,w-2,h-half-1,4,v.power,null,v.powerDanger,null);
   pressShade49(x[0],y,w,h);target(x[0],y,w,h,()=>openSceneDrawer('finance'));
   safeStatusTile(x[1],y,w,h,2,v.door,v.doorRatio,v.doorDanger,()=>openSceneDrawer('door'));
   safeStatusTile(x[2],y,w,h,1,v.hp,v.hpRatio,v.hpDanger,()=>openSceneDrawer('chef'));
   if(overview)safeNavTile(x[3],y,w,h,'回己灶',1,()=>{
    const home=KitchenCameraTouch.returnHome(s,room,mapViews.def,R.trailTravelling(s));if(!home)return;
    closeSceneDrawer();room=home.room;if(home.resetFocus)mapViews.def={session:s};go('workshop');
   });
   else safeNavTile(x[3],y,w,h,'总图',9,()=>{closeSceneDrawer();go('district');});
   safeNavTile(x[4],y,w,h,'暂停',8,()=>{closeSceneDrawer();scenePaused=true;});
  }
  function sceneHeader(title,subtitle,overview=false,lobby=false){""")
    once("fitText(282,42,settledHUD.elapsed,69,14,'#fff4da',650);return;\n  }",
         "fitText(282,42,settledHUD.elapsed,69,14,'#fff4da',650);return;\n  }\n  if(page==='workshop'||page==='district'||page==='mapSelect'){safeDefenseHeader(title,subtitle,overview,lobby);return;}")
    # Pause/lobby modal actions maintain callbacks and labels, only geometry.
    a=s.index(" function pauseOverlay(){");b=s.index(" // A wall foot, sill and door",a)
    assert s[a:b].count("function lobbyOverlay()")==1
    s=s[:a]+""" function pauseOverlay(){
  buttons=[];panel(0,0,360,viewH,'rgba(28,40,32,.68)',0);
  const q=KitchenSafeControls.modal(viewH,safeControlMetrics.hit),{y,h,first,second,third,buttonH}=q;
  panel(20,y+4,320,h,'#20392d',12);panel(20,y,320,h-2,'#bea975',12);panel(23,y+3,314,h-8,'#314c3a',9);
  hudIcon(8,40,y+13,31);fitText(80,y+36,'厨房暂歇',240,23,'#fff1d5',700);
  centerLabel(30,y+61,300,saveNoticeV1()||(roomName(room)+' · '+difficultyLabel47(s)+' · '+s.t+' / 120 秒'),13,'#e4d7b7');
  hallAction46(31,first,298,buttonH,'继续守厨房',()=>{scenePaused=false;},true);
  hallAction46(31,second,143,buttonH,'声音 · '+(s.record.muted?'关':'开'),()=>{s.record.muted=!s.record.muted;},false);
  hallAction46(182,second,147,buttonH,R.trailActive(s)?'厨房巡览':'经典观察',()=>{scenePaused=false;R.trailActive(s)?go('district'):backLive();},false);
  hallAction46(31,third,298,buttonH,'保存并返回标题',()=>{scenePaused=false;go('title');},false);
 }
 function lobbyOverlay(){
  buttons=[];panel(0,0,360,viewH,'rgba(27,41,33,.70)',0);
  const q=KitchenSafeControls.modal(viewH,safeControlMetrics.hit),{y,h,first,second,third,buttonH}=q;
  panel(18,y+3,324,h,'#243a2d',12);panel(17,y,326,h,'#c1a977',12);panel(20,y+3,320,h-6,'#314c3b',9);
  hudIcon(2,35,y+14,32);fitText(75,y+36,'选房菜单',245,23,'#fff1d4',700);
  centerLabel(24,y+65,312,modeName46(mode46())+' · '+difficultyLabel47(s)+' · '+R.chapters[Math.floor(s.map/9)],13,'#dfd7ba');
  hallAction46(31,first,298,buttonH,'继续选房',()=>{lobbyMenu=false;},true);
  if(!s.chapterRun){
   hallAction46(31,second,144,buttonH,'调整玩法',()=>openPrepare46('mapSelect'),false);
   hallAction46(183,second,146,buttonH,'经典设置',()=>{delete s.foyer;delete s.trail;lobbyLast=null;go('seat');},false);
  }else{centerLabel(31,second+buttonH/2+5,298,'本章节规则已固定',14,'#e5d7b5');}
  hallAction46(31,third,298,buttonH,'返回标题',()=>{lobbyLast=null;go('title');},false);
 }
"""+s[b:]
    # The settled page uses its original stage bounds; only active defense.
    once("sceneBottom=viewH-28;pageOffset=liveScene?0:(fullH-640)/2;",
         "sceneBottom=viewH-28;pageOffset=liveScene?0:(fullH-640)/2;\n  safeControlMetrics=readSafeControlMetrics(canvas);if(page==='workshop'||page==='district'||page==='mapSelect')sceneTop=KitchenSafeControls.header(page,R.trailTravelling(s),safeControlMetrics.hit);")
    once("const def=(page==='mapSelect'&&!lobbyMenu||page==='district'&&!sceneDrawer&&!scenePaused);",
         "const def=(page==='mapSelect'&&!lobbyMenu||page==='district'&&!sceneDrawer&&!scenePaused);\n  if(def&&KitchenSafeControls.inRail(x,y,sceneBottom,safeControlMetrics.hit))return null;")
    return source+'\n'+s
