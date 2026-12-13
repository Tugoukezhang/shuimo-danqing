/* Static room, animated cast and event layer. Coordinates are all in 360-wide stage space. */
const Stage=(()=>{
'use strict';
const P=Pantry,{round:R,text:T}=HearthSurface;
const dark='#173b34',cream='#fff0cd',ink='#513629',gold='#ffd67d',herb='#36705d';
function device(g,id,x,y,k=1,pulse=0){
 const {shape:S,box:B,group:G,pen:L,oval:O}=HearthIllustration.tools(g);
 const a=P.menu[id],f=a.f,v=a.v,c=['#b76836','#488575','#50698b','#a74e36'][v],l=['#ffa955','#b5e3ac','#a4dcff','#ffb16d'][v];
 g.save();g.translate(x,y);g.scale(k,k);g.lineCap='round';g.lineJoin='round';
 O(1,12,21,5,'rgba(59,30,19,.25)');B(-12,8,24,6,ink);R(g,-15,4,30,9,3,ink);B(-13,6,26,3,'#b07440');B(-12,6,22,1,gold);
 if(f<=4){
  R(g,-7,-9,14,14,3,ink);B(-5,-9,10,13,c);B(-3,-9,2,12,l);
  if(f===4){
   G(0,-7,pulse*1.4,false,()=>{for(let i=0;i<4;i++){g.rotate(Math.PI/2);S(l,[0,0,[-9,-9,-5,-15,4,-15],[9,-13,6,-4,0,0]],ink,1.25)}})
  }else{
   G(0,-8,-.18*pulse,false,()=>{
    for(let j=0;j<(v===3?2:1);j++){
     const h=j*7-3;B(-17+pulse*3,h,19,8,ink);B(-17+pulse*3,h+1,17,5,c);B(-16+pulse*3,h+1,15,1.6,l);
     O(-16+pulse*3,h+4,4.7,6,ink);O(-16+pulse*3,h+4,3.3,4.6,l);O(-17+pulse*3,h+4,2.2,3,ink)
    }
    O(1,0,10,9,ink);O(1,0,8,7.4,c);O(1,-4,6,2.6,l);B(-3,-12,8,4,ink);O(1,-12,5.5,2.7,l)
   })
  }
  O(1,-7,4.5,4.5,ink);O(1,-7,3.5,3.5,['#89e7f5','#d7faff','#359bbb','#e7673c',gold][f])
 }else if(f===5||f===8||f===13||f===16){
  S(c,[-16,-4,[16,-4],[12,7],[-12,7]],ink,1.6);O(0,-4,17,5,ink);O(0,-4,15,3.8,l);
  if(f===5)for(let i=-1;i<=1;i++)G(i*6,-5,i*.53,false,()=>S(i?'#529059':'#91b54e',[0,0,[-12,-5,0,-16],[12,-8,0,0]],dark,1));
  if(f===8||f===16)for(let i=-1;i<=1;i++){O(i*8,-8,6.5,5,'#994f2b');O(i*8,-10,6.2,5,'#f6b55b');L(cream,1.4,i*8-1,-12,[i*8+2,-10])}
  if(f===13)for(let i=-1;i<=1;i++)L('#fcfff0',1.8,i*6,-8,[i*6+6,-12,i*6-6,-17,i*6,-20])
 }else if([6,7,9,12].includes(f)){
  R(g,-13,-11,26,17,3,ink);B(-11,-10,22,13,c);O(0,-6,13,13,ink);O(0,-6,11,11,l);O(0,-6,9,9,'#286168');
  if(f===9||f===12)S(gold,[-1,-14,[-5,-4],[-1,-4],[-3,2],[6,-8],[1,-8],[4,-14]],ink,.7);
  else G(0,-6,pulse,false,()=>{for(let i=0;i<6;i++){g.rotate(1.0472);B(-1,-9,2,10,f===7?'#c6e7ff':gold)}O(0,0,3,3,c)})
 }else{
  R(g,-13,-16,26,23,4,ink);R(g,-11,-14,22,19,3,c);B(-12,-13,24,2,l);B(-13,2,26,1,l);
  if(f===10){L(ink,4,-4,2,[5,-10]);L('#ffe4a7',4,1,-14,[9,-7])}
  if(f===14){O(0,-6,6,6,ink);O(0,-6,4,4,gold);B(-1,-6,2,4,ink)}
  if(f===11){O(0,-6,8,8,ink);O(0,-6,6,6,'#c0c0a4');O(0,-6,2,2,ink)}
  if(f===15){L(ink,2,-6,-15,[-4,-24,4,-24,6,-15]);O(0,-5,7,9,l);O(0,-5,4,6,'#fff4bf')}
 }
 for(let j=0;j<=v;j++)O((j-v*.5)*5,10,1.3,1.3,cream);
 g.restore()
}
function plan(h,map,i){
 const y=87,b=h-147,height=b-y;
 const slots=Array.from({length:8},(_,k)=>[131+k%3*82,y+height*(.33+Math.floor(k/3)*.195)]);
 return {y,b,h,height,door:y+height*.792,chef:[302,y+height*.792+17],slots,rev:i%2===0,map,i}
}
function floor(g,q){
 const {box:B,oval:O,shape:S,pen:L}=HearthIllustration.tools(g);
 const {y,b,h,height:dh,rev,map,i}=q;
 B(0,0,360,h,'#163930');B(0,y,360,dh,'#24463d');
 g.save();if(rev){g.translate(360,0);g.scale(-1,1)}
 let lane=[{x:40,y:y-14},{x:40,y:q.door+30}];
 const kind=Math.floor(map/9);
 if(kind)lane.splice(1,0,{x:kind===2?22:50,y:y+dh*.27},{x:kind===2?51:27,y:y+dh*.44});
 SupperRooms.lane(g,lane.slice(1).map((v,k)=>[lane[k],v]),map);
 for(let j=0;j<6;j++){const yy=y+24+j*(dh-45)/6;
  B(4,yy,5,28,'#466956');B(6,yy+1,1,19,'#73845e')
 }
 SupperRooms.paint(g,i,74,y,282,dh,map,true);
 B(46,q.door-48,30,96,'#8d5831');B(47,q.door-45,24,90,'#cd9a5c');
 for(let i=-2;i<=2;i++)B(48,q.door+17*i,19,1,'#9f7144');
 B(63,q.door-51,32,102,ink);B(66,q.door-49,27,98,'#eed3a2');B(69,q.door-47,3,94,'#b98857');
 for(let k=0;k<3;k++)B(74+k*6,q.door-45,1.1,90,'#bd945e');
 for(const [x,yy] of q.slots){
  R(g,x-32,yy-25,64,50,10,'rgba(255,246,191,.13)');
  g.lineWidth=1;g.strokeStyle='rgba(89,57,35,.35)';g.stroke()
 }
 g.restore()
}
function pos(q,c,r){
 const fraction=P.clamp(c.dist/r.length,0,1),p=1-fraction,kind=Math.floor(q.map/9);
 const drift=kind===0?0:kind===1?Math.sin(2*Math.PI*p)*8:Math.sin(2*Math.PI*p)*-8;
 const spread=(c.slot-1)*31*(1-c.inside/203);
 return [40+drift+(c.inside||0),q.y+54+(q.door+14+spread-q.y-54)*p]
}
function over(g,x,y,w,h,frac,color){
 R(g,x,y,w,h,h/2,'#3c302b');if(frac>0)R(g,x+1,y+1,Math.max(1,(w-2)*P.clamp(frac,0,1)),h-2,h/2,color)
}
function game(g,s,q,ghost=false){
 const r=s.squad[q.i],t=s.t,p=Pantry.power(r),power=p.ok,guide=!r.tiles.some(m=>m&&Pantry.menu[m.id].f<=4);
 const {box:B,oval:O,shape:S,pen:L,group:G}=HearthIllustration.tools(g),back=(x)=>q.rev?360-x:x;
 function label(v,x,y,w,px,fg=cream,bg=dark){
  g.save();if(q.rev){g.translate(x*2,0);g.scale(-1,1)}
  R(g,x-w/2,y-px,w,px+6,5,bg);T(g,v,x,y+1,w-3,px,fg);g.restore()
 }
 g.save();g.beginPath();g.rect(0,q.y,360,q.height);g.clip();g.lineCap='round';g.lineJoin='round';
 if(q.rev){g.translate(360,0);g.scale(-1,1)}
 if(!s.raid)for(let k=0;k<8;k++){
  const [x,y]=q.slots[k],m=r.tiles[k];
  if(!m){
   const hot=k===6&&guide&&!ghost;
   if(hot)SupperRooms.mount(g,x,y,66,52,false,true,true,false);
   L(hot?'#925412':'rgba(87,55,34,.6)',2,x-5,y,[x+5,y]);L(hot?'#925412':'rgba(87,55,34,.6)',2,x,y-5,[x,y+5]);
   continue
  }
  const kick=m.kick?Math.max(0,1-(t-m.kick)/220):0,off=!power&&Pantry.menu[m.id].power>0;
  device(g,m.id,x,y,1.17,kick);
  label(off?'缺电':String(m.l),x+17,y+15,off?34:19,12,cream,off?'#863721':dark)
 }
 const recoil=r.hitDoor?Math.max(0,1-(t-r.hit)/230):0;
 if(r.door>0){
  G(74,q.door,0,false,()=>{
   B(0,-47,12,94,ink);B(1,-46,10,92,'#924928');
   for(let k=-2;k<=2;k++){B(1+2*recoil,-44+(k+2)*18,7,16,k%2?'#b66b3a':'#c57742')}
   for(let u of [-39,39]){B(-1,u-2,15,5,'#563320');B(-1,u-2,15,2,gold)}
   O(4,0,4,4,ink);O(4,0,2.5,2.5,gold);
   if(r.door<r.maxDoor*.5)L('#653021',1.5,2,-22,[7,-10],[3,-6],[8,3])
  })
 }
 const [cx,cy]=q.chef;
 if(!s.raid&&s.travel>t&&s.home===r.i){
  const u=1-(s.travel-t)/(1500+300*Math.abs(s.from-s.home));
  Cast.chef(g,s.look,92+(cx-92)*u,cy,1.02,t,1,210*u)
 }else if(r.hp>0)Cast.chef(g,s.raid?0:s.look,cx,cy,1.18,t,-1,null,r.hitDoor?0:Math.max(0,1-(t-r.hit)/300));
 if(!s.raid&&r.safe)label('盾 '+r.safe,cx,cy-77,48,12,gold);
 if(!s.raid&&r.ward)label('盾 '+r.ward,113,q.door+17,47,12,gold);
 const actors=[];
 if(s.raid){
  const u=s.breach==null?0:P.clamp((t-s.breach-240)/520,0,1),v=s.escape?P.clamp((t-s.escape-240)/950,0,1):0;
  const ax=40+134*u,ay=q.door+14-(q.height*.69)*v;
  if(!r.door&&!s.escape)for(let m=0;m<3-s.food;m++){O(209+m*12,q.door,7,5,ink);O(209+m*12,q.door-2,6,4,gold)}
  if(v<1)actors.push({x:ax-134*u*Math.min(1,v*2),y:ay,j:-3,kind:s.avatar,role:'raid',wind:s.pounce?.start??-1,
    hurt:s.hurt,walk:v>0?260*v:u>0&&u<1?134*u:null,tip:34,escape:v>0});
  Cast.cat(g,[2,7,10][s.ally],35,q.door-66,.71,1,t)
 }else for(const c of r.cats){
  const [x,y]=pos(q,c,r);actors.push({...c,x,y,tip:34,walk:c.dist>0||(c.inside>0&&c.inside<203)?c.walk:null})
 }
 actors.sort((a,b)=>a.y-b.y||a.j-b.j);
 for(const c of actors){
  const u=c.wind>=0?P.clamp((t-c.wind)/480,0,1):0;
  const hit=SupperBeats.flinch((t-c.hurt)/360);
  if(c.wind>=0&&u<.5&&!(c.ice>t)){g.strokeStyle='#ffb554';g.lineWidth=2.1;g.beginPath();g.arc(c.x,c.y-2,21,-Math.PI/2,-Math.PI/2+4*Math.PI*u);g.stroke()}
  Cast.cat(g,c.kind,c.x,c.y,c.boss?1.04:.94,c.escape?-1:1,c.ice>t?c.ice:t,{walk:c.walk,hit,ice:c.ice>t,boss:c.boss,attack:c.wind>=0,tip:c.tip,strike:SupperBeats.attack(u),wind:Math.sin(2*Math.PI*u)});
  if(c.max)over(g,c.x-16,c.y-46,32,5,c.hp/c.max,c.ice>t?'#91dcff':'#ffd072')
 }
 
 if(s.raid&&s.incoming-t<800&&!s.escape&&!s.ending){
  const u=1-Math.max(s.incoming-t,0)/800,ax=actors[0]?.x||40;
  HearthMotion.bolt(g,cx+(ax-cx)*u,cy-17,ax-cx,0,false,1.55)
 }
 for(const h of r.shots){
  const target=actors.find(a=>a.j===h.j);if(!target)continue;
  const [x0,y0]=q.slots[h.k],x=x0-18,y=y0-8,dx=target.x-x,dy=target.y-y-17;
  const u=P.clamp((t-h.from)/(h.to-h.from),0,1);
  HearthMotion.bolt(g,x+u*dx,y+u*dy,dx,dy,h.f===1,1.35)
 }
 for(const event of r.fx){
  const {type,slot:k,at}=event;
  const u=(t-event.t)/560;if(u<0||u>=1)continue;
  let [x,y]=at?pos(q,at,r):k>=0?q.slots[k]:k===-2?[cx,cy]:k===-3?[actors[0]?.x||40,actors[0]?.y||q.door]:[74,q.door+17];
  y-=17;
  if(type===6&&event.who>=0&&k===-1){
   const feline=actors.find(a=>a.j===event.who);if(feline)y=feline.y-14
  }
  if(type===9){
   for(let j=0;j<3;j++)O(x+13*(j-1)*u,y-20*u,3-2*u,3-2*u,'rgba(255,248,194,'+(1-u)+')')
  }else if(type===8){
   if(event.amt>0&&u<.84)label('+'+event.amt,x,y-29*u,39,14,gold)
  }else if(!SupperBeats.fx(g,type,x,y,46,u))HearthMotion.touch(g,type,x,y,48,u)
 }
 label(r.door?'门 '+r.door:'破门',83,q.door+59,62,13,r.door?cream:'#fff5b8',r.door?dark:'#873d2d');
 g.restore()
}
function overview(g,s,y,h){
 const {box:B,pen:L,oval:O}=HearthIllustration.tools(g),kind=Math.floor(s.map/9),mid=h*.5+y;
 const w=143,bh=(h-56)/2,points=[];
 for(let i=0;i<4;i++){
  const r=s.squad[i],xx=i%2===0?7:210,yy=y+6+Math.floor(i/2)*(bh+44);
  points.push([xx,yy,w,bh]);SupperRooms.paint(g,i,xx,yy,w,bh,s.map,true);
  R(g,xx,yy,w,27,6,r.i===s.home?'#125445':dark);T(g,(r.i===s.home?'我 · ':'')+P.rooms[i],xx+w/2,yy+19,w-6,15,cream);
  if(r.hp)Cast.chef(g,r.i===s.home?s.look:i,xx+(i%2?42:101),yy+bh*.70,.95,s.t,i%2?1:-1);
  if(r.cats.length)Cast.cat(g,r.cats[0].kind,xx+(i%2?108:38),yy+bh*.7,.84,i%2?-1:1,s.t);
  if(r.tiles.some(Boolean)){const icon=r.tiles.find(Boolean);device(g,icon.id,xx+71,yy+bh*.394,.71)}
  R(g,xx+3,yy+bh-29,w-6,26,6,r.cats.length?'#763d27':dark);
  T(g,r.hp?'门 '+r.door+'  ·  猫 '+r.cats.length:'失守',xx+w/2,yy+bh-10,w-9,14,gold);
  if(r.i===s.home){g.strokeStyle=gold;g.lineWidth=2.8;g.strokeRect(xx,yy,w,bh)}
 }
 const a=y+bh*.69,c=y+bh+44+bh*.69;
 let pairs=[[[149,a],[211,a]],[[149,c],[211,c]],[[180,a],[180,c]]];
 if(kind===1)pairs=[[[149,a],[185,a]],[[185,a],[185,mid]],[[185,mid],[170,mid]],[[170,mid],[170,c]],[[170,c],[211,c]],[[185,a],[211,a]],[[149,c],[170,c]]];
 if(kind===2)pairs=[[[149,a],[211,a]],[[149,c],[211,c]],[[167,a],[167,c]],[[193,a],[193,c]]];
 for(const [start,end] of pairs){L(ink,14,...start,end);L('#d6a266',10,...start,end)}
 O(180,mid,14,14,'#733820');O(180,mid,11,11,gold);
 return points
}
return {device,plan,floor,game,overview}
})();
