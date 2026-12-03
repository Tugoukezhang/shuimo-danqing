"""Exact anchored R50 night leaf presentation changes; no art writes."""
import hashlib
RAW='e3c99183b6fd6ec7b10d72ccedab94d2af8b753f13d1fce7d60c4912355dd7f7'
COMBINED='7615204232b7c79eeed451e47bed6df0b6851977dfbf7ec45853e200bb57f3c2'
def adapt_screen(screen,module_source):
    if hashlib.sha256(screen.encode()).hexdigest() not in (RAW,COMBINED):
        raise ValueError('Unexpected R50 screen revision')
    def edit(a,b):
        nonlocal screen
        if screen.count(a)!=1:raise ValueError('Anchor mismatch: '+a[:90])
        screen=screen.replace(a,b,1)
    a=screen.index(' function nightGateDepth48(');b=screen.index(' function nightGateContact48(',a)
    expected=""" function nightGateDepth48(n,p,project,z){
  // The actual door leaf is in front only while the cat's feet have crossed
  // from the gate into its interior side. Outside attackers remain readable.
  for(let i=0;i<4;i++){
   const w=worlds[i],r=n.rooms[i],gate=w.gate,inside=i%2?p.x>gate.x+.6:p.x<gate.x-.6;
   if(!inside||Math.abs(p.x-gate.x)>15||Math.abs(p.y-gate.y)>10||r.door<=0)continue;
   const b=project(gate),leaf=z*10;gateArt(r.door<=36?1:0,b.x-leaf,b.y-19*z,2*leaf,28*z);
  }
 }
"""
    if screen[a:b]!=expected:raise ValueError('Unexpected old night depth routine')
    screen=screen[:a]+""" function nightGateDepth48(deferredLeaves){
  // Paint the exact original leaf once, in front only on real crossings.
  for(const paintLeaf of deferredLeaves)paintLeaf();
 }
"""+screen[b:]
    edit('const picks=[],actors=[],nightLabels48=[],deviceSize=', 'const picks=[],actors=[],nightLabels48=[],deferredLeaves=[],deviceSize=')
    edit('   wall(i,project,scale,r.door>0,r);',"""   const inFront=KitchenDoorDepth.foreground({door:r.door,gate:w.gate,interiorX:w.x+w.w/2,gateNode:3+i,pantryNode:7+i},{at:n.at,next:n.next,root:p});
   wall(i,project,scale,r.door>0,r,inFront?deferredLeaves:null);""")
    edit('  nightGateDepth48(n,p,project,scale);','  nightGateDepth48(deferredLeaves);')
    edit(' function wall(i,project,zoom,closed,source=s.rooms[i]){',' function wall(i,project,zoom,closed,source=s.rooms[i],deferLeaf=null){')
    # Keep every gate descriptor and fallback calculation identical. Only
    # the single leaf's painting callback may move within this frame.
    edit('  if(!gateArt(closed?(r.door<=36?1:0):2,b.x-leaf+shake,b.y+9*zoom-doorH,2*leaf,doorH)){',
         '  const paintLeaf=()=>{if(!gateArt(closed?(r.door<=36?1:0):2,b.x-leaf+shake,b.y+9*zoom-doorH,2*leaf,doorH)){')
    edit("  }\n  if(zoom>1&&(flash||rebuild||r.brokenAt===s.t)){",
         "  }};\n  if(closed&&deferLeaf)deferLeaf.push(paintLeaf);else paintLeaf();\n  if(zoom>1&&(flash||rebuild||r.brokenAt===s.t)){")
    edit(' function trailTravelActors45(project,z){',' function trailTravelActors45(project,z,deferredLeaves=[],deferredGate=null){')
    edit("   actors.push({y:v.y,draw:()=>{const size=Math.min(75,40*z),hurt=tr.hitAt===s.t&&clock<480,moving=",
         """   // Same real feet; just a local layer key when a public scout is
   // actually by the outside of this deferred gate.
   const depthY=deferredLeaves.length&&KitchenDoorDepth.nearOutsideScout(deferredGate,scout)?Math.min(v.y,project(scout).y):v.y;
   actors.push({y:depthY,draw:()=>{const size=Math.min(75,40*z),hurt=tr.hitAt===s.t&&clock<480,moving=""")
    edit("chefMotion(hurt?2:1,v.x,v.y,size,s.record.outfit||0,'walk',s.t*1000+clock,1,moving);if(hurt)",
         "chefMotion(hurt?2:1,v.x,v.y,size,s.record.outfit||0,'walk',s.t*1000+clock,1,moving);for(const paintLeaf of deferredLeaves)paintLeaf();if(hurt)")
    edit("  const trail=R.trailActive(s),travelling=R.trailTravelling(s),project=overviewCamera(),z=project.z;",
         """  const trail=R.trailActive(s),travelling=R.trailTravelling(s),project=overviewCamera(),z=project.z;
  const fraction=Math.min(1,clock/1000),travel=travelling?s.trail.travel:null,travelRoot=travel?R.retreatPosition(s,fraction):null,deferredLeaves=[];
  let deferredGate=null;""")
    edit("    const {x,y,w,h}=roomOnCamera(i,project);wall(i,project,z,r.door>0);",
         """    const {x,y,w,h}=roomOnCamera(i,project);
    const world=worlds[i],leaf={door:r.door,gate:world.gate,interiorX:world.x+world.w/2,pantry:activeLayout.nodes[7+i]};
    const front=travel&&KitchenDoorDepth.traceForeground(leaf,{root:travelRoot,trace:travel.trace,fraction});
    if(front)deferredGate=leaf;
    wall(i,project,z,r.door>0,r,front?deferredLeaves:null);""")
    edit("   if(trail)trailTravelActors45(project,z);","   if(trail)trailTravelActors45(project,z,deferredLeaves,deferredGate);")
    return module_source+'\n'+screen
