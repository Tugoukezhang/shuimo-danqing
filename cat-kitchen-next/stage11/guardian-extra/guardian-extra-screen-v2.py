"""Exact Stage10 screen adapter; existing repair and production cue painters."""
from hashlib import sha256
BASE='75e192607a29e953570ecad333a9190b51198891e5beb634abe1eada147fc897'
def adapt_screen(old,source,expectedSHA=BASE):
    if sha256(old.encode()).hexdigest()!=expectedSHA:raise ValueError('guardian exact screen base mismatch')
    s=old
    def one(a,b):
        nonlocal s
        if s.count(a)!=1:raise ValueError('guardian screen anchor mismatch: '+a[:100])
        s=s.replace(a,b,1)
    one('const repairFeedback=KitchenRepairFeedback.create();','const repairFeedback=KitchenRepairFeedback.create();\n const guardianExtras=KitchenGuardianExtraView.create();')
    one('productionFlow.clear();','guardianExtras.clear();productionFlow.clear();')
    one('if(!R.invokeGuardian(s,i,kind))return false;',"""const guardianExtraReceipts=[];
  if(!R.invokeGuardian(s,i,kind,{guardianExtraMeta:d=>guardianExtraReceipts.push(d)}))return false;
  if(page==='workshop'||page==='district')guardianExtras.commit(guardianExtraReceipts,defenseClock.now(),(d,sites,now)=>{
   const w=worlds[d.targetRoom],src=worlds[d.sourceRoom],r=s.rooms[d.sourceRoom];
   if(!w||!src||!r)return;
   const origins=sites.flatMap(v=>Number.isInteger(r.floor[v.slot])?[{room:d.sourceRoom,slot:v.slot,point:src.cell(r.floor[v.slot])}]:[]);
   repairFeedback.receive(d,now,d.target==='door'?w.gate:w.chef,origins);
  });""")
    one('for(const detail of productionFlow.choices(roomId,focus,overview,defenseClock.now())){',
        'for(const detail of guardianExtras.choices(productionFlow.choices(roomId,focus,overview,defenseClock.now()),roomId,focus,overview,defenseClock.now())){')
    one("}else if(detail.kind==='receive')worldAnchor=activeLayout.nodes[7+roomId];",
        "}else if(detail.kind==='receive'||detail.kind==='pickle')worldAnchor=activeLayout.nodes[7+roomId];")
    one('phase=now;if(!defenseClock.bound(s))clearDefenseEffects();syncLayout();',
        'phase=now;if(!defenseClock.bound(s))clearDefenseEffects();syncLayout();guardianExtras.beginFrame(defenseClock.now());')
    one('const paintLeaf=()=>{if(!gateArt(closed?(paintedDoor<=36?1:0):2,b.x-leaf+shake,b.y+9*zoom-doorH,2*leaf,doorH)){',
        'const paintLeaf=()=>{if(closed&&source===s.rooms[i])guardianExtras.recordLeaf(i,b.x-leaf+shake,b.y+9*zoom-doorH,2*leaf,doorH);if(!gateArt(closed?(paintedDoor<=36?1:0):2,b.x-leaf+shake,b.y+9*zoom-doorH,2*leaf,doorH)){')
    one('paintRoomProtection8(project,obstacles,placedProtection8);',
        'guardianExtras.recordObstacles(obstacles,placedProtection8);paintRoomProtection8(project,obstacles,placedProtection8);')
    one("spriteFX(e.target==='door'?3:4,target.x,target.y,size*.68,e.age);","""const manual=e.stage.startsWith('guardian-extra:');
   if(manual){
    const w=worlds[e.targetRoom],cue=guardianExtras.targetCue(e.targetRoom,e.target,size,e.age,w.x+w.w/2-w.gate.x);
    if(!cue)continue;
    spriteFX(e.target==='door'?3:4,cue.x,cue.y,cue.size,e.age);
   }else{spriteFX(e.target==='door'?3:4,target.x,target.y,size*.68,e.age);}""")
    one("if(source.x>=0&&source.x<=360&&source.y>=sceneTop&&source.y<=sceneBottom){",
        "if(source.x>=0&&source.x<=360&&source.y>=sceneTop&&source.y<=sceneBottom&&(!manual||guardianExtras.sourceClear(e.sourceRoom,e.source.slot,source.x,source.y,page==='workshop'?room:-1))){")
    return source+'\n'+s
