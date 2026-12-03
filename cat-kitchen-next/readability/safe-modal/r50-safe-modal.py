"""Strict Stage8 pause/lobby modal geometry only; preserve live world exactly."""
import hashlib
BASE='cac63b638232446a222f5ea40df67808646115359d0267b98820f961fe5ff03b'
def adapt_screen(old,source,expectedSHA=BASE):
    assert hashlib.sha256(old.encode()).hexdigest()==expectedSHA
    a=old.index(" function pauseOverlay(){");b=old.index(" // A wall foot, sill and door",a)
    assert old[a:b].count("function lobbyOverlay()")==1
    body=""" const readSafeModalMetrics=KitchenSafeModal.createMetrics();
 function pauseOverlay(){
  buttons=[];panel(0,0,360,viewH,'rgba(28,40,32,.68)',0);
  const q=KitchenSafeModal.modal(viewH,readSafeModalMetrics(canvas).hit),{y,h,first,second,third,buttonH}=q;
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
  const q=KitchenSafeModal.modal(viewH,readSafeModalMetrics(canvas).hit),{y,h,first,second,third,buttonH}=q;
  panel(18,y+3,324,h,'#243a2d',12);panel(17,y,326,h,'#c1a977',12);panel(20,y+3,320,h-6,'#314c3b',9);
  hudIcon(2,35,y+14,32);fitText(75,y+36,'选房菜单',245,23,'#fff1d5',700);
  centerLabel(24,y+65,312,modeName46(mode46())+' · '+difficultyLabel47(s)+' · '+R.chapters[Math.floor(s.map/9)],13,'#dfd7ba');
  hallAction46(31,first,298,buttonH,'继续选房',()=>{lobbyMenu=false;},true);
  if(!s.chapterRun){
   hallAction46(31,second,144,buttonH,'调整玩法',()=>openPrepare46('mapSelect'),false);
   hallAction46(183,second,146,buttonH,'经典设置',()=>{delete s.foyer;delete s.trail;lobbyLast=null;go('seat');},false);
  }else{centerLabel(31,second+buttonH/2+5,298,'本章节规则已固定',14,'#e5d7b5');}
  hallAction46(31,third,298,buttonH,'返回标题',()=>{lobbyLast=null;go('title');},false);
 }
"""
    # Modal-only replacement; all other source bytes identical.
    return source+'\n'+old[:a]+body+old[b:]
