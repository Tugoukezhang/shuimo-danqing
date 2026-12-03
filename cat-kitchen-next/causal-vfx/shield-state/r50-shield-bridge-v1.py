"""Strict Stage7 adapter for persistent, room-scoped protection status."""
import hashlib

def adapt_screen(screen,module_source):
    # Composition applies only exact original anchor; other independent
    # adapters may prepend modules and edit unrelated functions.
    old="""  const obstacles=combatLabelObstacles(cats,project,local);
  for(const v of KitchenCombatLabels.layout(labels,obstacles,[4,sceneTop+3,352,Math.max(18,sceneBottom-sceneTop-6)])){if(v.label.role==='doorHp')combatDoorLabel=v;else paintCombatLabel(v.label,v.rect);}"""
    new="""  const obstacles=combatLabelObstacles(cats,project,local);
  const placedProtection8=KitchenCombatLabels.layout(labels,obstacles,[4,sceneTop+3,352,Math.max(18,sceneBottom-sceneTop-6)]);
  for(const v of placedProtection8){if(v.label.role==='doorHp')combatDoorLabel=v;else paintCombatLabel(v.label,v.rect);}
  paintRoomProtection8(project,obstacles,placedProtection8);"""
    helper=""" function paintRoomProtection8(project,obstacles,placed){
  if((page!=='workshop'&&page!=='district')||s.status!=='live'||R.trailTravelling(s))return;
  const occupied=obstacles.map(o=>o.rect).concat(placed.map(v=>v.rect));
  const clip=[0,sceneTop,360,sceneBottom-sceneTop];
  g.save();g.font='600 12px sans-serif';
  for(let i=0;i<worlds.length;i++){
   const r=s.rooms[i],w=worlds[i],a=project(w),b=project({x:w.x+w.w,y:w.y+w.h});
   const tokens=KitchenProtectionState.read(s,r,R.trailRoomActive(s,i),R.levels);
   if(!tokens.length)continue;
   const v=KitchenProtectionState.place(tokens,[a.x,a.y,b.x-a.x,b.y-a.y],clip,occupied,t=>g.measureText(t).width);
   if(v){KitchenProtectionState.paint(g,v,panel);occupied.push(v.rect);}
  }
  g.restore();
 }
"""
    assert screen.count(old)==1, 'protection exact layout anchor'
    anchor=' function defenseCrowd48(project){'
    assert screen.count(anchor)==1
    # Original layout and drawing order of existing labels are unchanged.
    return module_source+'\n'+screen.replace(old,new,1).replace(anchor,helper+anchor,1)
