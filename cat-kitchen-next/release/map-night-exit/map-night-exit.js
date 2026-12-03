/* Real safe withdrawal preserves the entire route, with the existing footer
 * controls/notice kept outside the automatic overview. Presentation only. */
const KitchenNightExit=(()=>{
 'use strict';
 const safe=(night,quota)=>!!night&&night.goal===0&&Number.isFinite(quota)&&quota>0&&night.food>=quota;
 const mapBottom=(night,quota,bottom)=>safe(night,quota)?bottom-82:bottom;
 function reveal(view,night,quota){
  if(!safe(night,quota))return false;
  view.mode='fit';view.manual=true;return true;
 }
 return Object.freeze({safe,mapBottom,reveal});
})();
if(typeof module==='object'&&module.exports)module.exports=KitchenNightExit;
