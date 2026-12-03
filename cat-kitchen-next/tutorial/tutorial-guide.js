/* Independent first-build UI policy. It needs the real host Rules object.
 * Rules remains the sole authority for price, eligibility, purchase and time.
 * This object changes only record.firstGuide on explicit tutorial actions.
 */
function createFirstBuildGuide(R){
  const active = s => s?.record?.firstGuide === 'edge' || s?.record?.firstGuide === 'build';
  function ownRoom(s,room){
    if(!active(s) || s.status !== 'live' || room !== s.player) return null;
    if(R.trailActive?.(s) && (R.trailTravelling?.(s) || !R.trailRoomActive?.(s,room))) return null;
    const r = s.rooms?.[room];
    return r?.hp>0 && Array.isArray(r.slots) ? r : null;
  }
  function quote(s,room,slot){
    const r = ownRoom(s,room);
    if(!r || !Number.isInteger(slot) || slot<0 || slot>=r.slots.length || r.slots[slot]!=null) return null;
    const wallet = s.rooms[s.player].food;
    const price = R.constructionCost(r,slot,'spray',1);
    if(!Number.isFinite(wallet) || !Number.isFinite(price)) return null;
    return {slot,price,wallet,shortfall:Math.max(0,price-wallet),nearDoor:!!R.nearDoor(r,slot)};
  }
  function recommended(s,room){
    const r = ownRoom(s,room);
    if(!r) return [];
    const free = r.slots.map((_,j)=>quote(s,room,j)).filter(Boolean);
    const door = free.filter(q=>q.nearDoor);
    if(door.length) return door;
    // The original nearest-door test can have every nearest cell occupied.
    // Give the existing guide a truthful fallback rather than an impossible task.
    return free.sort((a,b)=>a.price-b.price || a.slot-b.slot).slice(0,1);
  }
  function marker(s,room,slot){
    return recommended(s,room).some(q=>q.slot===slot);
  }
  function select(s,room,slot){
    if(!ownRoom(s,room)) return false;
    const valid=marker(s,room,slot);
    s.record.firstGuide=valid?'build':'edge';
    return valid;
  }
  function close(s,drawer){
    if(s.record?.firstGuide==='build' && drawer?.kind==='build' && drawer.room===s.player)
      s.record.firstGuide='edge';
  }
  function finish(s,room,j,before,success){
    if(success && active(s) && room===s.player && before===null &&
       s.rooms?.[room]?.slots?.[j]?.type==='spray' && s.rooms[room].slots[j].level===1)
      s.record.firstGuide='done';
    return success;
  }
  function build(s,room,j,type){
    const before=s.rooms?.[room]?.slots?.[j];
    return finish(s,room,j,before,R.build(s,room,j,type));
  }
  function firstSprayer(s,borrow){
    const room=s.player,j=s.rooms?.[room]?.slots?.indexOf(null)??-1;
    const before=s.rooms?.[room]?.slots?.[j];
    return finish(s,room,j,before,R.firstSprayer(s,borrow));
  }
  function hint(s,room,drawer){
    if(!ownRoom(s,room)) return null;
    const opts=recommended(s,room);
    if(!opts.length) return '2/3 无空格 · 回收后建喷水器';
    const selected=s.record.firstGuide==='build' && drawer?.kind==='build' && drawer.room===room
      ? opts.find(q=>q.slot===drawer.slot):null;
    const q=selected || opts.reduce((a,b)=>a.price<=b.price?a:b);
    if(q.shortfall) return (selected?'3/3':'2/3')+' 喷'+q.price+'粮 差'+q.shortfall+' · 等产粮';
    if(selected) return '3/3 建喷水器'+q.price+'粮 · 库'+q.wallet;
    return '2/3 '+(q.nearDoor?'点金边':'门边已占 · 点金格')+' · 喷'+q.price+'粮'+(opts.some(v=>v.price!==q.price)?'起':'');
  }
  function shortageBadge(s,room,slot,type){
    if(type!=='spray' || !marker(s,room,slot)) return null;
    const q=quote(s,room,slot);
    return q?.shortfall ? '价'+q.price+' 差'+q.shortfall : null;
  }
  return Object.freeze({active,quote,recommended,marker,select,close,build,firstSprayer,hint,shortageBadge});
}
if(typeof module==='object' && module.exports) module.exports=createFirstBuildGuide;
