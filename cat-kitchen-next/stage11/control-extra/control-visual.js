// Manual operation-local observations; no rule observer, state mutation or
// saved provenance. Exact synchronous successful boundary only.
const KitchenManualControl11=(()=>{
 'use strict';
 const NET_MS=340,HURT_MS=360;
 const sources=(r,type)=>r.slots.flatMap((v,slot)=>v?.type===type&&v.level>0?[Object.freeze({slot,type:v.type,level:v.level})]:[]);
 function create(){
  let session=null,marks=new WeakMap();
  function bind(s){if(session!==s){session=s;marks=new WeakMap();}}
  function clear(){marks=new WeakMap();session=null;}
  function beforeNet(s,room){
   bind(s);const r=s.rooms[room];if(!r)return null;
   return {session:s,t:s.t,room,r,hp:r.hp,door:r.door,pouch:sources(r,'pouch'),strainer:sources(r,'strainer'),
    cats:s.cats.filter(c=>c.room===room&&c.dig>0).map(actor=>({actor,dig:actor.dig,stun:actor.stun||0,hp:actor.hp}))};
  }
  function net(s,b,now){
   bind(s);
   if(!b||b.session!==s||b.t!==s.t||s.status!=='live'||s.rooms[b.room]!==b.r||!Number.isFinite(now))return null;
   // The synchronous successful action changes exactly one actor's dig and
   // stun. Do not select a predicted first cat or infer from later net totals.
   const accepted=b.cats.filter(v=>s.cats.includes(v.actor)&&v.actor.room===b.room&&
    v.dig>0&&v.actor.dig===0&&v.actor.stun===4&&v.stun===0);
   if(accepted.length!==1)return null;
   const {actor,hp}=accepted[0],damage=Math.max(0,hp-actor.hp);
   if(actor.hp>0&&!actor.walk&&!actor.delay)
    marks.set(actor,{t:s.t,at:now,room:b.room,source:'net',damage,revived:!!actor.revived});
   const receipts=[];
   for(const [target,mechanism,before,after,slots] of [
    ['chef','pouch',b.hp,b.r.hp,b.pouch],['door','strainer',b.door,b.r.door,b.strainer]
   ])if(after>before&&slots.length)receipts.push(Object.freeze({t:s.t,sourceRoom:b.room,targetRoom:b.room,target,mechanism,before,after,gain:after-before,sourceSlots:Object.freeze(slots.slice()),stage:'manual-net'}));
   return {actor,damage,receipts};
  }
  function beforeChill(eligible){return new Map(eligible.map(actor=>[actor,{hp:actor.hp,stun:actor.stun||0}]));}
  function chill(s,actor,before,now){
   bind(s);
   if(!before||!actor||s.status!=='live'||!s.cats.includes(actor)||actor.hp<=0||actor.walk||actor.delay||actor.immune||before.stun!==0||!(actor.stun>0)||
    !(before.hp>actor.hp)||actor.hitAt!==s.t||!Number.isFinite(now))return false;
   marks.set(actor,{t:s.t,at:now,room:actor.room,source:'chill',damage:before.hp-actor.hp,revived:!!actor.revived});return true;
  }
  function active(s,actor,now){
   bind(s);const m=marks.get(actor);if(!m)return null;
   if(s.status!=='live'||!s.cats.includes(actor)||actor.hp<=0||actor.room!==m.room||actor.walk||actor.delay||!!actor.revived!==m.revived){marks.delete(actor);return null;}
   const age=now-m.at,sameHit=m.damage>0&&actor.hitAt===m.t;
   // Never suppress another later real hit. Same-beat suppression remains
   // until the old global phase cannot replay this exact manual hit again.
   const sameBeat=sameHit&&s.t===m.t,active=sameHit&&age>=0&&age<HURT_MS,
    net=m.source==='net'&&actor.dig===0&&actor.stun>0&&age>=0&&age<NET_MS;
   if(!sameBeat&&!active&&!net){marks.delete(actor);return null;}
   return {source:m.source,damage:m.damage,t:m.t,age,active,sameBeat,net};
  }
  return {clear,beforeNet,net,beforeChill,chill,active};
 }
 function geometry(x,y,size,age,top,bottom){
  if(![x,y,size,age,top,bottom].every(Number.isFinite)||age<0||age>=NET_MS||size<=0)return null;
  const r=Math.max(4,Math.min(9,size*.18)),h=Math.max(2,Math.min(4,size*.07)),stroke=1.25,yy=y+2.3;
  const rect=[x-r-stroke/2,yy-h-stroke/2,2*r+stroke,h+stroke];
  if(rect[0]<3||rect[0]+rect[2]>357||rect[1]<top+1||rect[1]+rect[3]>bottom-1)return null;
  return {root:{x,y},rect,stroke,alpha:.78*(1-age/NET_MS),segments:[[[x-r,yy-h],[x-r,yy],[x-r*.45,yy]],[[x+r*.45,yy],[x+r,yy],[x+r,yy-h]]]};
 }
 function overlaps(a,b){return a[0]<b[0]+b[2]&&b[0]<a[0]+a[2]&&a[1]<b[1]+b[3]&&b[1]<a[1]+a[3];}
 function paint(g,cue){
  g.save();try{g.globalAlpha*=cue.alpha;g.strokeStyle='#e4bc79';g.lineWidth=cue.stroke;g.lineCap='round';g.lineJoin='round';
   g.beginPath();for(const [a,b,c]of cue.segments){g.moveTo(...a);g.lineTo(...b);g.lineTo(...c);}g.stroke();
  }finally{g.restore();}
 }
 return Object.freeze({create,geometry,overlaps,paint,NET_MS,HURT_MS});
})();
if(typeof module==='object'&&module.exports)module.exports=KitchenManualControl11;
