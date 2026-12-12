/* Hearth and enamel. UI surfaces use the same scale as their original touch rectangles. */
const HearthSurface=(()=>{
 function round(g,x,y,w,h,r,c){
  if(!(w>0&&h>0))return;
  r=Math.min(r,w*.5,h*.5);
  g.fillStyle=c;g.beginPath();g.moveTo(x+r,y);
  g.arcTo(x+w,y,x+w,y+h,r);g.arcTo(x+w,y+h,x,y+h,r);
  g.arcTo(x,y+h,x,y,r);g.arcTo(x,y,x+w,y,r);g.closePath();g.fill()
 }
 function text(g,v,x,y,width,px,c,bold=650){
  g.save();g.fillStyle=c;g.textAlign='center';g.font=bold+' '+px+'px sans-serif';
  const m=g.measureText(String(v)).width;
  if(m>width)g.font=bold+' '+Math.max(10,px*width/m)+'px sans-serif';
  g.fillText(String(v),x,y,width);g.restore()
 }
 function tile(g,x,y,w,h,which){
  const colors={
   heat:['#713924','#ffb45a','#ffdc8e','#412317'],
   leaf:['#18403b','#216055','#4c8570','#fffae5'],
   back:['#bba683','#fff5d9','#fffbea','#204842'],
   dim:['#c4b99e','#e9e1cc','#faf1d9','#64594e'],
   quiet:['#102d30','#29544f','#467164','#fff6df'],
   alert:['#682a27','#943f2e','#bd6240','#fff6df']
  }[which];
  const r=Math.min(13,h*.28);
  round(g,x+1,y+3,w-2,h-3,r,colors[0]);round(g,x+1,y,w-2,h-3,r,colors[1]);
  round(g,x+8,y+1,w-16,1.4,1,colors[2]);
  return colors[3]
 }
 function action(g,x,y,w,h,label,primary,sub){
  const big=primary&&w>190,fg=tile(g,x,y,w,h,primary?'heat':'quiet');
  text(g,label,x+w*.5,y+(sub?25:h*.5+5),w-(big?58:12),primary?20:16,fg,800);
  if(sub)text(g,sub,x+w*.5,y+45,w-36,13,'#5c321e',600);
  if(big){
   const {pen:L,oval:O,group:G}=HearthIllustration.tools(g);
   G(x+w-24,y+h*.5-2,0,false,()=>{
    g.lineCap='round';g.lineJoin='round';L('#88421e',3.5,-4,-6,[3,0],[-4,6])
   });
   G(x+24,y+h*.5-2,-.34,false,()=>{
    O(0,2,6.2,5,'#a35124');O(-6,-4,2.1,2.7,'#a35124');O(0,-6,2.3,3,'#a35124');O(6,-4,2.1,2.7,'#a35124')
   })
  }
 }
 function shortcut(g,x,y,w,label,kind){
  const {shape:S,oval:O,pen:L,group:G,box:B}=HearthIllustration.tools(g);
  G(x+w/2,y+22,0,false,()=>{
   const p='#ffeab8',d='#523734',c='#e99453',blue='#76b8a8';
   g.lineCap='round';g.lineJoin='round';
   O(0,16,20,4,'#0c2f2d');
   if(kind==='book'){
    S('#ba583a',[-20,-12,[-11,-16,0,-11],[10,-16,20,-12],[20,15],[10,12,0,17],[-12,12,-20,15]],d,1.7);
    for(const f of [false,true])G(0,0,0,f,()=>{
     S(p,[0,-12,[7,-17,17,-15],[17,10],[6,9,0,14]],'#96623f',1.3);
     L('#af7a47',1.3,4,-6,[8,-9,13,-8]);L('#af7a47',1.3,4,0,[9,-3,13,-2])
    });
    B(9,2,4,13,'#b8482e')
   }else if(kind==='cat'){
    S(c,[-17,-3,[-19,-18],[-7,-12],[0,-14,7,-12],[19,-18],[17,-2],[23,16,0,16],[-22,16,-17,-3]],d,1.8);
    S(p,[-16,5,[-6,3,0,-3],[6,3,16,5],[13,17,-14,17,-16,5]]);
    O(-8,0,2.3,3.3,d);O(8,0,2.3,3.3,d);O(0,5,2,1.5,d);
    L(d,1.5,-4,8,[0,11,0,6],[1,10,4,8]);L('#c15028',2.8,0,-11,[0,-7])
   }else if(kind==='chef'){
    S(p,[-12,7,[-25,4,-19,-12,-10,-10],[-8,-22,8,-22,10,-10],[25,-12,24,5,12,7],[12,15],[-12,15]],d,1.8);
    L('#c69461',1.5,-7,5,[-10,1,-9,-3]);L('#c69461',1.5,7,5,[10,1,9,-3]);B(-12,8,24,6,blue)
   }else{
    L(p,3.2,6,1,[14,-17]);O(15,-16,3.6,5.5,p,.38);
    L(c,3,-16,0,[-23,-3,-21,5,-16,5]);L(c,3,16,0,[24,-3,21,5,16,5]);
    S(blue,[-17,-3,[17,-3],[15,10,11,15,0,15],[-14,15,-16,11,-17,-3]],d,1.6);
    B(-18,-5,36,4,p);O(0,4,5.5,4,p);L('#32665b',1.6,-3,5,[0,2,3,5]);
    L('#f1c889',2,-8,-9,[-13,-14,-6,-14,-9,-18])
   }
  });
  text(g,label,x+w/2,y+61,w-6,14,'#fff2d3');
 }
 function top(g,H,ms,notice,quality,muted,persist=true){
  HearthIllustration.kitchen(g,H,ms);
  text(g,'田园厨房',58,33,98,15,'#f6ca84',700);
  if(quality){
   round(g,144,7,120,42,12,'#2b514d');
   text(g,quality==='low'?'低分辨画质':'清晰画质',204,25,114,14,'#fff2ce',750);
   text(g,persist?'点切换 · 规则不变':'本次有效 · 规则不变',204,41,114,13,'#d1ebda',550)
  }
  const {shape:S,pen:L}=HearthIllustration.tools(g);
  round(g,275,7,76,42,12,'#2b514d');
  S('#ffdc97',[284,24,[288,24],[295,18],[295,37],[288,32],[284,32]]);
  if(muted){L('#ffdc97',1.8,299,24,[307,32]);L('#ffdc97',1.8,299,32,[307,24])}
  else{L('#ffdc97',1.7,299,24,[303,28,299,32]);L('#ffdc97',1.7,303,20,[311,28,303,36])}
  text(g,muted?'关':'开',329,33,30,15,'#fff0cf');
  text(g,notice||'守住今晚的晚餐',180,119,310,15,'#ffedbb',600)
 }
 return {round,text,tile,action,shortcut,top}
})();
