/* Defensive controls only: reflow hit cells, no global canvas/font/DPR scale.
 * The existing native environment exposes backing pixels, not CSS points.
 * Use a conservative native logical target; H5 uses actual board CSS size. */
const KitchenSafeControls = (() => {
  function createMetrics(){
    let lastW=null,lastH=null,metric=Object.freeze({hit:68,cssScale:null});
    return function(canvas){
      const w=canvas.width,h=canvas.height;
      if(w===lastW&&h===lastH)return metric;lastW=w;lastH=h;
      let scale=null;
      if(typeof canvas.getBoundingClientRect==='function'){
        const r=canvas.getBoundingClientRect(),s=Math.min(r.width/360,r.height/640);
        if(Number.isFinite(s)&&s>0)scale=s;
      }
      metric=Object.freeze({cssScale:scale,hit:scale===null?68:Math.min(68,Math.max(50,Math.ceil(44/scale)+1))});
      return metric;
    };
  }
  function row(hit){
    const gap=Math.max(3,Math.min(8,Math.floor((352-5*hit)/4))),w=(352-4*gap)/5;
    return {y:34,h:hit,w,gap,x:Array.from({length:5},(_,i)=>4+i*(w+gap)),bottom:34+hit+3};
  }
  function header(page,travelling,hit){
    return page==='mapSelect'||page==='district'&&travelling?Math.max(54,hit+8):row(hit).bottom;
  }
  function rail(hit,bottom){
    const gap=8,x=352-3*hit-2*gap,y=bottom-hit-5;
    return {x,y,w:hit,h:hit,gap,rect:{left:x-4,top:y-4,right:356,bottom:bottom-1},xs:[x,x+hit+gap,x+2*(hit+gap)]};
  }
  function inRail(x,y,bottom,hit){
    const r=rail(hit,bottom).rect;
    return x>=r.left&&x<r.right&&y>=r.top&&y<r.bottom;
  }
  function modal(viewH,hit){
    const gap=10,panelH=78+hit*3+gap*2+14;
    const y=Math.max(4,(viewH-panelH)/2);
    return {y,h:panelH,first:y+74,second:y+74+hit+gap,third:y+74+2*(hit+gap),buttonH:hit};
  }
  return {createMetrics,row,header,rail,inRail,modal};
})();
if(typeof module!=='undefined')module.exports=KitchenSafeControls;
