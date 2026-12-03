// Stage3: accept an action only against the currently painted exact target.
// No layout, route, resource, sound, or rule change.
const inputGuardStage3=(()=>{
 const hit=(b,x,y)=>b.hit?b.hit(x,y):x>=b.x&&x<b.x+b.w&&y>=b.y&&y<b.y+b.h;
 const pick=(buttons,x,y,world=false)=>buttons.find(b=>hit(b,x,y))||
  (world?buttons.find(b=>!b.hit&&x>=b.x-2&&x<b.x+b.w+2&&y>=b.y-3&&y<b.y+b.h+3):undefined);
 const sameRect=(a,b)=>['x','y','w','h'].every(k=>Number.isFinite(a[k])&&Number.isFinite(b[k])&&Math.abs(a[k]-b[k])<=.5);
 // Compare callback source only on press/release, not in the drawing loop. The
 // context snapshot also distinguishes rows using identical closures.
 const capture=(buttons,x,y,session,context)=>{
  const target=pick(buttons,x,y);return target?{target,session,context}:null;
 };
 const matches=(press,buttons,x,y,session,context)=>{
  if(!press||press.session!==session||press.context!==context)return false;
  const b=pick(buttons,x,y);if(!b)return false;
  const a=press.target;
  return (a===b||sameRect(a,b)&&!!a.hit===!!b.hit&&
   Function.prototype.toString.call(a.fn)===Function.prototype.toString.call(b.fn));
 };
 return {pick,capture,matches};
})();
