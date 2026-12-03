"""Independent exact stage2 screen adapter. Does not write composed source."""
import hashlib

BASE='864898d9a67344ad5076b1e00cccc057f96ee8ab43857efb9d82c8ac572d68d7'
def replace_once(s,a,b):
    if s.count(a)!=1:raise ValueError("Anchor count mismatch: "+a[:120])
    return s.replace(a,b,1)
def adapt_screen(base_screen,module_source):
    if hashlib.sha256(base_screen.encode()).hexdigest()!=BASE:raise ValueError("Incorrect stage2 baseline")
    s=base_screen
    s=replace_once(s,
      " function dispatchTap(x,y){y-=pageOffset;if(page==='ending'&&phase-endingAt<750)return;const b=buttons.find(b=>b.hit?b.hit(x,y):x>=b.x&&x<b.x+b.w&&y>=b.y&&y<b.y+b.h)||buttons.find(b=>!b.hit&&x>=b.x-2&&x<b.x+b.w+2&&y>=b.y-3&&y<b.y+b.h+3);if(b){const prev=s,beforePage=page,beforeRoom=room,drawer=sceneDrawer?{...sceneDrawer}:null,wallet=s.rooms[s.player]?.food;",
      """ // Snapshot only action-choice state, not ticking clocks or ordinary resource income.
 function inputContextStage3(){
  const r=s.rooms[room],item=sceneDrawer&&r?.slots[sceneDrawer.slot];
  return JSON.stringify([page,pageOffset,viewH,room,slot,detail,origin,s.status,s.player,s.map,s.record.outfit,
   selectedGroup,filterReturn,devicePage,catPage,bookCats,wardrobePage,wardrobePose,wardrobeReturn46,
   prepare46,prepareReturn46,chapterPage,toolChoice,journalChapter,realtimePick,nightTierChoice47,nightChoice46,
   nightPaused,s.night?.result,s.night?.kind,s.night?.zoom,s.raid?.result,
   chosen,groupName,shelf,showGroups,sceneDrawer,scenePaused,lobbyMenu,guideOnly,s.debt,
   sceneDrawer&&[r?.hp>0,r?.door>0,r?.stove,item?.type,item?.level,item?.patrol,item?.coil]]);
 }
 function dispatchTap(x,y){y-=pageOffset;if(page==='ending'&&phase-endingAt<750)return;const b=inputGuardStage3.pick(buttons,x,y,!!panInfo44(x,y));if(b){const prev=s,beforePage=page,beforeRoom=room,drawer=sceneDrawer?{...sceneDrawer}:null,wallet=s.rooms[s.player]?.food;
  // A callback may close, classify, page, or otherwise mutate the same view.
  // Discard the previous frame's targets before invoking it, even if page is unchanged.
  buttons=[];""")
    s=replace_once(s,
      " function pointerStart44(x,y){const local=y-pageOffset;gesture={x,y,lastX:x,lastY:y,page,dragged:false,pan:panInfo44(x,local)};}",
      """ function pointerStart44(x,y){const local=y-pageOffset,pan=panInfo44(x,local);gesture={x,y,lastX:x,lastY:y,page,dragged:false,pan,
  press:pan?null:inputGuardStage3.capture(buttons,x,local,s,inputContextStage3())};}""")
    s=replace_once(s,
      " function pointerEnd44(x,y){const q=gesture;if(!q)return;if(Number.isFinite(x)&&Number.isFinite(y))pointerMove44(x,y);gesture=null;if(!q.dragged&&q.page===page)dispatchTap(Number.isFinite(x)?x:q.x,Number.isFinite(y)?y:q.y);}",
      """ function pointerEnd44(x,y){const q=gesture;if(!q)return;if(Number.isFinite(x)&&Number.isFinite(y))pointerMove44(x,y);gesture=null;
  const xx=Number.isFinite(x)?x:q.x,yy=Number.isFinite(y)?y:q.y;
  if(!q.dragged&&q.page===page&&(q.pan||inputGuardStage3.matches(q.press,buttons,xx,yy-pageOffset,s,inputContextStage3())))dispatchTap(xx,yy);}""")
    return module_source+"\n"+s
