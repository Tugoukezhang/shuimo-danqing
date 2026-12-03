"""Strict Stage7 world-only bounded production visual adapter."""
import hashlib
BASE='4c11269643c2c7ba2cf5cefc762f72925160bed9f7f5a9c681f8c265cc5e2173'
def adapt_screen(old,source,expectedSHA=BASE):
    assert hashlib.sha256(old.encode()).hexdigest()==expectedSHA
    s=old
    def once(a,b):
        nonlocal s
        assert s.count(a)==1,(a,s.count(a))
        s=s.replace(a,b,1)
    once("const defenseClock=KitchenDefenseClock.create(s);","const defenseClock=KitchenDefenseClock.create(s);\n   const productionFlow=KitchenProductionPresentation.create();")
    once("defenseClock.reset(s);","productionFlow.clear();defenseClock.reset(s);")
    once("genShot.actorMeta=true;genShot.contactMeta=actor=>contactActors48.add(actor);",
         "genShot.actorMeta=true;genShot.contactMeta=actor=>contactActors48.add(actor);\n  genShot.productionResultMeta=detail=>productionFlow.receive(detail,defenseClock.now());")
    # Paint on floor behind facilities / actors / existing labels, never as
    # screen overlay. Small shape, color+shape, no quantity text.
    once("function guardianCastArt(roomId,project,scale=1){", """function productionFlowMark(kind,x,y,size,age,shortage){
   if(age<0||age>=1)return;
   const alpha=Math.min(1,age*12)*(1-age)*.74;
   g.save();g.globalAlpha*=alpha;g.translate(x,y);
   g.lineCap='round';g.lineJoin='round';g.lineWidth=1.25;
   if(kind==='power'||kind==='powerShort'){
    g.strokeStyle=shortage?'#d6b77c':'#a1cfda';g.fillStyle='#557f82';g.beginPath();
    g.moveTo(0,-size*.38);g.lineTo(size*.43,0);g.lineTo(0,size*.38);g.lineTo(-size*.43,0);g.closePath();g.stroke();
    if(kind==='power'){g.globalAlpha*=.82;g.fill();}
    if(shortage){g.beginPath();g.moveTo(-size*.25,size*.2);g.lineTo(size*.25,-size*.2);g.stroke();}
   }else if(kind==='send'||kind==='receive'){
    g.strokeStyle='#e2bf7a';const sign=kind==='send'?1:-1;g.beginPath();
    g.moveTo(-size*.40,-sign*size*.16);g.lineTo(0,sign*size*.18);g.lineTo(size*.40,-sign*size*.16);g.stroke();
    g.beginPath();g.moveTo(-size*.26,-sign*size*.42);g.lineTo(0,-sign*size*.18);g.lineTo(size*.26,-sign*size*.42);g.stroke();
   }else{
    g.strokeStyle=['garden','greenhouse','apiary'].includes(kind)?'#acc58c':'#dbba79';
    g.fillStyle='#b69a57';g.beginPath();g.ellipse(-size*.16,-size*.07,size*.30,size*.17,-.57,0,Math.PI*2);g.stroke();
    g.beginPath();g.ellipse(size*.24,size*.10,size*.22,size*.13,.55,0,Math.PI*2);g.fill();
   }
   g.restore();
  }
  function productionFlowArt(roomId,project,overview=false){
   if(s.status!=='live'||page!=='workshop'&&page!=='district')return;
   const r=s.rooms[roomId],w=worlds[roomId];if(!r?.hp||R.trailActive(s)&&!R.trailRoomActive(s,roomId))return;
   const focus=overview?s.player:room,a=project(w),b=project({x:w.x+w.w,y:w.y+w.h}),gate=project(w.gate);
   const bounds={left:Math.max(3,a.x+3),top:Math.max(sceneTop+4,a.y+(overview?38:22)),right:Math.min(357,b.x-3),bottom:Math.min(sceneBottom-4,b.y-3)};
   const size=overview?Math.max(6,Math.min(10,8*(project.z||1))):13;
   const used=[];
   for(const detail of productionFlow.choices(roomId,focus,overview,defenseClock.now())){
    // Physical slot only when the receipt actually named it. Aggregate
    // legacy power is a room marker, not an invented generator/device link.
    let worldAnchor;
    if(detail.slot!==null){const slot=detail.slot,item=r.slots[slot],want=detail.kind==='send'?'relay':detail.kind==='power'?'ice':detail.kind==='greenhouse'?'garden':detail.kind==='reserve'?'flask':detail.kind;
     if(item?.type!==want||r.floor[slot]===undefined)continue;worldAnchor=w.cell(r.floor[slot]);
    }else if(detail.kind==='receive')worldAnchor=activeLayout.nodes[7+roomId];
    else if(detail.kind==='stove')worldAnchor=w.chef;
    else if(detail.kind==='power'||detail.kind==='powerShort')worldAnchor={x:w.x+w.w*.5,y:w.y+w.h*.55};
    else continue;
    if(!worldAnchor)continue;
    const mark=KitchenProductionPresentation.locate(project(worldAnchor),bounds,gate,size);
    if(!mark||used.some(p=>Math.hypot(p.x-mark.x,p.y-mark.y)<size*1.5))continue;
    used.push(mark);productionFlowMark(detail.kind,mark.x,mark.y,size,detail.age,!!detail.shortage);
   }
  }
  function guardianCastArt(roomId,project,scale=1){""")
    once("const cook=project(worlds[i].chef);if(!trail||R.trailRoomActive(s,i))",
         "productionFlowArt(i,project,true);\n     const cook=project(worlds[i].chef);if(!trail||R.trailRoomActive(s,i))")
    once("const cook=project(w.chef);if(!R.trailActive(s)||R.trailRoomActive(s,i))",
         "productionFlowArt(i,project);\n     const cook=project(w.chef);if(!R.trailActive(s)||R.trailRoomActive(s,i))")
    once("chefMotion(cookingPose(r,room),cook.x,cook.y,84,s.record.outfit||0",
         "productionFlowArt(room,project);\n    chefMotion(cookingPose(r,room),cook.x,cook.y,84,s.record.outfit||0")
    return source+'\n'+s
