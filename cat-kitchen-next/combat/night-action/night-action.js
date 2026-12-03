/* Night-only presentation policy. No rule writes, no synthetic contact,
 * no geometry correction and no altered combat time. Actual rule callbacks
 * still generate every pulse; pause uses the same frozen night rule clock.
 */
function createNightActionPresentation(){
  let session=null,queue=[];
  function sync(n){
    if(session!==n){session=n;queue=[];}
    return !!n&&Number.isFinite(n.time);
  }
  function pulse(n,cell,point,roomId=-1,delay=0,gain=1){
    if(!sync(n)||!point||!Number.isFinite(point.x)||!Number.isFinite(point.y))return;
    const at=n.time*1000+delay;
    if(queue.some(e=>e.cell===cell&&e.roomId===roomId&&Math.abs(e.at-at)<8&&
        Math.hypot(e.point.x-point.x,e.point.y-point.y)<3))return;
    queue.push({cell,point:{x:point.x,y:point.y},roomId,at,gain});
    if(queue.length>48)queue.shift();
  }
  function visible(n,onlyRoom=-1){
    if(!sync(n))return [];
    const now=n.time*1000;
    return queue.filter(e=>(onlyRoom<0||e.roomId===onlyRoom)&&now>=e.at&&now-e.at<560)
      .slice(-8).map(e=>({...e,point:{...e.point},age:(now-e.at)/560}));
  }
  function appearance(n,orangeMotionReady){
    const moving=n.at!==n.next,injured=n.hitUntil>n.time,skill=n.skillUntil>n.time;
    const ordinary=!moving&&n.at>=3&&n.at<=6&&n.goal===n.at+4&&n.paw>.28;
    if(injured)return {pose:3,actionAge:undefined};
    // Existing pose 2 is the species-specific special action (not a generic paw).
    // The orange normal-attack animation is deliberately used only for the
    // ordinary contact. A real skill retains its authored static pose.
    if(skill)return {pose:2,actionAge:undefined};
    if(ordinary&&n.kind==='橘猫'&&orangeMotionReady)
      return {pose:2,actionAge:Math.max(0,(.7-n.paw)*1000)};
    // No ordinary contact sequence exists for the other species (or a
    // missing orange motion atlas). Keep the neutral illustration; the true
    // rule-triggered impact pulse conveys contact without a false skill pose.
    return {pose:moving?1:0,actionAge:undefined};
  }
  return Object.freeze({pulse,visible,appearance});
}
if(typeof module==='object'&&module.exports)module.exports=createNightActionPresentation;
