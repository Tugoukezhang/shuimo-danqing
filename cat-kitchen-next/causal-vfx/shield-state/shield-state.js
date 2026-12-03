/* Presentation only. Values come from the committed room, never inferred from
 * hit animations, energy, draw time or unrelated facility presence. */
const KitchenProtectionState=(()=>{
 const finitePositive=v=>Number.isFinite(v)&&v>0;
 function read(s,r,active,levels){
  if(!s||s.status!=='live'||!r||!active||!finitePositive(r.hp))return [];
  const out=[];
  if(finitePositive(r.shield))out.push({kind:'shield',text:'护盾'+r.shield+'秒'});
  if(finitePositive(r.barrier)){
   const jammed=levels(r,'aegis')>0&&s.t<r.wardJammedUntil;
   out.push({kind:jammed?'jammed':'buffer',text:'缓冲'+r.barrier+(jammed?'停蓄':'')});
  }
  if(r.valveReady&&levels(r,'valve')>0)out.push({kind:'valve',text:'阀就绪'});
  return out;
 }
 function intersects(a,b,gap=2){
  return a[0]<b[0]+b[2]+gap&&a[0]+a[2]+gap>b[0]&&a[1]<b[1]+b[3]+gap&&a[1]+a[3]+gap>b[1];
 }
 // Prefer a single compact edge plate; no overlap fallback. Fixed candidate
 // budget: at most 12 positions x 3 possible row arrangements, not a search
 // over pixels. Native 12px text retained even in fit overview.
 function place(tokens,bounds,clip,obstacles,measure){
  if(!tokens.length)return null;
  const x=Math.max(bounds[0]+4,clip[0]+3),y=Math.max(bounds[1]+4,clip[1]+3),
   right=Math.min(bounds[0]+bounds[2]-4,clip[0]+clip[2]-3),bottom=Math.min(bounds[1]+bounds[3]-4,clip[1]+clip[3]-3);
  const widths=tokens.map(t=>Math.ceil(measure(t.text))+18);
  const arrangements=[tokens.map((_,i)=>i).map(i=>[i])];
  arrangements.unshift([tokens.map((_,i)=>i)]);
  if(tokens.length===3)arrangements.splice(1,0,[[0,1],[2]],[[0],[1,2]]);
  for(const rows of arrangements){
   const w=Math.max(...rows.map(row=>row.reduce((n,i)=>n+widths[i],4))),h=rows.length*17+3;
   if(w>right-x||h>bottom-y)continue;
   const dx=[x,right-w,(x+right-w)*.5],dy=[y,y+21,bottom-h,bottom-h-21];
   for(const py of dy)for(const px of dx){
    const rect=[px,py,w,h];
    if(py<y||py+h>bottom||obstacles.some(o=>intersects(rect,o)))continue;
    return {rect,rows:rows.map(row=>row.map(i=>({...tokens[i],width:widths[i]})))};
   }
  }
  return null;
 }
 // Fallback for fit overview: use only the unused span inside the existing
 // room name/status plates. No new background or reduced original text.
 function inline(tokens,bounds,clip,name,status,measure,obstacles){
  const [x,y,w,h]=bounds,l=Math.max(5,x+4),right=Math.min(355,x+w-4),t=Math.max(clip[1]+3,y-15),b=Math.min(clip[1]+clip[3]-4,y+h-3),width=right-l;
  if(width<47||b-t<20)return [];
  const ww=Math.min(width,119),w2=Math.min(width,117),x2=l+Math.max(0,(width-w2)/2);
  const rows=[{id:'mapName',start:l+4,end:l+ww-4,y:t+1,old:name,font:'700 12px sans-serif'}];
  if(b-t>=47)rows.push({id:'mapStatus',start:x2+4,end:x2+w2-4,y:b-15,old:status,font:'650 10px sans-serif'});
  const used=new Set(),out=[];
  for(const row of rows){
   let start=row.start+Math.ceil(measure(row.old,row.font))+4;
   for(let i=0;i<tokens.length;i++){
    if(used.has(i))continue;
    const token=tokens[i],text=token.text.replace(/^护盾/,'盾').replace(/^缓冲/,'缓').replace('阀就绪','阀备');
    const tw=Math.ceil(measure(text,'600 12px sans-serif')),rect=[start,row.y,tw,15];
    if(start+tw>row.end||obstacles.some(o=>o.id!==row.id&&intersects(rect,o.rect,1)))continue;
    out.push({kind:token.kind,text,rect});used.add(i);start+=tw+4;
   }
  }
  return out;
 }
 function paintInline(g,rows){
  g.save();g.font='600 12px sans-serif';g.textAlign='left';g.textBaseline='middle';g.fillStyle='#f4e6c7';
  for(const v of rows)g.fillText(v.text,v.rect[0],v.rect[1]+v.rect[3]/2);
  g.restore();
 }
 function paint(g,v,panel){
  const [x,y,w,h]=v.rect;
  g.save();panel(x,y,w,h,'#354c3d',3);
  g.font='600 12px sans-serif';g.textAlign='left';g.textBaseline='middle';g.fillStyle='#f4e6c7';g.strokeStyle='#eadfc0';g.lineWidth=1.35;
  for(let row=0;row<v.rows.length;row++){
   let px=x+4;const cy=y+10+row*17;
   for(const item of v.rows[row]){
    g.beginPath();
    if(item.kind==='shield'){
     g.moveTo(px,cy-5);g.lineTo(px+10,cy-5);g.lineTo(px+9,cy+1);g.lineTo(px+5,cy+5);g.lineTo(px+1,cy+1);g.closePath();g.stroke();
    }else if(item.kind==='valve'){
     g.moveTo(px+1,cy-4);g.lineTo(px+9,cy+4);g.lineTo(px+9,cy-4);g.lineTo(px+1,cy+4);g.closePath();g.stroke();
    }else{
     g.rect(px,cy-4,10,8);g.moveTo(px+3,cy-4);g.lineTo(px+3,cy+4);g.moveTo(px+6,cy-4);g.lineTo(px+6,cy+4);if(item.kind==='jammed'){g.moveTo(px-1,cy+5);g.lineTo(px+11,cy-5);}g.stroke();
    }
    g.fillText(item.text,px+13,cy);px+=item.width;
   }
  }
  g.restore();
 }
 return {read,place,paint,inline,paintInline,intersects};
})();
