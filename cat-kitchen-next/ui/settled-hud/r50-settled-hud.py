"""Independent scene-header and scene-hint guards, exact stage2 only."""
import hashlib
BASE='864898d9a67344ad5076b1e00cccc057f96ee8ab43857efb9d82c8ac572d68d7'

def adapt_screen(old,source):
    if hashlib.sha256(old.encode()).hexdigest()!=BASE:raise ValueError('Unexpected settled HUD base')
    def once(anchor,added):
        nonlocal old
        if old.count(anchor)!=1:raise ValueError('Non-unique HUD anchor')
        old=old.replace(anchor,anchor+added,1)
    once(' function sceneHeader(title,subtitle,overview=false,lobby=false){\n',"""  const settledHUD=KitchenSettledHud.summary(page,s,R.trailTravelling(s));
  if(settledHUD){
   panel(0,0,360,sceneTop,'#304a3b',1);panel(0,sceneTop-2,360,2,'#c6aa78',1);
   fitText(10,20,settledHUD.title,155,18,'#fff4da',700);
   fitText(246,20,settledHUD.record,102,15,'#e8dcc0',650);
   fitText(10,42,settledHUD.detail,248,14,'#fff4da',650);
   fitText(282,42,settledHUD.elapsed,69,14,'#fff4da',650);return;
  }
""")
    once(' function sceneHint(r=null,foe=null,lobby=false){\n',"""  const settledHint=KitchenSettledHud.summary(page,s,R.trailTravelling(s));
  if(settledHint){
   panel(0,sceneBottom,360,viewH-sceneBottom,'#354c3d',1);
   panel(0,sceneBottom,360,1,'#b4996c',1);hudIcon(7,7,sceneBottom+3,23);
   fitText(35,sceneBottom+19,settledHint.footer,315,13,'#fff2d4',650);return;
  }
""")
    return source+'\n'+old
