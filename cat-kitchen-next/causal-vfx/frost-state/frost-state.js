// Stage8 persistent frost is a known causal presentation state, not a new rule.
// Unknown/old generic stun is not evidence of ice. All records are ephemeral.
const KitchenFrostState8=(()=>{
 function create(){
  let session=null,marks=new WeakMap(),prior=[];
  function bind(s){
   if(s!==session){session=s;marks=new WeakMap();prior=Array.isArray(s?.cats)?s.cats.slice():[];}
  }
  function remaining(s,actor){
   const m=marks.get(actor),left=m?.until-s.t;
   if(!m||s.status!=='live'||!s.cats.includes(actor)||actor.hp<=0||actor.walk||actor.delay||actor.immune||
      !!actor.revived!==m.revived||!(left>0)||actor.stun!==left){if(m)marks.delete(actor);return null;}
   return m;
  }
  function shot(s,actor,event,detail,flights,now){
   bind(s);
   if(!actor||!detail||detail.t!==s.t||!s.cats.includes(actor))return;
   if(detail.revived||detail.actorDeadAfterRevive){marks.delete(actor);return;}
   if(!detail.freezeApplied||detail.miss||!(detail.iceLevels>0)||!(detail.hpAfterVolley>0))return;
   // Receipt is emitted before the same-beat rule decrement. Resistant 1
   // consumes to zero: impact still real, but no persistent frost remains.
   const left=detail.stunAfterVolley-1;
   if(!Number.isInteger(left)||left<=0){marks.delete(actor);return;}
   const contacts=flights.filter(f=>f.actor===actor&&f.shotEvent===event&&f.receipt===detail&&f.ice&&!f.miss&&f.actualSource!==false&&Number.isFinite(f.at+f.duration)).map(f=>f.at+f.duration);
   marks.set(actor,{until:s.t+left,startAt:contacts.length?Math.min(...contacts):now,source:'ice',revived:!!actor.revived});
  }
  function beforeGuardian(s,room){
   bind(s);
   return s.cats.filter(c=>c.room===room&&c.hp>0&&!c.walk&&!c.delay&&!c.stun&&!c.immune);
  }
  function guardian(s,room,before,now){
   bind(s);
   const accepted=before.filter(c=>s.cats.includes(c)&&c.room===room&&c.hp>0&&!c.walk&&!c.delay&&!c.immune&&Number.isInteger(c.stun)&&c.stun>0);
   for(const actor of accepted)marks.set(actor,{until:s.t+actor.stun,startAt:now,source:'guardian',revived:!!actor.revived});
   return accepted;
  }
  function reconcile(s){
   bind(s);
   // A ringing ally can shorten a stun in this beat. Its target is not
   // recorded in the save, so conservatively discard this room's provenance.
   // Prior references include an ally pruned at the end of this very beat.
   const bellRooms=new Set([...prior,...s.cats].filter(c=>c.kind==='长舌猫'&&c.bellAt===s.t).map(c=>c.room));
   for(const c of prior)if(!s.cats.includes(c))marks.delete(c);
   for(const c of s.cats)if(bellRooms.has(c.room))marks.delete(c);else remaining(s,c);
   prior=s.cats.slice();
  }
  function active(s,actor,now){bind(s);const m=remaining(s,actor);return m&&now>=m.startAt?m:null;}
  function releaseFlightWait(s){
   bind(s);
   // Leaving/returning same live session discards old cosmetic flights, not
   // this known rule state. Do not replay a flight on a refreshed clock.
   for(const c of s.cats){const m=remaining(s,c);if(m)m.startAt=-Infinity;}
  }
  return {shot,beforeGuardian,guardian,reconcile,active,releaseFlightWait};
 }
 // Two cool angular marks on the ground, not a closed radius/range ring.
 // No fill, no glow, no body overlay, and no forced world-coordinate offset.
 function geometry(x,y,size,top,bottom){
  if(![x,y,size,top,bottom].every(Number.isFinite)||size<=0)return null;
  const r=Math.max(3.6,Math.min(10,size*.21)),rise=Math.max(1.6,Math.min(3.2,size*.072)),stroke=Math.max(.9,Math.min(1.35,size*.032)),yy=y+Math.max(1.7,Math.min(3.3,size*.05));
  const rect=[x-r-stroke/2,yy-stroke/2,2*r+stroke,rise+stroke];
  if(rect[0]<3||rect[0]+rect[2]>357||rect[1]<top+1||rect[1]+rect[3]>bottom-1)return null;
  return {root:{x,y},rect,segments:[[[x-r,yy],[x-r*.70,yy+rise],[x-r*.36,yy]],[[x+r*.36,yy],[x+r*.70,yy+rise],[x+r,yy]]],stroke,alpha:.86};
 }
 function overlap(a,b){return a[0]<b[0]+b[2]&&b[0]<a[0]+a[2]&&a[1]<b[1]+b[3]&&b[1]<a[1]+a[3];}
 function layout(entries,top,bottom){
  const out=[];
  for(const e of entries){
   const cue=geometry(e.x,e.y,e.size,top,bottom);
   // When two exact roots share a footprint, do not duplicate the ink.
   if(cue&&!out.some(q=>overlap(q.rect,cue.rect)))out.push({...cue,actor:e.actor,source:e.source});
  }
  return out;
 }
 function paint(g,cue){
  g.save();try{
   g.globalAlpha*=cue.alpha;g.strokeStyle='#d0edf2';g.lineWidth=cue.stroke;g.lineJoin='round';g.lineCap='round';
   g.beginPath();for(const [a,b,c]of cue.segments){g.moveTo(...a);g.lineTo(...b);g.lineTo(...c);}g.stroke();
  }finally{g.restore();}
 }
 return Object.freeze({create,geometry,layout,paint});
})();
