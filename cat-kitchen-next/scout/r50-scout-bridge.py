"""Text-only independent original R50 scout presentation adapter.
No old patch dependency, no media persistence, no rule/foot changes."""
from pathlib import Path
import hashlib
BASE_SCREEN_SHA256="e3c99183b6fd6ec7b10d72ccedab94d2af8b753f13d1fce7d60c4912355dd7f7"
def compose_screen(base_screen:str,scout_source:str)->str:
    if hashlib.sha256(base_screen.encode()).hexdigest()!=BASE_SCREEN_SHA256:
        raise ValueError("Review the adapter for a changed baseline")
    def edit(a,b):
        nonlocal base_screen
        if base_screen.count(a)!=1:raise ValueError("R50 scout anchor not unique")
        base_screen=base_screen.replace(a,b,1)
    edit(" function drawTrailScout45(point,project,size,moving,age,dx=0,dy=0,label=true){",
         """ const scoutOrientation=KitchenScoutTrace.create();
 function drawTrailScout45(point,project,size,moving,age,dx=0,dy=0,label=true,facing=1){""")
    edit("  body('橘猫',moving?1:0,p.x,p.y,size,1,moving,{age});",
         "  body('橘猫',moving?1:0,p.x,p.y,size,facing,moving,{age});")
    edit("if(cp)drawTrailScout45(cp,project,Math.min(62,36*z),f.chaser?.at!==f.chaser?.next,f.time*1000,close?33:0,close?5:0);",
         """if(cp){const heading=scoutOrientation.lobby(s,f.chaser,activeLayout.nodes);
     drawTrailScout45(cp,project,Math.min(62,36*z),heading.moving,f.time*1000,close?33:0,close?5:0,true,heading.face);}""")
    edit("if(scout){const v=project(scout);actors.push({y:v.y,draw:()=>drawTrailScout45(scout,project,Math.min(65,36*z),true,s.t*1000+clock,0,0,false)});}",
         """if(scout){const v=project(scout),heading=scoutOrientation.travel(s,s.trail.scout,f,activeLayout.nodes,scout);
   actors.push({y:v.y,draw:()=>drawTrailScout45(scout,project,Math.min(65,36*z),heading.moving,s.t*1000+clock,0,0,false,heading.face)});}""")
    return scout_source+"\n"+base_screen
def compose_entry(root:Path,scout_source:str)->str:
    raw=(root/"wechat/screen.js").read_text()
    entry=(root/"play.html").read_text()
    if entry.count(raw)!=1:raise ValueError("Exact original entry mismatch")
    return entry.replace(raw,compose_screen(raw,scout_source),1)
