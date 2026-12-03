"""Exact Stage9 screen-only label rail token; no rules/shape/target change."""
from hashlib import sha256
BASE='3b47a2870a8de858092d2f02fe522ee06d57e7b4e13fa7f810c8d3b4024e22e0'
def adapt_screen(base_screen,module_source):
    if sha256(base_screen.encode()).hexdigest()!=BASE:raise ValueError('Expected exact Stage9 screen')
    s=base_screen
    def one(a,b):
        nonlocal s
        if s.count(a)!=1:raise ValueError('Label slot exact anchor mismatch: '+a[:130])
        s=s.replace(a,b,1)
    one(' function defenseCrowd48(project){',' const labelSlot10=KitchenLabelSlot10.create();\n function defenseCrowd48(project){')
    one('const labels=local?combatFacilityLabels.splice(0):[];\n  const queue=c=>{const v=defenseRank48(c,project);if(v)labels.push(v);};',"const labels=local?combatFacilityLabels.splice(0):[],identities=new Map();\n  for(const v of labels)identities.set(v,[s.rooms[room].slots[Number(v.id.split(':')[1])]]);\n  const queue=c=>{const v=defenseRank48(c,project);if(v){labels.push(v);identities.set(v,[c]);}};")
    one('const missing=group.filter(c=>!visible(c)).length;','const missingActors=group.filter(c=>!visible(c)),missing=missingActors.length;')
    one("labels.push({role:'count',id:'count:'+i+':'+(part===walking?'walk':'near'),priority:1,room:i,root:u,...stat,rect:[u.x-w/2,u.y-actorSize48(rest[0],project)-20,w,17]});", "const v={role:'count',id:'count:'+i+':'+(part===walking?'walk':'near'),priority:1,room:i,root:u,...stat,rect:[u.x-w/2,u.y-actorSize48(rest[0],project)-20,w,17]};labels.push(v);identities.set(v,rest.slice());")
    one("if(missing&&i===room&&local){const q=project(worlds[i].gate);labels.push({role:'missing',id:'missing:'+i,count:missing,room:i,priority:2,root:q,rect:[q.x+(i%2?-31:31)-19,q.y-65,42,16]});}","if(missing&&i===room&&local){const q=project(worlds[i].gate),v={role:'missing',id:'missing:'+i,count:missing,room:i,priority:2,root:q,rect:[q.x+(i%2?-31:31)-19,q.y-65,42,16]};labels.push(v);identities.set(v,missingActors);}")
    one("if(local){const p=project(worlds[room].gate),r=s.rooms[room];if(p.y+19>sceneTop&&p.y+19<sceneBottom)labels.push({role:'doorHp',id:'door:'+room,hp:r.door,priority:-1,room,root:p,rect:[p.x-23,p.y+19,46,16]});}","if(local){const p=project(worlds[room].gate),r=s.rooms[room];if(p.y+19>sceneTop&&p.y+19<sceneBottom){const v={role:'doorHp',id:'door:'+room,hp:r.door,priority:-1,room,root:p,rect:[p.x-23,p.y+19,46,16]};labels.push(v);identities.set(v,[r]);}}")
    one('  const placedProtection8=KitchenCombatLabels.layout(labels,obstacles,[4,sceneTop+3,352,Math.max(18,sceneBottom-sceneTop-6)]);', '''  const slotBounds10=[4,sceneTop+3,352,Math.max(18,sceneBottom-sceneTop-6)],slotOrigin10=project({x:0,y:0});
  const slotAllowed10=s.status==='live'&&(page==='workshop'||page==='district')&&R.trailActive(s)&&!R.trailTravelling(s)&&cats.length<=16&&cats.some(c=>cats.filter(a=>a.room===c.room).length>=4);
  const slotContext10={session:s,view:JSON.stringify([page,room,s.map,s.layoutVersion,sceneTop,sceneBottom,project.z,project.zy,!!project.portrait49,slotOrigin10.x,slotOrigin10.y,mapViews.def.mode,!!mapViews.def.manual]),actorRefs:s.cats,actors:s.cats,allowed:slotAllowed10,
   eligible:slotAllowed10&&!s.rooms.some((r,i)=>KitchenProtectionState.read(s,r,R.trailRoomActive(s,i),R.levels).length)};
  const placedProtection8=labelSlot10.place(labels,obstacles,slotBounds10,identities,slotContext10,KitchenCombatLabels.layout);''')
    one('  last=now;buttons=[];g.save();const v=env.viewport||','  if(page!==\'workshop\'&&page!==\'district\')labelSlot10.reset();\n  last=now;buttons=[];g.save();const v=env.viewport||')
    return module_source+'\n'+s
