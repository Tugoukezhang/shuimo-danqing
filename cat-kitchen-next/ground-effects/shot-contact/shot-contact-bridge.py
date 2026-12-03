"""Stage6 exact screen-only, geometry/receipt anchors; independent clock scope."""
from hashlib import sha256
BASE='1518d9c41f9eac01e6410f8005646763339bb8b3855efa4bd4eb5b903c5b9fea'
def adapt_screen(src,module_source):
 if sha256(src.encode()).hexdigest()!=BASE:raise ValueError('Unexpected Stage6 shot geometry base')
 def change(a,b):
  nonlocal src
  if src.count(a)!=1:raise ValueError('Shot geometry anchor mismatch: '+a[:110])
  src=src.replace(a,b,1)
 change(' function drawFlights(project,scale,onlyRoom=-1){',' const shotContact=KitchenShotContact.create();\n function drawFlights(project,scale,onlyRoom=-1){')
 change('  g.scale((face<0?-1:1)*native*(walkingSheet?1:1+lift*.032),1-(walkingSheet?0:lift*.028)+(pose===3?-.045*Math.sin(hit*Math.PI):0));',
        '  const bodyScaleX=(face<0?-1:1)*native*(walkingSheet?1:1+lift*.032),bodyScaleY=1-(walkingSheet?0:lift*.028)+(pose===3?-.045*Math.sin(hit*Math.PI):0);\n  g.scale(bodyScaleX,bodyScaleY);\n  if(motion.shotActor)shotContact.body(motion.shotActor,x+lean,foot-bounce,size,bodyScaleX,bodyScaleY);')
 change('dodge,fog:!!c.fog,contactLead});','dodge,fog:!!c.fog,contactLead,shotActor:c});')
 change('hitAge:hit?age:undefined,contactLead:false});','hitAge:hit?age:undefined,contactLead:false,shotActor:c});')
 change('  g.scale(face*native,1);g.rotate(Math.atan2(dy,Math.abs(dx))*.13*native+off.beat*.035*native);',
        '  const gunAngle=Math.atan2(dy,Math.abs(dx))*.13*native+off.beat*.035*native;\n  g.scale(face*native,1);g.rotate(gunAngle);\n  shotContact.gun(key,type,x+off.x+dx*preview,y+off.y+dy*preview,size,face,native,gunAngle);')
 change('   const r=s.rooms[f.room],p=worlds[f.room].cell(r.floor[f.slot]),a=project(p);',
        '   if(!f.receipt||f.actualSource===false)continue;\n   const r=s.rooms[f.room],p=f.sourcePoint||worlds[f.room].cell(r.floor[f.slot]),a=project(p);')
 change('   const b={x:q.x+(f.miss?f.sign*size*.40:0),y:q.y-size*.38+(f.miss?size*.30:0)};',
        '   const b=shotContact.target(f.actor,f.miss,f.sign)||{x:q.x+(f.miss?f.sign*size*.63:0),y:q.y-size*.38+(f.miss?size*.30:0)};')
 change('   const start={x:a.x+off.x+face*gunSize*.19,y:a.y+off.y-gunSize*.16};',
        "   const shownSource=r.slots[f.slot]===f.sourceItem?shotContact.source('def'+f.room+'/'+f.slot,f.ice?'ice':'spray'):null;\n   const start=shownSource||{x:a.x+off.x+face*gunSize*.19,y:a.y+off.y-gunSize*.16};")
 change('   else spriteFX(f.ice&&f.frozen&&!f.miss?1:0,b.x,b.y,Math.min(54,34*scale)*(f.miss?.62:1),(elapsed-f.duration)/560);',
        '   else if(shotContact.effect(f))spriteFX(f.ice&&f.frozen&&!f.miss?1:0,b.x,b.y,Math.min(54,34*scale)*(f.miss?.62:1),(elapsed-f.duration)/560);')
 change('ice:type===\'ice\',at:phase+delay,duration});',"ice:type==='ice',at:phase+delay,duration,shotEvent:event,sourcePoint:{x:p.x,y:p.y},sourceItem:r.slots[j]});")
 change('genShot.shotResultMeta=(actor,event,detail)=>terminalShotResults.push({actor,detail});',
        'genShot.shotResultMeta=(actor,event,detail)=>{shotContact.bind(flights,actor,event,detail);terminalShotResults.push({actor,detail});};')
 change("g.translate(0,pageOffset);g.fillStyle='#f3eddf';g.fillRect(0,0,360,viewH);", "g.translate(0,pageOffset);g.fillStyle='#f3eddf';g.fillRect(0,0,360,viewH);shotContact.beginFrame();")
 return module_source+'\n'+src
