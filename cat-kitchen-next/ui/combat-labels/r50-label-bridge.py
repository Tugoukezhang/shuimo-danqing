"""Small, exact R50 stage2 adapter; no game rule or asset edits."""
import hashlib
LOCK='864898d9a67344ad5076b1e00cccc057f96ee8ab43857efb9d82c8ac572d68d7'
def adapt_screen(screen,module_source):
 assert hashlib.sha256(screen.encode()).hexdigest()==LOCK,'Stage2 lock mismatch'
 def swap(a,b):
  nonlocal screen
  assert screen.count(a)==1,a[:100]
  screen=screen.replace(a,b,1)
 def method(start,end,body):
  nonlocal screen
  a=screen.index(start);b=screen.index(end,a+len(start));screen=screen[:a]+body+screen[b:]
 method(' function defenseRank48(',' function defenseCrowd48(',r''' // Label specs are independent from hit targets and actual body draw order.
 function defenseRank48(c,project,size=actorSize48(c,project)){
  if(!R.trailActive(s)||!c.trailRank)return null;
  const pos=project(stagedFoot48(c)),w=c.trailCaptain?52:27;
  return {role:'rank',id:'cat:'+s.cats.indexOf(c),priority:c.trailCaptain?0:3,rank:c.trailRank,hp:c.hp,maxHp:c.maxHp||c.hp,captain:!!c.trailCaptain,room:c.room,root:pos,rect:[pos.x-w/2,pos.y-size-19,w,17]};
 }
 function paintCombatLabel(label,rect){
  const [x,y,w,h]=rect;
  if(label.role==='device'){
   panel(x,y,w,13,'#355440',3);
   if(label.special){roleGlyph50(label.type,x+2,y+1.5);centerLabel(x+12,y+10,17,String(label.level),10,'#fff5dc');}
   else centerLabel(x,y+10,w,String(label.level),10,'#fff5dc');
  }else if(label.role==='missing'){
   panel(x,y,w,h,'#5c4530',3);centerLabel(x,y+11,w,'屏外'+label.count,10,'#fff0c8');
  }else if(label.role==='doorHp'){
   panel(x,y,w,13,'#5c4530',3);centerLabel(x,y+10,w,'门'+label.hp+'/90',10,'#fff0c8');
   panel(x,y+13,w,3,'#372b20',1);const ratio=clamp44(label.hp/90,0,1);if(ratio>0)panel(x,y+13,w*ratio,2,label.hp<30?'#df8165':'#a9d397',1);
  }else{
   panel(x,y,w,14,label.captain?'#9d5330':'#304738',3);
   const text=label.role==='count'?KitchenCombatLabels.rankText(label.count,label.ranks):(label.captain?'首领 ':'')+'Lv'+label.rank;
   centerLabel(x,y+11,w,text,10,'#fff4d8');
   const ratio=clamp44(label.hp/Math.max(1,label.maxHp),0,1);
   panel(x,y+14,w,3,'#372b20',1);if(ratio>0)panel(x,y+14,w*ratio,2,ratio<.3?'#e79d65':'#d8db9c',1);
  }
 }
 function combatLabelObstacles(cats,project,local){
  const obs=[],z=project.z,add=(rect,weight,id)=>{if(rect[0]+rect[2]>0&&rect[0]<360&&rect[1]+rect[3]>sceneTop&&rect[1]<sceneBottom)obs.push({rect,weight,id});};
  for(const c of cats){const q=project(stagedFoot48(c)),sz=actorSize48(c,project);add([q.x-sz*.62,q.y-sz*1.16,sz*1.24,sz*1.24],13,'body:cat:'+s.cats.indexOf(c));}
  for(let i=0;i<4;i++){
   const r=s.rooms[i],w=worlds[i],gq=project(w.gate),q=project(w.chef),a=project(w),b=project({x:w.x+w.w,y:w.y+w.h});
   add([gq.x-13*z,gq.y-z*((project.portrait49?33:28)-9),26*z,z*(project.portrait49?33:28)],21,'gate:'+i);
   if(!R.trailActive(s)||R.trailRoomActive(s,i)||local&&i===room){const sz=local?(i===room?84:68):Math.min(76,34*z);add([q.x-sz/2,q.y-sz*.96,sz,sz],19,'chef:'+i);}
   if(b.x<=0||a.x>=360||b.y<=sceneTop||a.y>=sceneBottom)continue;
   if(!local){const l=Math.max(5,a.x+4),rt=Math.min(355,b.x-4),t=Math.max(sceneTop+3,a.y-15),bot=Math.min(sceneBottom-4,b.y-3),width=rt-l;if(width>=47&&bot-t>=20){add([l,t,Math.min(width,119),17],18,'mapName:'+i);if(bot-t>=47){const ww=Math.min(width,117);add([l+Math.max(0,(width-ww)/2),bot-15,ww,15],18,'mapStatus:'+i);}}}
   else if(i!==room){const l=Math.max(4,a.x+5),right=Math.min(356,b.x-5),t=Math.max(sceneTop+3,a.y+3);if(right-l>=95&&t+19<Math.min(sceneBottom,b.y))add([l,t,Math.min(118,right-l),18],18,'neighbor:'+i);}
   for(const [j,it] of r.slots.entries()){
    const p=project(w.cell(r.floor[j]));
    if(!it){if(local&&i===room)add([p.x-9,p.y-10,18,18],9,'empty:'+j);continue;}
    const sz=local?deviceSize48(r,j,project,i===room):Math.min(45,24*z),m=deviceAlpha50[it.type];
    const gun=['spray','ice'].includes(it.type),cy=gun?p.y-sz*.57:p.y+(m?Math.min(14,sz*.22)-sz*m[0]:-sz*.66);
    add([p.x-sz*(gun?.64:.5),cy-sz*(gun?.12:0),sz*(gun?1.28:1),sz*(gun?1.24:1)],7,local&&i===room?'device:'+j:'body:device:'+i+':'+j);
   }
  }
  return obs;
 }
''')
 start=screen.index('  for(let i=0;i<4;i++){',screen.index(' function defenseCrowd48('));end=screen.index(' function kick(',start)
 screen=screen[:start]+r'''  const local=page==='workshop'||page==='ending'&&sceneResultView==='workshop';
  const labels=local?combatFacilityLabels.splice(0):[];
  const queue=c=>{const v=defenseRank48(c,project);if(v)labels.push(v);};
  for(let i=0;i<4;i++){
   const group=cats.filter(c=>c.room===i),near=group.filter(c=>!c.walk),walking=group.filter(c=>c.walk),visible=c=>{const p=project(stagedFoot48(c));return p.x>=10&&p.x<=350&&p.y>=sceneTop+10&&p.y<=sceneBottom-6;};
   const missing=group.filter(c=>!visible(c)).length;
   for(const part of [near,walking]){
    const shown=part.filter(visible);
    if(shown.length<=3){shown.forEach(queue);}
    else{
     const lead=shown.find(c=>c.trailCaptain);if(lead)queue(lead);
     const rest=shown.filter(c=>c!==lead);
     if(rest.length===1)queue(rest[0]);
     else if(rest.length){
      const stat=KitchenCombatLabels.stats(rest),u=project(stagedFoot48(rest[0])),text=KitchenCombatLabels.rankText(stat.count,stat.ranks),w=Math.max(35,Math.ceil(text.length*6.2+7));
      labels.push({role:'count',id:'count:'+i+':'+(part===walking?'walk':'near'),priority:1,room:i,root:u,...stat,rect:[u.x-w/2,u.y-actorSize48(rest[0],project)-20,w,17]});
     }
    }
   }
   if(missing&&i===room&&local){const q=project(worlds[i].gate);labels.push({role:'missing',id:'missing:'+i,count:missing,room:i,priority:2,root:q,rect:[q.x+(i%2?-31:31)-19,q.y-65,42,16]});}
  }
  if(local){const p=project(worlds[room].gate),r=s.rooms[room];if(p.y+19>sceneTop&&p.y+19<sceneBottom)labels.push({role:'doorHp',id:'door:'+room,hp:r.door,priority:-1,room,root:p,rect:[p.x-23,p.y+19,46,16]});}
  const obstacles=combatLabelObstacles(cats,project,local);
  for(const v of KitchenCombatLabels.layout(labels,obstacles,[4,sceneTop+3,352,Math.max(18,sceneBottom-sceneTop-6)])){if(v.label.role==='doorHp')combatDoorLabel=v;else paintCombatLabel(v.label,v.rect);}
 }
'''+screen[end:]
 method(' function facilityLevel50(',' function deviceSize48(',r''' let combatFacilityLabels=[],combatDoorLabel=null;
 function facilityLevel50(r,item,x,y,centers,j,size){
  const occluded=centers.some((q,k)=>k!==j&&r.slots[k]&&Math.abs(q.x-x)<22&&q.y>y&&q.y-y<size*1.04);
  const special=!occluded&&ambiguousMark50(r,item.type),w=special?29:17,px=Math.min(350-w,x+10);
  combatFacilityLabels.push({role:'device',id:'device:'+j,type:item.type,level:item.level,special,priority:4,root:{x,y},rect:[px,y+9,w,13]});
 }
''')
 a='const centers=r.floor.map(c=>project(world.cell(c))),cook=project(world.chef),gate=project(world.gate);'
 swap(a,a+'\n   combatFacilityLabels=[];combatDoorLabel=null;')
 a="""   // Local door durability is painted near the actual gate and remains visible when a cat attacks.
   const gx=Math.max(9,Math.min(351,gate.x)),gy=gate.y+19;
   if(gy>sceneTop&&gy<sceneBottom){panel(gx-20,gy,40,5,'rgba(61,42,31,.8)',2);panel(gx-19,gy+1,38*Math.max(0,r.door)/90,3,r.door<30?'#df8165':'#a9d397',1);}"""
 swap(a,'   // Resolved door durability keeps the original last-on-stage layer above effects.\n   if(combatDoorLabel)paintCombatLabel(combatDoorLabel.label,combatDoorLabel.rect);')
 return module_source+'\n'+screen
