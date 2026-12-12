/* Perspective is the existing projected room rectangle. The counter is above
   build clearance. Edge inlay, shadows and light are under every actor. */
const SupperRooms=(()=>{
 'use strict';
 const themes=[
  {ink:'#573830',deep:'#633a2e',wood:'#a35838',face:'#b97347',edge:'#edb77c',light:'#f8d499',shadow:'#996243',floor:['#d0a16e','#e6bc84','#c7885a'],outside:'#27453f',beam:'#a9573b',lane:'#dca169',tile:'#bd8962'},
  {ink:'#283d39',deep:'#334941',wood:'#487664',face:'#6f9077',edge:'#bbbd87',light:'#fbdfa0',shadow:'#91815c',floor:['#b5ae83','#e1d3a1','#b1a476'],outside:'#193e3b',beam:'#39765f',lane:'#d0ba83',tile:'#849677'},
  {ink:'#37323a',deep:'#473b42',wood:'#6c5250',face:'#84655b',edge:'#ce9562',light:'#ffd993',shadow:'#6e655f',floor:['#91847d','#c2b39d','#988d88'],outside:'#232f42',beam:'#3b5865',lane:'#c39a73',tile:'#857771'}
 ];
 const skies=[
  ['#7eb9b9','#ffda94','#71917b','#3f7062','#faf5cd'],
  ['#83b7cc','#f0e9bb','#7f9e86','#3f7453','#fff4be'],
  ['#af908e','#ffb96b','#976858','#684c4c','#ffdf99'],
  ['#5b7891','#ebad80','#7a7176','#425264','#ffe4ac']
 ];
 const kettles=['#963d2c','#22685d','#b2622e','#37576a'];
 function finish(g,t){
  const {box:B,oval:O,shape:S,pen:L,group:G,wash:W}=HearthIllustration.tools(g);
  function herb(x,y,k,flower){
   G(x,y,0,false,()=>{
    g.scale(k,k);
    O(1,0,8,1.6,'#5d3c33');
    S('#a45133',[-6,-6,[6,-6],[4,0],[-4,0]]);
    B(-5.5,-5,2,4,'#df8e52');B(-7,-7,14,2,'#e7b169');
    S('#285445',[0,-6,[-3,-11,-11,-9,-12,-15],[-4,-16,0,-13,0,-6]]);
    S('#487347',[0,-7,[-5,-16,-1,-16,0,-20],[5,-16,5,-13,0,-7]]);
    S('#5f904b',[1,-7,[4,-15,7,-14,10,-15],[10,-9,5,-8,1,-7]]);
    L('#a2b75c',.95,-1,-8,[-3,-12,-8,-13]);
    if(flower){O(-4,-14,2.3,2.3,'#e47241');O(4,-16,1.7,1.8,'#ffbf54')}
   });
  }
  function crock(x,y,c){
   O(x,y+1,6,1.4,'#593e36');B(x-4,y-8,8,8,c);B(x-3,y-6,1,5,'#ffdea3');
   B(x-4.5,y-9,9,2,t.ink);B(x-3,y-9,6,1,t.edge);
  }
  function kettle(x,y,c){
   G(x,y,0,false,()=>{
    O(2,0,15,2.2,t.deep);
    L(t.ink,2.4,-6,-9,[-5,-20,8,-20,8,-8]);L(t.edge,.8,-5,-14,[-1,-19,5,-15]);
    S(c,[-8,-7,[-16,-12],[-18,-11],[-14,-8],[-10,-2],[-7,-1]],t.ink,1.15);
    S(c,[-7,-10,[-13,-7,-10,0,-6,0],[6,0],[12,-1,11,-8,7,-10]],t.ink,1.1);
    S('rgba(35,25,38,.24)',[0,-.6,[7,-3,7,-6,6,-10],[14,-6,8,0,6,0]]);
    L('#f4bc70',1.2,-9,-4,[-4,-2,6,-3]);L('#ffe0ae',1.45,-6,-7,[-5,-8,-4,-8]);
    B(-7,-11,14,1.6,'#ffce7b');O(0,-12,2.5,1.6,t.deep)
   })
  }
  return {herb,crock,kettle}
 }
 function paint(g,i,x,y,w,h,map,portrait){
  if(w<=0||h<=0||x>=362||x+w< -2)return;
  const m=Math.max(0,Math.min(2,Math.floor(map/9))),n=map%9,t=themes[m];
  const {box:B,oval:O,shape:S,pen:L,group:G,wash:W}=HearthIllustration.tools(g);
  const {herb,crock,kettle}=finish(g,t),sky=skies[(Math.floor(n/3)+m+(m===2?1:0))%4];
  const wall=portrait?Math.min(h*.26,w*.31):h*.26,rim=w*.022,fh=h-wall-rim,rw=w-2*rim;
  g.save();g.translate(x,y);g.lineJoin='round';g.lineCap='round';
  B(-1,2,w+2,h+1,'rgba(17,26,25,.54)');B(0,0,w,h,t.ink);
  B(rim,wall,rw,fh,W(wall,fh,...t.floor));
  // A quiet plane with broad alternating washes and staggered seams.
  g.save();g.translate(rim,wall);g.scale(rw/160,fh/120);
  const rows=m===0?9:6,cols=m===0?3:6;
  g.beginPath();
  for(let j=0;j<rows;j++){
   const q=120*j/rows,r=120/rows;
   if(j%2===0)B(0,q,160,r,'rgba(255,245,193,.08)');
   g.moveTo(0,q);g.lineTo(160,q);
   for(let l=1;l<cols;l++){
    const left=160*(l+(m===0?[-.3,.24,-.08][j%3]:0))/cols;
    g.moveTo(left,q);g.lineTo(left,q+r)
   }
  }
  g.strokeStyle='rgba(76,46,34,.19)';g.lineWidth=.55;g.stroke();
  if(m===0){
   L('rgba(120,66,32,.22)',.65,8,20,[14,19,30,21,35,19],[37,18,40,19,46,18]);
   L('rgba(255,233,170,.36)',.55,103,84,[118,87,138,83,150,85]);
   L('rgba(112,60,30,.18)',.72,125,17,[131,18,141,16,150,17]);
   L('rgba(139,78,42,.24)',.7,12,99,[21,98,28,101,38,99])
  }else{
   for(let j=1;j<=5;j+=2)for(let k=1;k<=5;k+=2){
    const a=j*160/6,b=k*20;S('rgba(63,73,60,.19)',[a-2,b,[a,b-1.6],[a+2,b],[a,b+1.6]])
   }
  }
  // The diagonal light actually shares the window's width and mullions.
  const dir=(i%2?-1:1),extent=68+6*(n%3),slant=dir*(17+(n%3)*4);
  const light=m===2?'rgba(255,214,142,.16)':'rgba(255,242,173,.23)';
  for(const [u,v] of [[1,30],[32,65]])for(const [a,b] of [[0,.305],[.345,.66],[.7,1]]){
   const x0=50+60*a,x1=50+60*b;
   S(light,[x0+slant*u/65,u*extent/65,[x1+slant*u/65,u*extent/65],[x1+slant*v/65,v*extent/65],[x0+slant*v/65,v*extent/65]]);
  }
  // The far and side shadows establish a wall height without encroaching on actors.
  B(0,0,160,16,W(0,16,'rgba(61,33,26,.36)','rgba(73,52,40,.085)','rgba(70,51,43,0)'));
  S('rgba(71,41,36,.12)',[0,0,[8,0],[5,111],[0,120]]);
  B(155,0,5,120,'rgba(68,45,32,.11)');
  B(0,115,160,5,'rgba(86,44,26,.11)');
  // A woven threshold runner lies at the foot of the room, not at a false door.
  const rug=(i%2===0?16:85);
  B(rug,107,59,10,'rgba(57,31,27,.21)');B(rug,106,58,10,t.beam);
  B(rug+1,107,56,.7,t.edge);B(rug+1,114,56,.7,t.edge);
  for(let p=0;p<3;p++){const cx=rug+15+14*p;S(t.edge,[cx-4,111,[cx,109],[cx+4,111],[cx,113]])}
  B(0,118.5,160,1.5,t.edge);g.restore();
  // Wall units, cream worktop, tiled splashback. Keep a clear horizon line.
  g.scale(w/160,wall/42);B(1,1,158,40,t.wood);
  B(2,3,156,32,W(2,33,t.shadow,t.floor[1],t.edge));
  B(2,33,156,8,t.deep);B(2,33,156,3,t.light);B(2,36,156,1,t.face);
  B(2,40,156,1,t.edge);
  for(const dx of [0,112]){
   B(dx+4,2,40,14,t.deep);
   for(const l of [0,19]){
    B(dx+5+l,3,18,11,t.face);B(dx+6+l,4,16,8,t.wood);B(dx+6+l,13,16,1,t.edge);
    O(dx+7+l+(l?1:13),10.5,1.05,1.05,t.light)
   }
   B(dx+3,16,42,2,t.edge);B(dx+4,18,41,2,'rgba(73,37,26,.23)');
   B(dx+4,26,41,.55,t.face)
  }
  B(45,1,70,32,t.ink);B(47,2,66,29,t.edge);B(49,3,62,26,W(3,26,sky[0],sky[1],sky[4]));
  O(61+n%3*11,11,5,5,sky[4]);
  S(sky[2],[49,21,[56,10,65,16,77,18],[85,15,96,6,111,14],[111,29],[49,29]]);
  S(sky[3],[49,21,[59,16,75,28,90,21],[99,17,105,19,111,17],[111,29],[49,29]]);
  if(m===0){
   B(87,19,12,8,t.light);B(92,22,3,5,t.deep);S('#a35036',[84,20,[91,14],[97,14],[102,20]]);
  }
  for(const left of [68,90]){B(left,2,2.2,27,t.deep);B(left,2,.7,26,t.light)}
  B(48,14,64,1.7,t.wood);B(46,29,68,3,t.face);B(44,29,72,1,t.light);
  if(m===2){
   O(80,14,11,11,t.ink);O(80,14,9.7,9.7,t.light);O(80,14,8.5,8.5,'#f7e8be');
   L(t.deep,1.3,76,10,[80,14],[85,10]);O(80,14,1.2,1.2,t.wood)
  }else if(m===1){
   for(const p of [54,105]){L(t.deep,.7,p-6,2,[p,14],[p+5,2]);herb(p,19,.68,false)}
  }else{
   for(const q of [false,true])G(q?160:0,0,0,q,()=>{
    S(i%2?'#bd6c39':'#a94834',[46,1,[63,1],[61,9,54,16,52,18],[58,28],[46,28]]);
    L('#ffd393',.85,59,2,[56,12,50,18],[53,24,54,27]);
    B(46,17,8,1.5,'#eabd74')
   });
  }
  const c=kettles[(i+n)%4];
  if(i===1){herb(17,33,1.17,true);crock(32,32,'#617b64')}
  else{kettle(25,33,c);if(w>180)crock(39,32,t.beam)}
  if(i===2){crock(124,32,'#bb5c38');herb(140,33,1.1,false)}
  else if(i===3){crock(124,32,'#3e675c');crock(135,32,'#b36633');crock(146,32,'#655242')}
  else{
   O(135,32,17,2.3,t.ink);O(135,29.3,12,4.7,'#ab5a2d');O(133.8,28.4,10,4.1,'#e6a750');
   L('#ffe1a0',1.45,128,26,[131,29]);L('#ffe1a0',1.45,134,25,[137,28])
  }
  if(w>180&&wall>=40){herb(64,32,.78,i===0);herb(102,33,.66,i===1)}
  B(1,.7,158,1.4,t.light);g.restore()
 }
 function lane(g,edges,map){
  const t=themes[Math.floor(map/9)]||themes[0];
  // The central stripe follows exactly the same edges as the game, even at turns.
  g.save();g.lineJoin='round';g.lineCap='round';
  g.beginPath();for(const [a,b] of edges){g.moveTo(a.x,a.y);g.lineTo(b.x,b.y)}
  for(const [width,tone] of [[32,'rgba(26,25,27,.48)'],[28,t.deep],[24,t.edge],[21,t.lane],[14,'rgba(104,57,35,.21)'],[12,'rgba(255,225,162,.33)']]){
   g.strokeStyle=tone;g.lineWidth=width;g.stroke()
  }
  g.restore()
 }
 function mount(g,x,y,w,h,selected,guide,active,occupied){
  if(selected||guide||!active){HearthPlan.mount(g,x,y,w,h,selected,guide,active,occupied);return}
  if(occupied)return;
  const r=Math.min(w*.5-2,28),v=Math.min(h*.5-2,17);
  if(r<6||v<4)return;
  g.save();g.translate(x,y);g.lineCap='round';
  HearthSurface.round(g,-r,-v,2*r,2*v,Math.min(7,v),'rgba(255,241,182,.14)');
  g.strokeStyle='rgba(99,61,36,.34)';g.lineWidth=1;g.stroke();
  g.restore()
 }
 // Non-walkable architecture. All 27 current plans occupy y=91..443.
 // Dormer edges stop at 68. The garden-side roof starts at 465.
 function yard(g,map){
  const {box:B,pen:L,shape:S,oval:O,wash:W,group:G}=HearthIllustration.tools(g);
  const m=Math.max(0,Math.min(2,Math.floor(map/9))),t=themes[m];
  const base=['#213f3b','#153934','#223143'][m],roof=['#466e61','#487462','#3c5264'][m];
  const shade=['#305249','#26534b','#303d51'][m];
  B(-220,-350,800,1270,base);
  B(-8,61,376,405,W(61,405,shade,base,shade));
  for(const flip of [false,true]){
   g.save();g.translate(0,flip?465:68);g.scale(1,flip?1:-1);
   // Broad courses of standing-seam roof run away from the room wall.
   g.beginPath();g.moveTo(-20,0);g.lineTo(380,0);g.lineTo(304,70);g.lineTo(56,70);g.closePath();
   g.fillStyle=W(0,70,shade,roof,shade);g.fill();
   g.save();g.clip();
   for(let j=-2;j<=2;j++){
    L(base,2.2,180+71*j,0,[180+49*j,70]);
    L('rgba(221,225,157,.16)',1.2,183+71*j,0,[183+49*j,70])
   }
   B(0,18,360,2,'rgba(17,42,39,.21)');B(0,49,360,1.5,'rgba(17,42,39,.18)');
   g.restore();
   B(-13,0,386,6,base);B(-13,3,386,2,'#78907a');B(55,68,250,5,base);
   if(!flip){
    // This is an exterior feature, kept separate from the interactable doors.
    G(180,13,0,false,()=>{
     g.scale(1,-1);
     S(base,[-41,0,[-38,-22],[0,-53],[38,-22],[41,0]]);
     S(t.wood,[-33,-4,[-33,-22],[0,-47],[33,-22],[33,-4]]);
     L(t.edge,2.2,-43,-16,[0,-51],[43,-16]);
     L(t.deep,3,-44,-14,[0,-48],[44,-14]);
     if(m===2){
      O(0,-23,17,17,t.deep);O(0,-23,14,14,t.edge);O(0,-23,12,12,t.light);
      L(t.ink,2,-6,-29,[0,-23],[5,-29]);O(0,-23,1.9,1.9,t.ink)
     }else{
      B(-21,-24,42,19,t.ink);B(-19,-22,38,15,W(-22,15,'#f7da88','#d99653','#c97747'));
      for(let j=-1;j<2;j++)B(j*10-1,-22,2,16,t.deep);
      B(-20,-16,40,1.6,t.deep);B(-24,-6,48,2,t.edge);
      O(0,-33,5,5,t.ink);O(0,-33,3,3,t.edge)
     }
    })
   }else{
    B(90,16,69,36,base);B(93,18,63,32,roof);
    B(96,21,57,26,shade);B(95,18,59,2,t.edge);
    for(let j=0;j<3;j++){B(99+18*j,23,15,21,'#699182');B(99+18*j,23,4,21,'#7aa08c')}
   }
   // Overhanging trees stay fully outside the lane and room envelope.
   for(const right of [false,true])G(right?360:0,0,0,right,()=>{
    S(base,[-10,0,[7,5,14,14,18,28],[39,21,55,42,51,55],[80,55,82,77,75,91],[-10,97]]);
    S(roof,[-10,11,[26,11,9,40,25,37],[56,30,39,60,52,59],[73,58,81,79,79,87],[-10,90]]);
    S(shade,[-10,28,[3,22,16,48,14,49],[38,46,36,61,34,68],[60,61,65,83,58,96],[-10,98]]);
    L(base,2.2,7,84,[20,71,23,51]);L(base,1.6,18,68,[31,56,42,54])
   });
   g.restore()
  }
 }
 return Object.freeze({paint,lane,mount,yard});
})();
