"""Exact textual composition against four-module R50 reconstructed screen.
The parent independently verifies/merges these non-overlapping anchors.
No legacy source or image data is saved."""
import hashlib
BASE='7615204232b7c79eeed451e47bed6df0b6851977dfbf7ec45853e200bb57f3c2'
def adapt_screen(screen,module_source,*,strict=True):
 if strict and hashlib.sha256(screen.encode()).hexdigest()!=BASE:raise ValueError('unexpected four-module baseline')
 if 'const KitchenTerminalTail' in screen:raise ValueError('terminal module already present')
 def replace(old,new):
  nonlocal screen
  if screen.count(old)!=1:raise ValueError('ambiguous terminal anchor '+old[:100])
  screen=screen.replace(old,new,1)
 replace(""" function sceneEnding(){
  if(sceneResultView==='district')district();else workshop();
  resultCard46();
 }""",""" // A receipt is only painted for a pruned actor involved in a real terminal
 // contact or projectile. It never joins s.cats or rank/health/target lists.
 const terminalTail=KitchenTerminalTail.create();
 function terminalReceipt(project){
  if(page!=='ending')return;
  const beat=terminalTail.sample(phase);if(!beat?.active)return;
  for(const item of beat.receipts){
   const c=item.actor,pos=project(item.point),size=actorSize48(c,project);
   const hit=item.kind==='shot'&&beat.elapsed>=item.arrival;
   const age=hit?beat.elapsed-item.arrival:beat.elapsed;
   g.save();if(hit)g.globalAlpha*=Math.max(0,1-age/210);
   body(c.kind,hit?3:item.kind==='contact'?2:0,pos.x,pos.y,size,c.room%2?1:-1,false,
    {age:s.t*1000+beat.elapsed,actionAge:item.kind==='contact'?Math.min(480,beat.elapsed):undefined,hitAge:hit?age:undefined});
   g.restore();
  }
 }
 function sceneEnding(){
  if(sceneResultView==='district')district();else workshop();
  if(terminalTail.sample(phase)?.active){
   // Noninteractive confirmation of the already committed result. Existing
   // result dispatch guard stays at 750ms; no extra gameplay actions.
   buttons=[];panel(80,sceneTop+7,200,24,'rgba(41,62,44,.92)',6);
   centerLabel(80,sceneTop+23,200,'本局已结算 · 末次反馈',12,'#fff0cf');return;
  }
  resultCard46();
 }""")
 replace("   drawFlights(project,.77*z);","   terminalReceipt(project);drawFlights(project,.77*z);")
 replace("   drawFlights(project,1.25);","   terminalReceipt(project);drawFlights(project,1.25);")
 replace("clock-=1000;env.save(s);if(s.status!=='live'){sceneResultView=page;endingAt=now;go('ending');}}}","""clock-=1000;env.save(s);if(s.status!=='live'){sceneResultView=page;endingAt=now;
    if(s.sceneUIVersion===42&&s.workshop)terminalTail.begin(now,page,room,s.cats,contactMarks,contactActors48,flights,c=>stagedFoot48(c,0));
    go('ending');}}}""")
 replace("  last=now;buttons=[];g.save();const v=env.viewport","  if(page==='ending'){const beat=terminalTail.sample(now);if(beat)clock=beat.elapsed;}else terminalTail.clear();\n  last=now;buttons=[];g.save();const v=env.viewport")
 replace("hide(){gesture=null;if(page==='night')go('nightHub');","hide(){gesture=null;terminalTail.clear();if(page==='night')go('nightHub');")
 return module_source+'\n'+screen
