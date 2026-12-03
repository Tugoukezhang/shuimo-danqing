/* Defense effects only. Rules' own beat clock, UI phase, night timeline and
 * result input gate remain independent. Integral timestamps are never saved. */
const KitchenDefenseClock = (() => {
  function create(session) {
    let elapsed=0,owner=session,tailBase=null;
    return {
      now(){return elapsed;},
      bound(next){return owner===next;},
      reset(next){owner=next;elapsed=0;tailBase=null;},
      advance(dt){if(tailBase===null&&Number.isFinite(dt)&&dt>0)elapsed+=Math.min(dt,250);},
      beginTail(){tailBase=elapsed;},
      tail(age){if(tailBase!==null&&Number.isFinite(age)&&age>=0)elapsed=tailBase+age;},
      // The existing terminal receipt API deliberately consumes absolute wall
      // timestamps. Project a copy, never alter the current flight or actor ref.
      wallFlight(f,wall){return {...f,at:wall+(f.at-elapsed)};}
    };
  }
  return {create};
})();
if(typeof module!=='undefined')module.exports=KitchenDefenseClock;
