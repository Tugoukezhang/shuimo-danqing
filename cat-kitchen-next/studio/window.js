/* 窗边的晚餐 | Original canvas scene. 360 logical units wide.
   No external textures, random decoration, image frames or pixel buffers.
   Coordinates are painter's paths. Each group lives on its own clock/transform. */
const HearthIllustration=(()=>{
 const TAU=Math.PI*2,ink='#412e32',wood='#884738',line='#603337',cream='#fff1cc';
 function tools(g){
  function shape(color,points,edge,width=1.6){
   g.beginPath();g.moveTo(points[0],points[1]);
   for(let i=2;i<points.length;i++){const a=points[i];
    if(a.length===2)g.lineTo(...a);else if(a.length===4)g.quadraticCurveTo(...a);else g.bezierCurveTo(...a);
   }
   if(color){g.closePath();g.fillStyle=color;g.fill()}
   if(edge){g.lineWidth=width;g.strokeStyle=edge;g.stroke()}
  }
  function oval(x,y,rx,ry,c,tilt=0){
   g.beginPath();g.ellipse(x,y,rx,ry,tilt,0,TAU);g.fillStyle=c;g.fill()
  }
  function box(x,y,w,h,c){g.fillStyle=c;g.fillRect(x,y,w,h)}
  function group(x,y,rot,mirror,fn){g.save();g.translate(x,y);if(rot)g.rotate(rot);if(mirror)g.scale(-1,1);fn();g.restore()}
  function wash(y,h,a,b,c){
   if(!g.createLinearGradient)return b;
   const fill=g.createLinearGradient(0,y,0,y+h);
   fill.addColorStop(0,a);fill.addColorStop(.57,b);fill.addColorStop(1,c);return fill
  }
  function pen(c,w,...p){shape(null,p,c,w)}
  return {shape,oval,box,group,wash,pen}
 }
 function kitchen(g,H,ms){
  const {shape:S,oval:O,group:G,box:B,wash:W,pen:L}=tools(g);
  const T=(ms||0)/1000,pi=Math.PI,w=Math.sin(T*1.6),lid=H-212;
  const sill=lid-83,extra=Math.min(1,Math.max(0,(H-640)/138));
  g.save();g.lineCap='round';g.lineJoin='round';
  B(0,0,360,H,'#173936');
  B(0,0,360,sill+8,W(0,sill,'#142f32','#28625d','#538373'));
  // Arched sash. The horizon, cat and counter move with the sill. Extra
  // portrait height is extra sky and distant hills, never a stretched animal.
  g.beginPath();g.moveTo(5,sill);g.lineTo(5,206);g.bezierCurveTo(10,104,350,104,355,206);g.lineTo(355,sill);g.closePath();
  g.strokeStyle='#102e2e';g.lineWidth=17;g.stroke();g.strokeStyle='#edb86b';g.lineWidth=9;g.stroke();g.strokeStyle='#8a4e36';g.lineWidth=5;g.stroke();
  g.save();g.clip();
  B(0,123,360,sill-111,W(127,sill-132,'#72bcb6','#ffe0a0','#fc9c61'));
  const horizon=sill-109-48*extra;
  O(90,horizon-30,35,35,'#ffe8a4');O(90,horizon-30,27,27,'#fff6cd');
  for(const [x,y,k] of [[32,horizon-46,.75],[223,horizon-58,1],[86,horizon-13,.61]]){
   G(x+3*Math.sin(T*.27),y,0,false,()=>{g.scale(k,k);S('#fff1ca',[-26,1,[-18,-5,-12,-3,-8,-5],[-4,-18,10,-20,18,-10],[28,-12,34,-8,35,-5],[49,-4,58,-1,61,1],[20,4,-6,1,-26,1]])})
  }
  G(0,horizon,0,false,()=>{
   S('#a4b8a0',[0,7,[43,-21,52,-23,81,4],[110,-12,133,9,154,10],[207,-7,225,-27,269,-15],[300,-8,326,-24,360,-8],[360,224],[0,224]]);
   S('#729889',[0,24,[54,7,60,-4,108,23],[154,47,215,8,245,15],[295,16,325,-12,360,3],[360,220],[0,220]]);
   S('#487e70',[0,40,[50,23,94,57,141,47],[204,27,256,49,289,25],[343,4,353,18,360,16],[360,190],[0,190]]);
   for(const [x,y,b] of [[29,44,19],[53,55,28],[90,41,15],[265,46,19],[292,34,26],[315,31,16]]){
    B(x,y,b,24,'#e9c38c');B(x+b*.68,y,b*.32,24,'#bd8461');
    B(x+b*.6,y-12,4,12,'#a25244');S('#ad503c',[x-5,y+2,[x+b*.27,y-11],[x+b*.85,y-11],[x+b+5,y+2]]);
    S('#f08851',[x-5,y+1,[x+b*.27,y-11],[x+b*.58,y+1]]);
    B(x+4,y+5,4,7,'#406260');B(x+b-5,y+5,3,7,'#ffdd89')
   }
   S('#2f6857',[0,66,[29,35,43,70,63,61],[94,49,116,89,182,65],[227,39,276,64,301,53],[330,38,346,60,360,42],[360,200],[0,200]]);
   for(let j=0;j<3;j++)L('#497970',1.25,221+j*15,-27-j%2*5,[224+j*15,-29-j%2*5,226+j*15,-26-j%2*5],[228+j*15,-30-j%2*5,231+j*15,-30-j%2*5]);
  });
  for(let k of [42,312]){
   B(k,121,9,sill-121,wood);B(k+1,125,2,sill-125,'#ffd88d')
  }
  // Curl behind the silhouette, alternating bands along its own spline.
  G(263,sill-18,.085*Math.sin(1.7*T),false,()=>{
   const c=[-14,15,[47,1,41,-65,13,-57],[4,-55,3,-48,7,-44]];
   L(line,24,...c);L('#d87939',20,...c);L('#f6a448',16,...c);
   L('#b7542f',5,14,-26,[24,-23,33,-23]);L('#b7542f',5,10,-12,[16,-10,22,-3]);L(cream,17,14,-57,[8,-56,4,-50,7,-44])
  });
  // A compact horizon on small phones, a bigger character where room allows.
  const k=1+.12*extra;
  G(178,sill-4,0,false,()=>{
   g.scale(k,k);
   S('#be552e',[-68,7,[-65,-55,-27,-56,18,-54],[74,-48,82,-30,84,7]],line,3);
   S('#ffe5b1',[-34,6,[-27,-40,29,-57,44,6]]);
   const p=(T+1.1)%5.6,look=Math.max(0,Math.min(1,(p-.6)*3,(4.65-p)*2));
   const blink=Math.max(0,1-Math.abs(p-1.27)/.115,1-Math.abs(p-4.18)/.115);
   G(0,-65+1.6*w+3.1*look,-.04-.036*look,false,()=>{
    const gold=W(-68,119,'#ffcb66','#fa9a3e','#df642f');
    for(const dir of [-1,1])G(dir*47,-26,dir*(.08+.20*Math.max(0,1-Math.abs(p-(dir===1?2.42:2.55))/.18)),dir<0,()=>{
     S('#ef8535',[-28,-7,[-15,-28,14,-57,19,-52],[26,-45,26,-5,17,19]],line,3.5);
     S('#ae4834',[-16,-8,[7,-39,15,-41],[20,-33,17,-9,14,6]]);
     S('#f89575',[-10,-7,[4,-24,12,-31],[10,-19,17,-9,12,0]]);
     L('#ffcf6e',2.5,-21,-15,[-13,-25,8,-44,16,-48])
    });
    S(gold,[-67,-15,[-57,-53,-27,-54,-6,-53],[32,-55,62,-43,67,-15],[73,-3,67,2,75,9],[71,10,68,10],[76,22],[70,21],[63,43,36,54,0,53],[-40,54,-65,39,-72,23],[-78,23],[-69,10],[-76,9],[-68,3,-71,-5,-67,-15]],line,3.1);
    S('#fff0c9',[-68,16,[-45,23,-29,7,-18,3],[-5,-4,-9,-30,1,-29],[12,-25,6,2,23,7],[43,17,56,20,69,14],[67,34,36,53,0,51],[-34,51,-61,38,-68,16]]);
    for(const d of [-1,1])G(0,0,0,d<0,()=>{
     S('#bf522e',[11,-51,[20,-49,29,-48],[23,-37,17,-32,16,-27],[11,-33,10,-43,11,-51]]);
     S('#b7502a',[62,-18,[68,-10,67,-5],[55,-4,49,-5,43,-9]]);
     S('#be5326',[68,0,[70,5,70,9],[56,9,52,6,48,3]]);
     S('#ffe0a0',[20,-22,[26,-30,37,-25,39,-21],[29,-23,25,-18,20,-22]]);
     O(43,19,10,4.1,'#ef9a72',-.16);
     L('#774034',1.8,45,20,[62,12,86,14]);L('#774034',1.65,44,24,[63,23,81,32]);
     G(27,2,0,false,()=>{
      if(blink>.90){L(ink,3.7,-11,1,[0,-4,11,1]);return}
      const hh=15*(1-blink);
      O(0,0,12.4,hh,ink);O(0,1,10.4,hh*.86,'#8ca758');O(0,hh*.38,8.4,hh*.41,'#fed165');
      O((-2-2*look)*d,hh*(.03+look*.11),7.6,hh*.82,'#28232c');
      O(-4*d,hh*(-.40+.12*look),3.6,hh*.24,'#fffce9');O(2*d,hh*.29,1.3,hh*.09,cream)
     })
    });
    S('#ca5e4f',[-6,13,[-5,10,5,10,6,13],[2,19,0,18],[-3,17,-6,13]],'#763431',1.5);
    L(ink,2.1,-11,22,[-9,27,-1,26,0,19],[2,26,8,27,11,22]);
    L('#fff9e7',1.8,-3,13,[0,12,2,13]);
    L('#ffd877',2.6,-48,-37,[-41,-43,-35,-45,-30,-45])
   })
  });
  g.restore();
  // Curtain panels, over the opening and behind the food and cat's paws.
  for(const sign of [-1,1])G(sign<0?0:360,0,0,sign>0,()=>{
   const a=sill-84+3*w;
   S('#863e33',[0,103,[65,143],[64,a-58,39,a-13,29,a],[49,a+29,46,sill+5],[0,sill+5]]);
   S('#d66b48',[0,107,[55,140],[48,a-35,34,a-12,22,a],[43,a+31,40,sill],[0,sill]]);
   S('#ef9862',[4,125,[21,129],[36,a-50,23,a],[13,a+28,18,sill],[5,sill]]);
   L('#ffe0a2',2,40,140,[42,a-41,22,a],[31,a+37,28,sill]);
   L('#9a453c',2,13,137,[6,a-38,15,a]);
   S('#eba740',[0,a-11,[33,a-5],[34,a+1],[0,a+6]],line,1.5);
   O(30,a,5,5,'#ffdc89');L('#dba046',3,30,a,[39,a+4,42,a+16]);O(42,a+16,3.4,6,'#e9b259')
  });
  G(0,sill,0,false,()=>{
   B(0,-4,360,15,wood);B(0,-4,360,3,'#ffd58b');
   S(W(8,87,'#e9a561','#c37643','#8c4336'),[0,7,[360,7],[360,97],[0,97]]);
   for(const k of [21,53,82])L('#99523b',1.5,0,k,[126,k-2,241,k+1,360,k]);
   L('#f9ca82',1.5,92,56,[140,55,204,54]);L('#efaa63',2,261,31,[285,29,331,31]);
   S('#f2dba3',[0,31,[149,21],[211,85],[0,97]]);
   for(let j=0;j<4;j++)L('#cf7050',5,0,37+j*15,[152+j*15,27+j*15]);
   for(let j=0;j<5;j++)L('#cd704e',5,9+j*29,32-j*2,[23+j*36,88]);
   // Paw stops on the plank. Only the right foreleg reaches for the pie.
   const reach=Math.pow(Math.max(0,Math.sin((T-1.1)*TAU/5.6)),2);
   for(let dir of [-1,1]){
    const r=dir>0?reach:0,x=178+dir*52-17*r,y=5+25*r;
    O(x+3,y+7,24,8,'rgba(87,39,32,.28)');
    S('#e38039',[x-14,-18,[x+19,-17],[x+20,y+3],[x-18,y+6]],line,2.4);
    S(cream,[x-21,y,[x-18,y-18,x+14,y-18,x+20,y-4],[x+28,y+13,x+10,y+16,x+3,y+13],[x-6,y+17,x-24,y+14,x-21,y]],line,2.6);
    for(let i of [-7,6])L('#b57752',1.8,x+i,y+12,[x+i-2,y+6,x+i+1,y+4]);
   }
   // Ceramic dish and slashed, glazed pie.
   G(153,54,-.04,false,()=>{
    O(5,11,69,16,'rgba(79,37,28,.37)');O(0,4,69,20,'#33545a');O(0,0,69,19,'#fff0bf');O(0,0,59,14,'#659892');
    S('#983f24',[-53,-4,[-48,7,-41,15,-1,14],[37,15,48,7,54,-4]],line,2.1);
    O(0,-5,56,16,'#c05d27');S(W(-32,35,'#fff196','#f6b344','#c86c29'),[-53,-5,[-43,-43,41,-44,53,-5],[41,7,-35,12,-53,-5]],'#853b23',2);
    for(let j of [-1,0,1])G(j*20,-21+j*j*3,.57,false,()=>{O(1,0,4.5,9,'#ffde78');O(-1,0,3.1,8,'#a84a21')});
    for(let i=-4;i<=4;i++)O(i*12,3-i*i*.46,5.6,2.6,'#ffca56');
   });
   // Heat dissipates before touching the face.
   for(let j=0;j<2;j++){
    const u=(T*.48+j*.5)%1,ty=28-u*24;
    g.save();g.globalAlpha*=.72*Math.sin(u*pi);L('#fffad8',2.6,149+j*15,ty,[139+j*15,ty-9,161+j*15,ty-11,151+j*15,ty-23]);g.restore()
   }
   G(301,45,0,false,()=>{
    O(2,12,51,12,'#8e4734');O(4,-12,41,34,ink);O(0,-12,41,34,'#24675e');O(0,-26,40,13,'#43877b');
    S('#32776a',[-33,-17,[-55,-43],[-67,-43],[-49,-33],[-38,-4]],ink,2);
    L(ink,10,28,-31,[63,-49,61,-1,32,-5]);L('#b4653f',5,28,-31,[63,-49,61,-1,32,-5]);
    O(0,-34,33,9,ink);O(-1,-36,32,8,'#6ca284');O(-1,-42,9,6,'#532f2d');O(-3,-44,6,3,'#ffce73');
    L('#a1c99a',4,-28,-17,[-32,-7,-23,2]);L('#f7cf89',2,-33,-26,[-15,-20,20,-20,34,-26])
   });
   G(26,47,0,false,()=>{
    for(let j=0;j<7;j++){
     const a=(j-3)*.42+.08*w;
     G(0,-19,a,false,()=>{S(j%2?'#255849':'#608744',[-2,0,[-16,-17,-6,-30,1,-38],[14,-23,11,-8,-2,0]]);L('#bfd07c',1,0,0,[0,-22])})
    }
    S('#a54430',[-26,-22,[27,-22],[19,9],[-19,9]],ink,2);B(-28,-25,57,9,'#f18b48');B(-24,-11,46,3,'#ffbf6d')
   });
   B(0,78,360,6,'#874332');B(0,78,360,2,'#ffc477');B(0,84,360,12,'#422c2c')
  });
  // Mark and title. Leave the quality/mute row and live notice to the host.
  g.save();g.textAlign='center';g.font='900 39px "STKaiti","Kaiti SC","Noto Serif CJK SC",serif';
  g.fillStyle='#122827';g.fillText('别让猫进厨房',181,99,290);g.fillStyle='#fff0c7';g.fillText('别让猫进厨房',180,95,290);g.restore();
  for(const sx of [35,325])G(sx,83,0,sx>180,()=>{
   L('#f0bf67',2.2,-14,10,[1,8,9,-10]);O(-6,-1,4,8,'#e5a858',-.53);O(9,4,4,8,'#f6ca77',.96)
  });
  g.restore();
 }
 return {kitchen,tools}
})();
