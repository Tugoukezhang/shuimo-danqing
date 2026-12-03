/* Independent procurement/readout view model for real host Rules.
 * No rule mutation: only the existing purchase path can commit a construction.
 */
function createCommerceHud(R){
  const nearFinite = v=>typeof v==='number'&&Number.isFinite(v);
  function quote(s,room,slot,type){
    const r=s.rooms?.[room],payer=s.rooms?.[s.player],device=R.devices[type];
    if(!r||!payer||!device||!Number.isInteger(slot)||slot<0||slot>=r.slots.length)return null;
    const price=R.constructionCost(r,slot,type,1),wallet=payer.food;
    if(!nearFinite(price)||!nearFinite(wallet))return null;
    const effect=typeof R.calibratedEffectText==='function'?R.calibratedEffectText(s,type,1,r):R.effectText(type,1,r);
    const shortfall=Math.max(0,price-wallet);
    const active=s.status==='live'&&r.hp>0&&r.slots[slot]==null&&
      (!R.trailActive?.(s)||!R.trailTravelling?.(s)&&R.trailRoomActive?.(s,room));
    return {room,slot,type,name:device.name,price,wallet,shortfall,effect:String(effect),active,allowed:active&&!shortfall};
  }
  function confirmation(s,drawer,quoteShown){
    if(!drawer||drawer.kind!=='build'||drawer.room!==quoteShown.room||drawer.slot!==quoteShown.slot||drawer.quoteType!==quoteShown.type)return false;
    const current=quote(s,drawer.room,drawer.slot,drawer.quoteType);
    return !!current&&current.allowed&&current.price===quoteShown.price;
  }
  function cardPrice(price,wallet,hp){
    if(!hp)return '房间失守';
    const n=Math.max(0,price-wallet);
    return n?'价'+price+' 差'+n:price+' 食材';
  }
  function payLabel(q){
    if(!q?.active)return '当前不可建造';
    return q.shortfall?'缺 '+q.shortfall+' 食材':'建造 '+q.price;
  }
  function statuses(s,room){
    const r=s.rooms[room],wallet=s.rooms[s.player].food,supply=R.energy(r);
    return {wallet:String(wallet),power:supply.made+'/'+supply.need,door:r.door+'/90',hp:r.hp+'/65',
      doorRatio:r.door/90,hpRatio:r.hp/65,doorDanger:r.door<=30,hpDanger:r.hp<25,powerDanger:supply.need>supply.made};
  }
  return Object.freeze({quote,confirmation,cardPrice,payLabel,statuses});
}
if(typeof module==='object'&&module.exports)module.exports=createCommerceHud;
