"""Exact independent Stage7 screen adapter, no product/media persistence."""
from hashlib import sha256
BASE='4c11269643c2c7ba2cf5cefc762f72925160bed9f7f5a9c681f8c265cc5e2173'
def adapt_screen(base_screen,module_source,expectedSHA=BASE):
    if sha256(base_screen.encode()).hexdigest()!=expectedSHA:raise ValueError('Expected exact restored Stage7 screen')
    s=base_screen
    def edit(a,b):
        nonlocal s
        if s.count(a)!=1:raise ValueError('Frost anchor changed: '+a[:100])
        s=s.replace(a,b,1)
    edit("const defenseClock=KitchenDefenseClock.create(s);",
         "const defenseClock=KitchenDefenseClock.create(s),frostState=KitchenFrostState8.create();")
    edit("defenseClock.reset(s);",
         "frostState.releaseFlightWait(s);defenseClock.reset(s);")
    edit("  for(const c of cats)defenseBody(c,worlds[c.room],project,undefined,!leaders||!contactActors48.has(c)||leaders.has(c));",
         """  // Ground frost under every cat body; no overdraw of another cat's silhouette.
  const frostEntries=[];
  for(const c of cats){const active=frostState.active(s,c,defenseClock.now());if(active){const p=project(stagedFoot48(c));frostEntries.push({actor:c,x:p.x,y:p.y,size:actorSize48(c,project),source:active.source});}}
  for(const cue of KitchenFrostState8.layout(frostEntries,sceneTop,sceneBottom))KitchenFrostState8.paint(g,cue);
  for(const c of cats)defenseBody(c,worlds[c.room],project,undefined,!leaders||!contactActors48.has(c)||leaders.has(c));""")
    edit("genShot.shotResultMeta=(actor,event,detail)=>{shotContact.bind(flights,actor,event,detail);terminalShotResults.push({actor,detail});};",
         "genShot.shotResultMeta=(actor,event,detail)=>{shotContact.bind(flights,actor,event,detail);frostState.shot(s,actor,event,detail,flights,defenseClock.now());terminalShotResults.push({actor,detail});};")
    edit("""  if(!R.invokeGuardian(s,i,kind))return false;
  guardianFlash={room:i,kind,at:defenseClock.now()};const w=worlds[i];if(kind==='chill'){for(const c of s.cats.filter(c=>c.room===i&&c.stun>0))pulse(1,w.position(c,0),'def',i);}""",
         """  const frostBefore=kind==='chill'?frostState.beforeGuardian(s,i):[];
  if(!R.invokeGuardian(s,i,kind))return false;
  guardianFlash={room:i,kind,at:defenseClock.now()};const w=worlds[i];if(kind==='chill'){for(const c of frostState.guardian(s,i,frostBefore,defenseClock.now()))pulse(1,w.position(c,0),'def',i);}""")
    edit("   if(wasTravelling&&!R.trailTravelling(s)){",
         "   frostState.reconcile(s);\n   if(wasTravelling&&!R.trailTravelling(s)){")
    return module_source+'\n'+s
