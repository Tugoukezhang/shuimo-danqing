"""Exact Stage8 independent presentation-only interval planner adaptation."""
from hashlib import sha256
BASE='cac63b638232446a222f5ea40df67808646115359d0267b98820f961fe5ff03b'
def adapt_screen(base_screen,module_source):
    if sha256(base_screen.encode()).hexdigest()!=BASE:raise ValueError('Expected exact Stage8 screen')
    s=base_screen
    def one(a,b):
        nonlocal s
        if s.count(a)!=1:raise ValueError('Label interval exact anchor: '+a[:140])
        s=s.replace(a,b,1)
    # The real current actor size/foot is unchanged with default undefined fraction.
    one('function actorSize48(c,project){','function actorSize48(c,project,f,footFor){')
    one('const foot=project(stagedFoot48(c)),tight=s.cats.some(a=>a!==c&&a.room===c.room&&!a.delay&&a.hp>0&&Math.hypot(project(stagedFoot48(a)).x-foot.x,project(stagedFoot48(a)).y-foot.y)<size*1.04);','const foot=project(footFor?footFor(c):stagedFoot48(c,f)),tight=s.cats.some(a=>a!==c&&a.room===c.room&&!a.delay&&a.hp>0&&Math.hypot(project(footFor?footFor(a):stagedFoot48(a,f)).x-foot.x,project(footFor?footFor(a):stagedFoot48(a,f)).y-foot.y)<size*1.04);')
    one('function defenseRank48(c,project,size=actorSize48(c,project)){','function defenseRank48(c,project,size=actorSize48(c,project),f,root){')
    one('const pos=project(stagedFoot48(c)),w=c.trailCaptain?52:27;','const pos=root||project(stagedFoot48(c,f)),w=c.trailCaptain?52:27;')
    one('function combatLabelObstacles(cats,project,local){','function combatLabelObstacles(cats,project,local,f,geometry,staticObstacles){')
    one('for(const c of cats){const q=project(stagedFoot48(c)),sz=actorSize48(c,project);add([q.x-sz*.62,q.y-sz*1.16,sz*1.24,sz*1.24],13,','for(const c of cats){const q=geometry?geometry.get(c).root:project(stagedFoot48(c,f)),sz=geometry?geometry.get(c).size:actorSize48(c,project,f);add([q.x-sz*.62,q.y-sz*1.16,sz*1.24,sz*1.24],13,')
    one("13,'body:cat:'+s.cats.indexOf(c));}\n  for(let i=0;i<4;i++){","13,'body:cat:'+s.cats.indexOf(c));}\n  if(staticObstacles)return obs.concat(staticObstacles);\n  for(let i=0;i<4;i++){")
    # Factor the existing label collection into the same current-beat geometry
    # function; body draw order and real visible group semantics stay identical.
    start='  const labels=local?combatFacilityLabels.splice(0):[];\n';end='  const obstacles=combatLabelObstacles(cats,project,local);'
    i=s.index(start,s.index(' function defenseCrowd48('));j=s.index(end,i);block=s[i:j];b=block
    def transform(a,z):
        nonlocal b
        assert b.count(a)==1,a[:120];b=b.replace(a,z,1)
    transform(start,'  const labels=facilityLabels.slice(),identities=new Map();\n  for(const v of labels)identities.set(v,[s.rooms[room].slots[Number(v.id.split(\':\')[1])]]);\n')
    transform('const queue=c=>{const v=defenseRank48(c,project);if(v)labels.push(v);};','const queue=c=>{const v=defenseRank48(c,project,geometry?geometry.get(c).size:actorSize48(c,project,f),f,geometry?.get(c).root);if(v){labels.push(v);identities.set(v,[c]);}};')
    transform('const p=project(stagedFoot48(c));return p.x>=10','const p=geometry?geometry.get(c).root:project(stagedFoot48(c,f));return p.x>=10')
    transform('const missing=group.filter(c=>!visible(c)).length;','const missingActors=group.filter(c=>!visible(c)),missing=missingActors.length;')
    transform('u=project(stagedFoot48(rest[0]))','u=geometry?geometry.get(rest[0]).root:project(stagedFoot48(rest[0],f))')
    transform("labels.push({role:'count',id:'count:'+i+':'+(part===walking?'walk':'near'),priority:1,room:i,root:u,...stat,rect:[u.x-w/2,u.y-actorSize48(rest[0],project)-20,w,17]});", "const v={role:'count',id:'count:'+i+':'+(part===walking?'walk':'near'),priority:1,room:i,root:u,...stat,rect:[u.x-w/2,u.y-(geometry?geometry.get(rest[0]).size:actorSize48(rest[0],project,f))-20,w,17]};labels.push(v);identities.set(v,rest.slice());")
    transform("if(missing&&i===room&&local){const q=project(worlds[i].gate);labels.push({role:'missing',id:'missing:'+i,count:missing,room:i,priority:2,root:q,rect:[q.x+(i%2?-31:31)-19,q.y-65,42,16]});}","if(missing&&i===room&&local){const q=project(worlds[i].gate),v={role:'missing',id:'missing:'+i,count:missing,room:i,priority:2,root:q,rect:[q.x+(i%2?-31:31)-19,q.y-65,42,16]};labels.push(v);identities.set(v,missingActors);}")
    transform("if(local){const p=project(worlds[room].gate),r=s.rooms[room];if(p.y+19>sceneTop&&p.y+19<sceneBottom)labels.push({role:'doorHp',id:'door:'+room,hp:r.door,priority:-1,room:room,root:p,rect:[p.x-23,p.y+19,46,16]});}".replace('room:room','room'),"if(local){const p=project(worlds[room].gate),r=s.rooms[room];if(p.y+19>sceneTop&&p.y+19<sceneBottom){const v={role:'doorHp',id:'door:'+room,hp:r.door,priority:-1,room,root:p,rect:[p.x-23,p.y+19,46,16]};labels.push(v);identities.set(v,[r]);}}")
    one(block,'  const facilityLabels=local?combatFacilityLabels.splice(0):[],{labels,identities}=collectCombatLabels9(cats,project,local,facilityLabels);\n')
    helper=' const labelInterval9=KitchenLabelInterval.create();\n function collectCombatLabels9(cats,project,local,facilityLabels,f,geometry){\n'+b+'  return {labels,identities};\n }\n'
    one(' function defenseCrowd48(project){',helper+' function defenseCrowd48(project){')
    one('  const placedProtection8=KitchenCombatLabels.layout(labels,obstacles,[4,sceneTop+3,352,Math.max(18,sceneBottom-sceneTop-6)]);', '''  const intervalBounds9=[4,sceneTop+3,352,Math.max(18,sceneBottom-sceneTop-6)],origin9=project({x:0,y:0});
  const intervalContext9={session:s,beat:s.t,f:Math.min(1,clock/1000),view:JSON.stringify([page,room,s.map,s.layoutVersion,sceneTop,sceneBottom,project.z,project.zy,!!project.portrait49,origin9.x,origin9.y,mapViews.def.mode,!!mapViews.def.manual]),
   eligible:s.status==='live'&&(page==='workshop'||page==='district')&&R.trailActive(s)&&!R.trailTravelling(s)&&cats.length<=16&&cats.some(c=>cats.filter(a=>a.room===c.room).length>=4)&&!s.rooms.some((r,i)=>KitchenProtectionState.read(s,r,R.trailRoomActive(s,i),R.levels).length)};
  let intervalStatics9=null;
  const placedProtection8=labelInterval9.place(labels,obstacles,intervalBounds9,identities,intervalContext9,KitchenCombatLabels.layout,f=>{
   const feet=new Map(cats.map(c=>[c,stagedFoot48(c,f)])),footFor=c=>feet.get(c)||stagedFoot48(c,f);
   const geometry=new Map(cats.map(c=>[c,{root:project(footFor(c)),size:actorSize48(c,project,f,footFor)}]));
   const ordered=cats.slice().sort((a,b)=>{const p=footFor(a),q=footFor(b);return p.y-q.y||Math.abs(p.x-worlds[a.room].gate.x)-Math.abs(q.x-worlds[b.room].gate.x);});
   if(!intervalStatics9)intervalStatics9=obstacles.filter(o=>!o.id.startsWith('body:cat:'));
   const sample=collectCombatLabels9(ordered,project,local,facilityLabels,f,geometry);return {...sample,obstacles:combatLabelObstacles(ordered,project,local,f,geometry,intervalStatics9)};
  });''')
    # Clear view/session continuity when leaving world; no saved state touched.
    one('  last=now;buttons=[];g.save();const v=env.viewport||','  if(page!==\'workshop\'&&page!==\'district\')labelInterval9.reset();\n  last=now;buttons=[];g.save();const v=env.viewport||')
    return module_source+'\n'+s
