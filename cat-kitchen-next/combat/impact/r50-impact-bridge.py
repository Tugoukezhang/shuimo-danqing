"""New exact four-module R50 screen adapter. Source is returned in memory.
Requires the independently reviewed post-contact rule callback contract.
No source/asset IO, no legacy contact or serialized rule mutation.
"""
import hashlib
BASE_SCREEN_SHA256="7615204232b7c79eeed451e47bed6df0b6851977dfbf7ec45853e200bb57f3c2"

def adapt_screen(base_screen:str,module_source:str)->str:
    if hashlib.sha256(base_screen.encode()).hexdigest()!=BASE_SCREEN_SHA256:
        raise ValueError("Re-review impact adapter for changed screen baseline")
    def edit(old,new):
        nonlocal base_screen
        if base_screen.count(old)!=1:
            raise ValueError("Impact anchor not unique: "+old[:100])
        base_screen=base_screen.replace(old,new,1)
    edit(" let contactMarks=[],contactActors48=new Set();",
         """ let contactMarks=[],contactActors48=new Set();
 const impactLedger=KitchenImpactLead.create();
 function useLiveImpact(){return s.status==='live'&&(page==='workshop'||page==='district');}
 function impactGroups(){return useLiveImpact()?impactLedger.physicalGroups(s,s.t):[];}
 function impactGroup(i,target){return impactGroups().find(v=>v.room===i&&v.target===target);}
 function impactPoint(i,target){return target==='chef'?worlds[i].chef:worlds[i].gate;}""")
    edit("const lunge=pose===2&&!walking&&motion.actionAge!==undefined?",
         "const lunge=pose===2&&!walking&&motion.actionAge!==undefined&&motion.contactLead!==false?")
    edit("function defenseBody(c,w,project,size=actorSize48(c,project)){",
         "function defenseBody(c,w,project,size=actorSize48(c,project),contactLead=true){")
    # Only the defenseBody occurrence has the exact clock/age argument form.
    edit("dodge,fog:!!c.fog});\n }\n function defenseRank48",
         "dodge,fog:!!c.fog,contactLead});\n }\n function defenseRank48")
    edit("  for(const c of cats)defenseBody(c,worlds[c.room],project);",
         """  let leaders=null;
  if(useLiveImpact()&&contactActors48.size){
   const eligible=new Set(cats),visible=p=>p.x>=0&&p.x<=360&&p.y>=sceneTop&&p.y<=sceneBottom;
   const result=KitchenImpactLead.choose(impactGroups(),
    (i,target)=>{const p=project(impactPoint(i,target));return visible(p)?p:null;},
    c=>{const p=project(stagedFoot48(c,KitchenImpactLead.CONTACT_MS/1000));return visible(p)?p:null;},
    c=>eligible.has(c)&&!c.walk&&!(c.entryStep&&!c.inside));
   leaders=new Set([...result.values()].map(v=>v.record.actor));
  }
  for(const c of cats)defenseBody(c,worlds[c.room],project,undefined,!leaders||!contactActors48.has(c)||leaders.has(c));""")
    # Ordinary orange/long-tongue hits set skillAt in old saves. Only an
    # actual present-session contact can animate those ordinary hit markers.
    edit("function combatPose(c,legacy,attack=false){",
         "function combatPose(c,legacy,attack=false,ignoreOrdinaryMarker=false){")
    edit("if((c.skillAt===s.t||attack)&&clock<500)return 2;",
         "if((!ignoreOrdinaryMarker&&c.skillAt===s.t||attack)&&clock<500)return 2;")
    edit("  const pose=combatPose(c,c.walk?0:2,attack);",
         """  const ordinaryMarker=useLiveImpact()&&(c.kind==='橘猫'||c.kind==='长舌猫');
  const pose=combatPose(c,c.walk?0:2,attack,ordinaryMarker);""")
    edit("actionAge:attack||c.skillAt===s.t?Math.min(480,clock):undefined,hitAge:c.hitAt===s.t?",
         "actionAge:attack||!ordinaryMarker&&c.skillAt===s.t?Math.min(480,clock):undefined,hitAge:c.hitAt===s.t?")
    edit("if(!running.includes(page)||!running.includes(p))clock=0;",
         "if(!running.includes(page)||!running.includes(p)){clock=0;if(p!=='ending'){impactLedger.begin(null,-1);contactActors48.clear();}}")
    edit("genShot.actorMeta=true;genShot.contactMeta=actor=>contactActors48.add(actor);",
         """genShot.actorMeta=true;genShot.contactMeta=actor=>contactActors48.add(actor);
 genShot.contactResultMeta=(actor,mark,detail)=>impactLedger.receive(actor,mark,detail);""")
    edit("contactActors48.clear();R.second(s,genShot);",
         "contactActors48.clear();impactLedger.begin(s,s.t+1);R.second(s,genShot);impactLedger.seal();")
    edit("   for(const contact of contactMarks){const w=worlds[contact.room];pulse(contact.target==='shield'?2:6,contact.target==='chef'?w.chef:w.gate,'def',contact.room,120);}",
         """   // The world scenes use only actual post-commit events on the paused
   // simulation clock. Legacy HUD/terminal handling remains independent.
   if(!useLiveImpact())for(const contact of contactMarks){const w=worlds[contact.room];pulse(contact.target==='shield'?2:6,contact.target==='chef'?w.chef:w.gate,'def',contact.room,120);}""")
    edit("""   const pt=project(e.point);spriteFX(e.cell,pt.x,pt.y,size*e.gain,(phase-e.at)/560);
  }
 }""",
         """   const pt=project(e.point);spriteFX(e.cell,pt.x,pt.y,size*e.gain,(phase-e.at)/560);
  }
  if(domain==='def'&&useLiveImpact()){
   const age=KitchenImpactLead.pulseAge(clock);
   if(age!==null)for(const group of impactGroups()){
    if(onlyRoom>=0&&group.room!==onlyRoom)continue;
    const pt=project(impactPoint(group.room,group.target));
    if(group.hit)spriteFX(6,pt.x,pt.y,size,age);
    if(group.shield)spriteFX(2,pt.x,pt.y,size,age);
   }
  }
 }""")
    edit("if(!r.hp||contactMarks.some(v=>v.room===roomId&&v.target==='chef')&&age>=120&&age<540)return 2;",
         """const actual=useLiveImpact(),contact=actual?!!impactGroup(roomId,'chef')?.hit:contactMarks.some(v=>v.room===roomId&&v.target==='chef');
  if(!r.hp||contact&&age>=(actual?KitchenImpactLead.CONTACT_MS:120)&&age<(actual?KitchenImpactLead.CONTACT_MS+420:540))return 2;""")
    edit("""  const r=source,age=Math.max(0,Math.min(1,clock/1000));
  const flash=r.doorHitAt===s.t?1-age:0,rebuild=r.rebuiltAt===s.t?1-age:0;""",
         """  const r=source,age=Math.max(0,Math.min(1,clock/1000));
  const actual=source===s.rooms[i]&&useLiveImpact(),doorGroup=actual?impactGroup(i,'door'):null;
  const paintedDoor=actual?KitchenImpactLead.doorDisplay(doorGroup,r.door,clock):r.door;
  if(actual)closed=paintedDoor>0;
  const contactAge=clock-KitchenImpactLead.CONTACT_MS;
  const flash=actual?(doorGroup?.hit&&contactAge>=0?Math.max(0,1-contactAge/KitchenImpactLead.LIFE_MS):0):r.doorHitAt===s.t?1-age:0,
   rebuild=r.rebuiltAt===s.t?1-age:0;""")
    edit("shake=Math.sin(age*Math.PI*5)*flash*zoom*1.1;",
         "shake=actual?(doorGroup?.hit?sign*KitchenImpactLead.rebound(clock)*zoom*1.1:0):Math.sin(age*Math.PI*5)*flash*zoom*1.1;")
    edit("gateArt(closed?(r.door<=36?1:0):2,b.x-leaf+shake,b.y+9*zoom-doorH,2*leaf,doorH)",
         "gateArt(closed?(paintedDoor<=36?1:0):2,b.x-leaf+shake,b.y+9*zoom-doorH,2*leaf,doorH)")
    edit("10*zoom,2*gap,r.door<=36?'#a66a4c':'#96673d',2);",
         "10*zoom,2*gap,paintedDoor<=36?'#a66a4c':'#96673d',2);")
    edit("if(r.door<=36){g.strokeStyle='#67412c';",
         "if(paintedDoor<=36){g.strokeStyle='#67412c';")
    edit("  if(zoom>1&&(flash||rebuild||r.brokenAt===s.t)){",
         "  if(zoom>1&&(flash||rebuild||!actual&&r.brokenAt===s.t)){")
    return module_source+"\n"+base_screen
