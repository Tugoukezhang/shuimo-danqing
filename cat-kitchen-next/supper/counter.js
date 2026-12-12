/* Compact side counter. One category/slot button, three previews, one pager.
   No rule calls. The host still owns every callback and its stale-input guard. */
const SupperCounter=(()=>{
 'use strict';
 function list(spec,w,hit,measure,limit){
  if(spec.mode!=='list')return null;
  const edge=7,gap=4,W=w-2*edge,side=Math.max(hit,52),cat=W-side-gap;
  const pageWidth=W-side*2-2*gap,rows=[];
  let y=edge;
  const group='分类 · '+spec.group;
  if(cat<hit||measure(group,14,700)>cat-4||measure(spec.title,13,600)>cat-4||
     pageWidth<Math.max(measure((spec.page+1)+'/'+spec.pages,14,700),measure(spec.count+'种',13,600))||
     ['上一页','下一页'].some(t=>measure(t,14,600)>side-6))return null;
  rows.push({kind:'picker',title:spec.title,group,key:'groups',x:edge,y,w:cat,h:hit},
   {kind:'control',label:'关闭',key:'close',quiet:true,x:edge+cat+gap,y,w:side,h:hit});
  y+=hit+gap;
  if(spec.ally){
   const t='己粮 '+spec.wallet;
   if(measure(t,14,650)>W-4)return null;
   rows.push({kind:'text',t,x:edge+2,y:y+15,w:W-4,size:14,color:'#ffdf9d',weight:650});
   y+=23;
  }
  for(const q of spec.cards){
   const tw=W-49;
   if(measure(q.name,15,700)>tw||measure(q.priceText,14,700)>tw)return null;
   const same=q.recommended&&measure(q.name,15,700)+measure('门边首选',13,650)+11<=tw;
   const h=Math.max(hit,q.recommended&&!same?65:51);
   rows.push({kind:'offer',...q,same,x:edge,y,w:W,h});
   y+=h+gap;
  }
  rows.push({kind:'control',label:'上一页',key:'prev',quiet:true,disabled:spec.page===0,x:edge,y,w:side,h:hit},
    {kind:'count',x:edge+side+gap,y,w:pageWidth,h:hit,number:(spec.page+1)+'/'+spec.pages,total:spec.count+'种'},
    {kind:'control',label:'下一页',key:'next',quiet:true,disabled:spec.page+1>=spec.pages,x:edge+W-side,y,w:side,h:hit});
  const h=y+hit+edge;
  return h<=limit?{w,h,rows,headerH:hit+1,hitH:hit,secondaryH:hit,compactList:true}:null;
 }
 function draw(g,row,x,y,deviceArt,txt){
  const {round:R,text:T}=HearthSurface,w=row.w,h=row.h;
  if(row.kind==='picker'){
   R(g,x+1,y+1,w-2,h-2,7,'#376858');
   T(g,row.title,x+w/2,y+h/2-5,w-4,13,'#ffe1a7',600);
   T(g,row.group,x+w/2,y+h/2+15,w-4,14,'#fffce8',700);
   return 'groups';
  }
  if(row.kind==='count'){
   T(g,row.number,x+w/2,y+h/2-4,w,14,'#fff5d9',700);
   T(g,row.total,x+w/2,y+h/2+14,w,13,'#d9dfc7',600);
   return null;
  }
  const gold=row.recommended,rich=row.afford;
  R(g,x,y,w,h,8,gold?'#ffbf52':rich?'#cdb387':'#958d78');
  R(g,x+1,y+1,w-2,h-3,7,gold?'#fff1b8':rich?'#fff5df':'#e9e0d0');
  R(g,x+5,y+h/2-20,39,38,12,gold?'#edc478':rich?'#eadab8':'#d2c6b6');
  deviceArt(row.type,x+3,y+h/2-22,43);
  const u=x+47,ty=y+h/2-(gold&&!row.same?13:5);
  txt(row.name,u,ty,15,'#243e37',700);
  if(gold)txt('门边首选',row.same?x+w-59:u,ty+(row.same?0:17),13,'#81421a',650);
  txt(row.priceText,u,ty+(gold&&!row.same?34:20),14,rich?'#265b49':'#893824',700);
  return 'quote:'+row.type;
 }
 // Keep short tails attached to the adjacent number/unit or full phrase.
 // Preserve existing content, hit rows and line count. Work on short CJK labels only.
 function balance(lines,width,m){
  const i=lines.length-2;
  if(i<0||Array.from(lines[i+1]).length>3)return lines;
  const parts=Array.from(lines[i]);
  if(parts.length<5||parts.length>32)return lines;
  let best=null,err=Infinity;
  for(let n=3;n<parts.length;n++){
   const left=parts.slice(0,n).join('').trimEnd();
   const right=(parts.slice(n).join('')+lines[i+1]).trimStart();
   if(right.length<3||/^[，。、：；%）·]/.test(right)||/[（·+−\-]$/.test(left))continue;
   if(/[\d.\/a-z]$/i.test(left)&&/^[\d.\/a-z%级秒点格个份]/i.test(right))continue;
   if(/^(害|效|却|疗|备|门$|食材$|害值|耗|次$|复$|数$)/.test(right))continue;
   const a=m(left),b=m(right);if(a>width||b>width)continue;
   const score=Math.abs(a-b)+Math.max(0,b-a)*.3-(/^(喷水|冻结|恢复|增加|每秒|对单|提供|减少|造成|修复|治疗|消耗|持续|获得)/.test(right)?32:0);
   if(score<err){best=[left,right];err=score}
  }
  if(best){lines[i]=best[0];lines[i+1]=best[1]}
  return lines
 }
 return Object.freeze({list,draw,balance});
})();
