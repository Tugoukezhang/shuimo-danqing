"""Exact Stage4 label-only adapter. No body, interaction or rules edit."""
import hashlib
BASE='7cee8b97974abf0dd0cbe8860ad717c090483c688ba29a4fd380e1e0feacd3bd'
def adapt_screen(s,module_source):
 if hashlib.sha256(s.encode()).hexdigest()!=BASE:raise ValueError('Stage4 label motion lock mismatch')
 def edit(a,b):
  nonlocal s
  assert s.count(a)==1,a[:100];s=s.replace(a,b,1)
 edit(' function defenseCrowd48(project){',' const labelMotion6=KitchenLabelMotionV1.create();\n function defenseCrowd48(project){')
 edit('const labels=local?combatFacilityLabels.splice(0):[];\n  const queue=c=>{const v=defenseRank48(c,project);if(v)labels.push(v);};',
      'const labels=local?combatFacilityLabels.splice(0):[],identities=new Map();\n  for(const v of labels)identities.set(v,[s.rooms[room].slots[Number(v.id.split(\':\')[1])]]);\n  const queue=c=>{const v=defenseRank48(c,project);if(v){labels.push(v);identities.set(v,[c]);}};')
 edit('const missing=group.filter(c=>!visible(c)).length;', 'const missingActors=group.filter(c=>!visible(c)),missing=missingActors.length;')
 edit("labels.push({role:'count',id:'count:'+i+':'+(part===walking?'walk':'near'),priority:1,room:i,root:u,...stat,rect:[u.x-w/2,u.y-actorSize48(rest[0],project)-20,w,17]});",
      "const v={role:'count',id:'count:'+i+':'+(part===walking?'walk':'near'),priority:1,room:i,root:u,...stat,rect:[u.x-w/2,u.y-actorSize48(rest[0],project)-20,w,17]};labels.push(v);identities.set(v,rest);")
 edit("if(missing&&i===room&&local){const q=project(worlds[i].gate);labels.push({role:'missing',id:'missing:'+i,count:missing,room:i,priority:2,root:q,rect:[q.x+(i%2?-31:31)-19,q.y-65,42,16]});}",
      "if(missing&&i===room&&local){const q=project(worlds[i].gate),v={role:'missing',id:'missing:'+i,count:missing,room:i,priority:2,root:q,rect:[q.x+(i%2?-31:31)-19,q.y-65,42,16]};labels.push(v);identities.set(v,missingActors);}")
 edit("if(local){const p=project(worlds[room].gate),r=s.rooms[room];if(p.y+19>sceneTop&&p.y+19<sceneBottom)labels.push({role:'doorHp',id:'door:'+room,hp:r.door,priority:-1,room,root:p,rect:[p.x-23,p.y+19,46,16]});}",
      "if(local){const p=project(worlds[room].gate),r=s.rooms[room];if(p.y+19>sceneTop&&p.y+19<sceneBottom){const v={role:'doorHp',id:'door:'+room,hp:r.door,priority:-1,room,root:p,rect:[p.x-23,p.y+19,46,16]};labels.push(v);identities.set(v,[r]);}}")
 edit('for(const v of KitchenCombatLabels.layout(labels,obstacles,[4,sceneTop+3,352,Math.max(18,sceneBottom-sceneTop-6)])){',
      "const context={session:s,signature:[s.map,s.layoutVersion,page,room,s.status,sceneTop,sceneBottom,project.z,project.zy,!!project.portrait49,mapViews.def.mode,!!mapViews.def.manual],origin:project({x:0,y:0})};\n  for(const v of labelMotion6.place(labels,obstacles,[4,sceneTop+3,352,Math.max(18,sceneBottom-sceneTop-6)],context,identities,KitchenCombatLabels.layout)){")
 # Reset when leaving world paint, even if a title round trip restores the
 # exact same object and camera. This is presentation state only.
 edit('  last=now;buttons=[];g.save();const v=env.viewport||','  if(page!==\'workshop\'&&page!==\'district\'&&page!==\'ending\')labelMotion6.reset();\n  last=now;buttons=[];g.save();const v=env.viewport||')
 return module_source+'\n'+s
