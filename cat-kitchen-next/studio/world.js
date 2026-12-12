/* Kitchen plan. All decoration is in world coordinates, behind gameplay.
   The floor starts at the real construction clearance, and routes come from the graph. */
const HearthPlan=(()=>{
 const materials=[
  ['#203e3e','#2b514d','#477363','#673f33','#af673e','#f4bd74','#edd09c','#cd9965','#915737','#fcdf9b','#417464'],
  ['#15383d','#25514c','#417464','#29544c','#568271','#cddc9a','#e2d9ad','#c3b786','#587962','#fff2b2','#307c6c'],
  ['#202e46','#334459','#42556b','#443849','#6b5560','#d6a258','#b8b7ad','#97988e','#5d5550','#f3d389','#42677c']
 ];
 function yard(g,map){
  const {shape:S,box:B,pen:L,oval:O,group:G}=HearthIllustration.tools(g),m=Math.min(2,Math.floor(map/9)),p=materials[m];
  B(-200,-300,760,1180,p[0]);
  B(-8,68,376,425,p[1]);
  // Sloped roof ends frame the walkable area. Nothing here represents a path.
  for(let sign of [-1,1]){
   g.save();g.translate(0,sign===1?68:493);g.scale(1,sign);
   S(p[1],[-22,-2,[72,-65],[288,-65],[382,-2]]);
   S(p[2],[-22,-2,[72,-65],[124,-65],[61,-2]]);
   for(const x of [72,124,180,236,288])L(p[0],3,x,-65,[180+(x-180)*1.72,-2]);
   L(p[0],6,-12,1,[372,1]);L(p[2],2,-8,5,[368,5]);
   if(m===2){
    O(180,-30,25,25,p[0]);O(180,-30,22,22,p[2]);O(180,-30,18,18,p[0]);
    L('#9d8e70',2,171,-36,[180,-30],[190,-44])
   }
   if(m===1)L(p[0],3,23,-31,[337,-31]);
   g.restore()
  }
  for(const x of [-9,367]){
   B(x,70,3,420,p[2]);
   for(const y of [83,249,458]){
    O(x,y,17,28,p[0],.66);O(x-4,y+7,14,25,p[1],-.42)
   }
  }
 }
 function room(g,i,x,y,w,h,map,portrait){
  if(!(w>0&&h>0)||x>=362||x+w< -2)return;
  const {shape:S,box:B,pen:L,oval:O,group:G,wash:W}=HearthIllustration.tools(g);
  const m=Math.min(2,Math.floor(map/9)),p=materials[m],hi=p[9],stain=p[3];
  const wall=portrait?Math.min(h*.26,w*.31):h*.26;
  g.save();g.translate(x,y);g.lineJoin='round';g.lineCap='round';
  B(-1,2,w+2,h+1,'rgba(19,26,26,.49)');
  B(0,0,w,h,stain);
  const rim=Math.max(1.1,w*.022),rw=w-2*rim,fh=h-wall-rim;
  B(rim,wall,rw,fh,p[7]);
  // A single batch of joints makes the floor legible without stippling.
  g.beginPath();
  const rows=m===0?7:5,cols=m===0?3:5;
  for(let row=0;row<=rows;row++){
   const y0=wall+row*fh/rows;
   g.moveTo(rim,y0);g.lineTo(w-rim,y0);
   if(row===rows)break;
   for(let col=1;col<cols;col++){
    const x0=rim+rw*(col+(m===0?(row%2?-.28:.23):0))/cols;
    g.moveTo(x0,y0);g.lineTo(x0,y0+fh/rows)
   }
  }
  g.strokeStyle='rgba(72,47,30,.17)';g.lineWidth=Math.min(w*.005,1.3);g.stroke();
  B(rim,wall,rw,fh,'rgba(255,238,196,.14)');
  S('rgba(255,239,174,.18)',[w*.34,wall,[w*.64,wall],[w*.88,wall+fh*.69],[w*.50,wall+fh*.69]]);
  S('rgba(255,238,175,.10)',[w*.29,wall,[w*.32,wall],[w*.48,wall+fh*.69],[w*.43,wall+fh*.69]]);
  B(rim,wall,rw,fh*.043,'rgba(67,39,30,.17)');B(rim,wall,rim*.7,fh,'rgba(67,39,30,.12)');
  B(0,h-rim,w,Math.max(1,rim*.29),p[5]);
  // The furniture strip is its own projection. It never covers a build cell.
  g.scale(w/160,wall/42);
  B(2,1,156,40,p[4]);B(2,1,156,2,p[5]);
  B(48,2,64,30,stain);B(51,4,58,25,m===2?'#598294':'#a4d4b7');
  O(62,12,6,6,hi);
  S(m===2?'#305267':'#6d9d6a',[51,25,[62,12,69,22,77,18],[90,7,101,19,109,13],[109,29],[51,29]]);
  for(const j of [68,90])B(j,3,2,27,stain);
  B(50,15,61,2,stain);B(46,28,68,3,p[5]);B(46,31,68,2,stain);
  if(m===0){
   S(i%2?'#e6904d':'#b65135',[49,3,[63,3],[61,11,56,18,54,19],[59,28],[49,28]]);
   S(i%2?'#e6904d':'#b65135',[96,3,[111,3],[111,28],[102,28],[106,19],[99,14,96,3]])
  }else if(m===1){
   for(const j of [51,104]){
    B(j,2,1,12,stain);O(j,14,5,4,'#a55231');O(j+3,12,4,6,p[0],.6);O(j-3,15,3,8,p[2],-.5)
   }
  }else{
   O(80,14,12,12,stain);O(80,14,10,10,hi);L(stain,1.7,80,7,[80,14],[86,16])
  }
  B(2,34,156,5,stain);B(2,33,156,3,p[6]);B(2,39,156,1,p[5]);
  // Cabinets, a cast-iron hob, a bread board and a different enamel kettle per room.
  for(const mirrored of [false,true])G(mirrored?160:0,0,0,mirrored,()=>{
   B(5,5,39,11,stain);B(6,5,17,9,p[4]);B(25,5,18,9,p[4]);B(18,10,2,2,hi);B(28,10,2,2,hi);
   B(5,17,39,1,p[5]);B(5,31,38,2,stain);
  });
  const kettle=['#a54630','#37665d','#de8a2e','#3c617b'][i%4];
  O(24,31,14,2,stain);O(24,27,10,6,kettle);
  L(stain,1.9,17,24,[21,14,31,19,31,24]);B(17,22,14,2,hi);B(23,20,3,3,stain);
  S(kettle,[16,25,[10,21],[14,29],[20,30]]);
  O(134,30,14,3,'#6e4034');O(134,27,11,5,'#e39c49');
  L('#ffe091',1.8,129,25,[131,28]);L('#ffe091',1.8,135,24,[137,27]);
  if(w>190&&wall>39){
   for(const j of [38,117]){B(j,19,1,9,stain);O(j,28,2.8,3,p[5])}
   for(const j of [60,97]){B(j,25,7,5,'#a45232');O(j,23,3.4,5,p[1],-.6);O(j+6,23,3,5,p[10],.6)}
  }
  g.restore()
 }
 function mount(g,x,y,w,h,selected,guide,active,occupied){
  const r=Math.max(2,Math.min(7,w*.15,h*.2)),a=x-w/2+1,b=y-h/2+1;
  g.save();g.lineJoin='round';g.lineCap='round';
  if(selected||guide){
   HearthSurface.round(g,a,b,w-2,h-2,r,selected?'rgba(16,84,63,.33)':'rgba(255,213,86,.28)');
   g.strokeStyle=selected?'#154e40':'#99552a';g.lineWidth=3.2;g.stroke();
   g.strokeStyle=selected?'#b4ffe1':'#fff4ac';g.lineWidth=1.7;g.stroke()
  }else if(!occupied){
   g.beginPath();for(const dx of [-1,1])for(const dy of [-1,1]){
    const q=x+dx*(w/2-2),v=y+dy*(h/2-2);
    g.moveTo(q-dx*r,v);g.quadraticCurveTo(q,v,q,v-dy*r)
   }
   g.strokeStyle=active?'rgba(68,44,32,.49)':'rgba(68,44,32,.26)';g.lineWidth=1.35;g.stroke()
  }
  g.restore()
 }
 return {room,yard,mount}
})();
