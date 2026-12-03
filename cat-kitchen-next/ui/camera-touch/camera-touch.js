/* Presentation-only map rail and home-camera contract.
 * All world coordinates and rule ownership remain supplied by the game. */
const KitchenCameraTouch=(()=>{
 'use strict';
 function returnHome(state,current,view,travelling=false){
  if(travelling||state?.status!=='live'||!Array.isArray(state.rooms)||
     !Number.isInteger(state.player)||state.player<0||state.player>=state.rooms.length||
     !state.rooms[state.player])return null;
  // Explicit fit is a user's survey preference. A local focus is instead
  // re-established around the actual owned room on next district entry.
  return {room:state.player,resetFocus:view?.mode==='focus',previous:current};
 }
 function railTargets(buttons,left,top,right,bottom){
  if(!Array.isArray(buttons)||buttons.length!==3||
     ![left,top,right,bottom].every(Number.isFinite)||right<=left||bottom<=top)return buttons;
  if(buttons.some((b,i)=>!b||typeof b.fn!=='function'||!Number.isFinite(b.x)||
    !Number.isFinite(b.w)||b.w<=0||b.x<left||b.x+b.w>right||
    i>0&&buttons[i-1].x+buttons[i-1].w>b.x))return buttons;
  const divisions=[left,
   (buttons[0].x+buttons[0].w+buttons[1].x)/2,
   (buttons[1].x+buttons[1].w+buttons[2].x)/2,right];
  // The visible rail is one continuous protected region. Assign its gaps
  // by adjacent visual edges, with the same half-open hit convention as
  // the host. Preserve each existing action and any input metadata.
  return buttons.map((b,i)=>({...b,x:divisions[i],y:top,w:divisions[i+1]-divisions[i],h:bottom-top}));
 }
 return Object.freeze({returnHome,railTargets});
})();
if(typeof module==='object'&&module.exports)module.exports=KitchenCameraTouch;
