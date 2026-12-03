"""Explicit dependency link after independently merged impact and terminal modules."""
import hashlib

def adapt_link(screen, module_source, expected_base_sha):
    if hashlib.sha256(screen.encode()).hexdigest()!=expected_base_sha:
        raise ValueError("Unexpected combined screen before terminal link")
    def edit(old,new):
        nonlocal screen
        if screen.count(old)!=1:
            raise ValueError("Terminal contact link anchor mismatch: "+old[:80])
        screen=screen.replace(old,new,1)
    edit(" const impactLedger=KitchenImpactLead.create();",
         " const impactLedger=KitchenImpactLead.create();\n const terminalContactFeet=new Map();let terminalShotResults=[];")
    edit(" function useLiveImpact(){return s.status==='live'&&(page==='workshop'||page==='district');}",
         """ function useLiveImpact(){
  const tailActive=page==='ending'&&!!terminalTail.sample(phase)?.active;
  return KitchenTerminalImpactLink.worldImpact(page,s.status,impactLedger.has(s,s.t),tailActive);
 }""")
    edit("genShot.contactResultMeta=(actor,mark,detail)=>impactLedger.receive(actor,mark,detail);",
         """genShot.contactResultMeta=(actor,mark,detail)=>{
  if(impactLedger.receive(actor,mark,detail)){
   const foot=stagedFoot48(actor,0);
   if(Number.isFinite(foot?.x)&&Number.isFinite(foot?.y))
    terminalContactFeet.set(actor,Object.freeze({x:foot.x,y:foot.y}));
  }
 };
 genShot.shotResultMeta=(actor,event,detail)=>terminalShotResults.push({actor,detail});""")
    edit("contactActors48.clear();impactLedger.begin(s,s.t+1);R.second(s,genShot);impactLedger.seal();",
         "contactActors48.clear();terminalContactFeet.clear();terminalShotResults=[];impactLedger.begin(s,s.t+1);R.second(s,genShot);impactLedger.seal();")
    edit("impactLedger.begin(null,-1);contactActors48.clear();",
         "impactLedger.begin(null,-1);contactActors48.clear();terminalContactFeet.clear();terminalShotResults=[];")
    edit("terminalTail.begin(now,page,room,s.cats,contactMarks,contactActors48,flights,c=>stagedFoot48(c,0));",
         """terminalTail.begin(now,page,room,s.cats,contactMarks,contactActors48,
     KitchenTerminalImpactLink.actualFlights(flights,terminalShotResults,s.t),
     c=>KitchenTerminalImpactLink.capturedPoint(terminalContactFeet,c,a=>stagedFoot48(a,0)),
     impactLedger.records(s,s.t));""")
    edit("if(!r.hp||contact&&age>=(actual?KitchenImpactLead.CONTACT_MS:120)",
         """const shownHp=actual?KitchenTerminalImpactLink.presentedHealth(impactGroup(roomId,'chef'),r.hp,age,KitchenImpactLead.CONTACT_MS):r.hp;
  if(!shownHp||contact&&age>=(actual?KitchenImpactLead.CONTACT_MS:120)""")
    edit("hitAge:hit?age:undefined});\n   g.restore();",
         "hitAge:hit?age:undefined,contactLead:false});\n   g.restore();")
    return module_source+"\n"+screen
