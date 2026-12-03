/* One short contact/source ground cue, actual committed counter only.
 * No extra damage sprite, projectile, actor transform or synthetic link. */
const KitchenCounterFeedback11=(()=>{
 const DURATION=240,MAX=8;
 function create(){
  let events=[];
  function clear(){events=[];}
  function receive(s,d,now,delay){
   if(!d||d.t!==s.t||d.source!=='thimble'||!(d.damage>0)||!Number.isFinite(now)||!Number.isFinite(delay)||delay<0)return false;
   const a=s.cats[d.actorIndex],r=s.rooms[d.room];
   if(!a||a.room!==d.room||a.kind!==d.kind||a.hp!==d.after||!r)return false;
   const src=d.sourceSlots.length===1?d.sourceSlots[0]:null,item=src&&r.slots[src.slot];
   if(src&&(item?.type!==src.type||item.level!==src.level))return false;
   events=events.filter(e=>now-e.at<DURATION&&e.session===s);
   if(events.some(e=>e.detail.t===d.t&&e.actor===a))return false;
   events.push({session:s,actor:a,detail:d,item,slot:src?.slot??null,at:now+delay});if(events.length>MAX)events.shift();return true;
  }
  function visible(s,now){
   const out=[];
   for(const e of events){const age=(now-e.at)/DURATION,a=e.actor,d=e.detail;
    if(e.session!==s||age<0||age>=1||a.hp<=0||a.room!==d.room||!s.cats.includes(a))continue;
    const r=s.rooms[d.room];if(!r?.hp)continue;
    const slot=e.slot!==null&&r.slots[e.slot]===e.item?e.slot:null;
    out.push({...e,slot,age});
   }
   return out;
  }
  return Object.freeze({clear,receive,visible});
 }
 function ink(g,x,y,age,source){
  if(age<0||age>=1)return;
  g.save();g.globalAlpha*=.72*(1-age);g.strokeStyle='#e6bd82';g.lineWidth=1.3;g.lineCap='round';
  g.beginPath();
  const h=source?4:5;
  g.moveTo(x-h,y-1);g.lineTo(x-h+2,y+2);g.lineTo(x-1,y+2);
  g.moveTo(x+h,y-1);g.lineTo(x+h-2,y+2);g.lineTo(x+1,y+2);
  g.stroke();g.restore();
 }
 return Object.freeze({create,ink,DURATION});
})();
if(typeof module==='object'&&module.exports)module.exports=KitchenCounterFeedback11;
