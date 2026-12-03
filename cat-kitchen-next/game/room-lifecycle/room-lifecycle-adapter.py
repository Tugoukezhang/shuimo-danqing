"""Independent exact Stage3 screen adapter, original source never written."""
from hashlib import sha256
BASE='2c0f778033857a213b95771c6015432c5458473b77d65f5dae780d8fe0bf6f8a'
def adapt_screen(base_screen,module_source):
    if sha256(base_screen.encode()).hexdigest()!=BASE:raise ValueError('Expected exact Stage3 screen')
    s=base_screen
    def change(a,b):
        nonlocal s
        if s.count(a)!=1:raise ValueError('Lobby lifecycle anchor mismatch: '+a[:130])
        s=s.replace(a,b,1)
    change("const status=live&&id<=cleared?'对局进行中':done?'已通过 · 可重玩':current?'当前章 · 开始挑战':'未解锁 · 先过前章';",
           "const status=live&&id<=cleared?'对局进行中':KitchenRoomLifecycle.sameChapter(s,id)?'待入座 · 继续选房':done?'已通过 · 可重玩':current?'当前章 · 开始挑战':'未解锁 · 先过前章';")
    change("if(open)target(10,y,340,h,()=>{const next=R.startChapter(s,id);if(next){s=next;lobbyLast=null;go('mapSelect');}});",
           "if(open)target(10,y,340,h,()=>{if(KitchenRoomLifecycle.sameChapter(s,id)){lobbyLast=null;go('mapSelect');return;}const next=R.startChapter(s,id);if(next){s=next;lobbyLast=null;go('mapSelect');}});")
    change("hallAction46(31,y+199,298,48,'返回标题',()=>{lobbyLast=null;if(s.chapterRun)s=R.newKitchen(s,s.map,false);go('title');},false);",
           "hallAction46(31,y+199,298,48,'返回标题',()=>{lobbyLast=null;go('title');},false);")
    change("const ledger=s.kitchenJournal||{},live=s.status==='live';",
           "const ledger=s.kitchenJournal||{},live=s.status==='live',locked=KitchenRoomLifecycle.journalLocked(s);")
    change("if(live)panel(x+5,y+5,100,51+tg,'rgba(57,58,47,.15)',3);",
           "if(locked)panel(x+5,y+5,100,51+tg,'rgba(57,58,47,.15)',3);")
    change("if(!live)target(x,y,110,h,()=>{s=R.newKitchen(s,map,s.escort);lobbyLast=null;go('mapSelect');});",
           "if(!locked)target(x,y,110,h,()=>{if(KitchenRoomLifecycle.journalLocked(s))return;s=R.newKitchen(s,map,s.escort);lobbyLast=null;go('mapSelect');});")
    change("live?'对局进行中 · 当前仅供浏览':'点地图进入真实厨房走廊'",
           "live?'对局进行中 · 当前仅供浏览':locked?'选房进行中 · 印记仅供浏览':'点地图进入真实厨房走廊'")
    change("(q.pan||inputGuardStage3.matches(q.press,buttons,xx,yy-pageOffset,s,inputContextStage3()))",
           "(q.pan?KitchenRoomLifecycle.samePan(q.pan,panInfo44(xx,yy-pageOffset)):inputGuardStage3.matches(q.press,buttons,xx,yy-pageOffset,s,inputContextStage3()))")
    return module_source+"\n"+s
