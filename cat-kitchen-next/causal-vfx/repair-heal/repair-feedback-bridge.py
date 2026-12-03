"""Presentation-only Stage7 exact screen adapter. Explicit exact-SHA links supported."""
from hashlib import sha256
BASE='4c11269643c2c7ba2cf5cefc762f72925160bed9f7f5a9c681f8c265cc5e2173'
def adapt_screen(old,module_source,expectedSHA=BASE):
 if sha256(old.encode()).hexdigest()!=expectedSHA:raise ValueError('unexpected locked repair feedback screen')
 src=old
 def change(a,b):
  nonlocal src
  if src.count(a)!=1:raise ValueError('repair feedback anchor mismatch '+a[:90])
  src=src.replace(a,b,1)
 change(' const shotContact=KitchenShotContact.create();',' const shotContact=KitchenShotContact.create();\n const repairFeedback=KitchenRepairFeedback.create();')
 change('guardianFlash=null;defenseClock.reset(s);','guardianFlash=null;repairFeedback.clear();defenseClock.reset(s);')
 anchor='genShot.shotResultMeta=(actor,event,detail)=>{shotContact.bind(flights,actor,event,detail);terminalShotResults.push({actor,detail});};'
 change(anchor,anchor+'''\n genShot.repairResultMeta=detail=>{
  // Legacy HUD has separate original effects; no duplicate overlay there.
  if(page!=='workshop'&&page!=='district')return;
  const w=worlds[detail.targetRoom],source=worlds[detail.sourceRoom],r=s.rooms[detail.sourceRoom];
  if(!w||!source||!r)return;
  let delay=detail.stage==='shield-expiry'?KitchenImpactLead.CONTACT_MS:0;
  if(detail.stage==='kill'&&detail.shotIndex!==null){
   const shot=terminalShotResults.find(x=>x.detail.t===detail.t&&x.detail.room===detail.targetRoom&&x.detail.index===detail.shotIndex);
   if(!shot)return;
   if(shot.detail.shotKilled){
    const actual=flights.filter(f=>f.receipt===shot.detail&&!f.miss);
    if(!actual.length)return; // do not invent a visual arrival
    delay=Math.max(0,...actual.map(f=>f.at+f.duration-defenseClock.now()));
   }
  }
  const sources=detail.sourceSlots.flatMap(v=>Number.isInteger(r.floor[v.slot])?[{room:detail.sourceRoom,slot:v.slot,point:source.cell(r.floor[v.slot])}]:[]);
  repairFeedback.receive(detail,defenseClock.now(),detail.target==='door'?w.gate:w.chef,sources,delay);
 };''')
 anchor=' function emitLayer(domain,project,size,onlyRoom=-1){'
 change(anchor,''' function drawRepairFeedback(project,size,onlyRoom){
  for(const e of repairFeedback.visible(defenseClock.now(),onlyRoom)){
   const target=project(e.targetPoint);
   spriteFX(e.target==='door'?3:4,target.x,target.y,size*.68,e.age);
   // One small source ground cue only for a unique known installation.
   if(e.source){const source=project(e.source.point);
    if(source.x>=0&&source.x<=360&&source.y>=sceneTop&&source.y<=sceneBottom){
     g.save();g.globalAlpha=.50*(1-e.age);g.strokeStyle=e.target==='door'?'#e0bf78':'#b0d390';g.lineWidth=1.4;
     g.beginPath();g.ellipse(source.x,source.y,5,3,0,0,Math.PI*2);g.stroke();g.restore();
    }
   }
  }
 }
'''+anchor+"\n  if(domain==='def')drawRepairFeedback(project,size,onlyRoom);")
 return module_source+'\n'+src
