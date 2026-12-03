/* A single actual source-attached refund note in the selected workshop.
 * No new state, targets, transfer line, or replacement of existing FX. */
const KitchenGutterRefundView=(()=>{
 'use strict';
 const LIFE=280;
 const hit=(a,b,gap=1)=>a[0]<b[0]+b[2]+gap&&a[0]+a[2]+gap>b[0]&&a[1]<b[1]+b[3]+gap&&a[1]+a[3]+gap>b[1];
 function create(){
  let beat=null,rooms=new Map(),flowBlocks=[];
  function clear(){beat=null;rooms.clear();flowBlocks=[];}
  function receive(d,event,flights,actualRoom){
   if(!d||d.kind!=='gutter'||!d.miss||!d.water||d.amount<=0||d.room!==d.targetRoom||!event?.miss)return;
   // The real visual water flight already scheduled for this exact shot.
   const ends=flights.filter(f=>f.shotEvent===event&&!f.ice&&f.miss&&f.room===d.room).map(f=>f.at+f.duration).filter(Number.isFinite);
   if(!ends.length)return;
   if(beat!==d.t){clear();beat=d.t;}
   let room=rooms.get(d.room);
   if(!room){room={due:-Infinity,slots:new Map()};rooms.set(d.room,room);}
   room.due=Math.max(room.due,...ends);
   for(const q of d.sources){
    const sourceItem=actualRoom?.slots[q.slot],prev=room.slots.get(q.slot);
    if(sourceItem?.type!=='gutter'||sourceItem.level!==q.level||prev&&prev.sourceItem!==sourceItem)continue;
    room.slots.set(q.slot,{slot:q.slot,level:q.level,sourceItem,amount:(prev?.amount||0)+q.amount});
   }
  }
  function beginFrame(t){if(beat!==null&&beat!==t)clear();else if(rooms.size)flowBlocks=[];}
  function recordFlow(x,y,size){if(rooms.size&&[x,y,size].every(Number.isFinite))flowBlocks.push([x-size,y-size,2*size,2*size]);}
  function find(t,now,room,r,obstacles,occupied,bounds,measure){
   if(t!==beat)return null;
   const item=rooms.get(room);if(!item||now<item.due||now>=item.due+LIFE)return null;
   for(const q of item.slots.values()){
    // No reattribution to a recycled or changed slot.
    if(r.slots[q.slot]!==q.sourceItem||r.slots[q.slot]?.type!=='gutter'||r.slots[q.slot]?.level!==q.level)continue;
    const source=obstacles.find(o=>o.id==='device:'+q.slot)?.rect;
    if(!source)continue;
    const text='回收+'+q.amount,w=Math.ceil(measure(text))+8,h=17,[x,y,sw,sh]=source;
    const left=bounds[0],top=bounds[1],right=left+bounds[2],bottom=top+bounds[3],cx=x+sw/2,cy=y+sh/2;
    const points=[[cx-w/2,y-h-3],[cx-w/2,y+sh+3],[x-w-3,cy-h/2],[x+sw+3,cy-h/2],[x,y-h-3],[x+sw-w,y-h-3],[x,y+sh+3],[x+sw-w,y+sh+3]];
    for(const [px,py] of points){
     const rect=[px,py,w,h];
     if(px<left||py<top||px+w>right||py+h>bottom||occupied.some(b=>hit(rect,b))||flowBlocks.some(b=>hit(rect,b)))continue;
     return {rect,text,source:source.slice(),slot:q.slot,level:q.level,amount:q.amount,room,t,due:item.due,age:now-item.due};
    }
   }
   return null;
  }
  return {receive,clear,beginFrame,recordFlow,find};
 }
 return Object.freeze({LIFE,create});
})();
