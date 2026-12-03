/* Quality preference is presentation-only and separate from battle saves.
 * No automatic downgrade. Held-card shading observes, never dispatches. */
const KitchenQualityPress=(()=>{
 'use strict';
 const KEY='kitchen-quality-v1',LOW_CAP=1.25;
 const normalize=v=>v==='low'?'low':'high';
 function backingRatio(high,mode){
  const original=Number.isFinite(high)&&high>0?high:1;
  return normalize(mode)==='low'?Math.min(original,LOW_CAP):original;
 }
 function preference(read,write){
  let mode='high',persisted=true;
  try{mode=normalize(read())}catch{persisted=false;}
  function set(value){
   mode=normalize(value);
   try{write(mode);persisted=true;}catch{persisted=false;}
   return mode;
  }
  return Object.freeze({get:()=>mode,set,persisted:()=>persisted});
 }
 const contains=(r,x,y)=>r&&[r.x,r.y,r.w,r.h,x,y].every(Number.isFinite)&&
  x>=r.x&&x<r.x+r.w&&y>=r.y&&y<r.y+r.h;
 const within=(r,t)=>r.x>=t.x-.5&&r.y>=t.y-.5&&
  r.x+r.w<=t.x+t.w+.5&&r.y+r.h<=t.y+t.h+.5;
 function held(rect,gesture,page,pageOffset,disabled,session,currentContext){
  if(disabled||!gesture||gesture.page!==page||gesture.dragged||!gesture.press||
     !Number.isFinite(pageOffset))return false;
  const a=gesture.press,target=a.target,x=gesture.x,y=gesture.y-pageOffset,
   xx=gesture.lastX,yy=gesture.lastY-pageOffset;
  // Both the actual press and the current pointer must remain in the
  // visible card. Its painted rectangle must belong to the captured target
  // (an existing enlarged rail target may fully contain it).
  if(!contains(rect,x,y)||!contains(rect,xx,yy)||!contains(target,x,y)||
     !contains(target,xx,yy)||!within(rect,target)||a.session!==session)return false;
  // Only the single matching visible pressed card runs the context check.
  return typeof currentContext==='function'&&a.context===currentContext();
 }
 return Object.freeze({KEY,LOW_CAP,normalize,backingRatio,preference,held});
})();
if(typeof module==='object'&&module.exports)module.exports=KitchenQualityPress;
