"""Independent checkpoint-local screen adapter; never serializes media.
Requires precisely the four-module checkpoint cc71c2eb's composed screen.
"""
import hashlib
BASE_SHA256 = "7615204232b7c79eeed451e47bed6df0b6851977dfbf7ec45853e200bb57f3c2"
MODULE_SHA256 = "72c3495b281ce6906b483041001eed12e9623d719e3bc9e4669595f4a21612f3"

OLD = """   f.mates.forEach((p,i)=>{if(f.time>=(trail ? .8+.8*i : 1.5+1.5*i))runnerChef(p,Math.min(65,31*z),i+1,f.time*1000+i*110,project);});
   const [px,py]=runnerPos(f.player),v=project({x:px,y:py});runnerChef(f.player,Math.min(75,40*z),s.record.outfit||0,f.time*1000,project);
   if(!trail)txt(v.x-7,v.y-37,'我',13,'#fff5cc');
   else{const cp=R.trailLobbyPosition(s,'chaser'),c=cp?project(cp):null,close=!!c&&Math.hypot(c.x-v.x,c.y-v.y)<54;
    if(cp){const heading=scoutOrientation.lobby(s,f.chaser,activeLayout.nodes);
     drawTrailScout45(cp,project,Math.min(62,36*z),heading.moving,f.time*1000,close?33:0,close?5:0,true,heading.face);}
    trailBadge45(v,Math.min(75,40*z),'我', '#38694b',close?-32:0,close?-13:0,34);trailPlayerRing45(v,Math.min(75,40*z));
   }"""
NEW = """   // Grounded runners can pass one another. Paint their actual floor-Y order.
   // Entries are inserted in the existing role order for exact Y ties.
   const depthQueue=[];
   const enqueueRunner=(actor,size,outfit,age)=>{
    const [x,y]=runnerPos(actor),foot=project({x,y});
    depthQueue.push({footY:foot.y,paint:()=>runnerChef(actor,size,outfit,age,project)});
    return foot;
   };
   f.mates.forEach((p,i)=>{if(f.time>=(trail ? .8+.8*i : 1.5+1.5*i))enqueueRunner(p,Math.min(65,31*z),i+1,f.time*1000+i*110);});
   const v=enqueueRunner(f.player,Math.min(75,40*z),s.record.outfit||0,f.time*1000);
   const cp=trail?R.trailLobbyPosition(s,'chaser'):null;
   const c=cp?project(cp):null,close=!!c&&Math.hypot(c.x-v.x,c.y-v.y)<54;
   if(cp){
    const heading=scoutOrientation.lobby(s,f.chaser,activeLayout.nodes),size=Math.min(62,36*z);
    depthQueue.push({footY:c.y,paint:()=>drawTrailScout45(cp,project,size,heading.moving,f.time*1000,0,0,false,heading.face)});
   }
   KitchenLobbyDepth.paint(depthQueue);
   if(!trail)txt(v.x-7,v.y-37,'我',13,'#fff5cc');
   else{
    // Existing foot-in-stage guard is stricter than the scout's body margin.
    // Paint the original markers once, only after all bodies are in depth order.
    if(c)trailBadge45(c,Math.min(62,36*z),'闻香猫','#87543b',close?33:0,close?5:0,58);
    trailBadge45(v,Math.min(75,40*z),'我', '#38694b',close?-32:0,close?-13:0,34);trailPlayerRing45(v,Math.min(75,40*z));
   }"""

def adapt_screen(base_screen: str, module_source: str) -> str:
    if hashlib.sha256(base_screen.encode()).hexdigest() != BASE_SHA256:
        raise ValueError("Review depth adapter for a different composed checkpoint")
    if hashlib.sha256(module_source.encode()).hexdigest() != MODULE_SHA256:
        raise ValueError("Depth module revision differs from tested source")
    if base_screen.count(OLD) != 1:
        raise ValueError("Exact four-module lobby presentation anchor not unique")
    return module_source + "\n" + base_screen.replace(OLD, NEW, 1)
