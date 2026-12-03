/* Pause/lobby modal controls only. No world projection/header/rail changes.
 * H5 actual board CSS size; native conservative logical fallback. */
const KitchenSafeModal=(()=>{
 function createMetrics(){
  let w0=null,h0=null,value=Object.freeze({hit:68,cssScale:null});
  return canvas=>{
   if(canvas.width===w0&&canvas.height===h0)return value;w0=canvas.width;h0=canvas.height;
   let scale=null;if(typeof canvas.getBoundingClientRect==='function'){const r=canvas.getBoundingClientRect(),s=Math.min(r.width/360,r.height/640);if(Number.isFinite(s)&&s>0)scale=s;}
   value=Object.freeze({cssScale:scale,hit:scale===null?68:Math.min(68,Math.max(50,Math.ceil(44/scale)+1))});return value;
  };
 }
 function modal(viewH,hit){
  const gap=10,h=78+3*hit+2*gap+14,y=Math.max(4,(viewH-h)/2);
  return {y,h,first:y+74,second:y+74+hit+gap,third:y+74+2*(hit+gap),buttonH:hit};
 }
 return {createMetrics,modal};
})();
if(typeof module!=='undefined')module.exports=KitchenSafeModal;
