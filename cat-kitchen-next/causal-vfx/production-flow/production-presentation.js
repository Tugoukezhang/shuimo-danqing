/* Short defense-only causal marks. No quantity text or invented transfer/power
 * links. Receipts are already committed; nothing here influences Rules. */
const KitchenProductionPresentation = (() => {
  const LIFE=420, DELAY=40;
  const incomeRank={garden:5,greenhouse:4,apiary:4,reserve:3,ladle:2,ember:1,stove:0};
  function create(){
    let beat=null,at=0,events=[];
    function clear(){beat=null;at=0;events=[];}
    function receive(d,now){
      if(!d||!Number.isInteger(d.t)||!Number.isInteger(d.room)||d.room<0||d.room>3||!Number.isFinite(now))return;
      if(d.t!==beat){beat=d.t;at=now;events=[];}
      if(events.length<64)events.push(d);
    }
    function choices(room,focus,overview,now){
      const age=(now-at-DELAY)/LIFE;
      if(beat===null||age<0||age>=1)return [];
      const c=[],related=d=>d.room===focus||d.target===focus;
      // Each endpoint has one truthful marker at its actual sender/receiver.
      const out=events.find(d=>d.kind==='relay'&&d.room===room&&related(d)&&d.amount>0);
      const incoming=events.find(d=>d.kind==='relay'&&d.target===room&&related(d)&&d.amount>0);
      if(out)c.push({kind:'send',receipt:out,slot:out.slots?.[0]??null,rank:5,age});
      if(incoming)c.push({kind:'receive',receipt:incoming,slot:null,rank:5,age});
      // Neighbor marks are only transfers involving selected/player room.
      if(room===focus){
        const powers=events.filter(d=>d.kind==='power'&&d.room===room);
        const active=powers.find(d=>d.levels>0),short=powers.some(d=>d.available<d.demand&&!d.blockedBy);
        if(active||short){const d=active||powers.find(v=>v.available<v.demand&&!v.blockedBy);
          c.push({kind:active?'power':'powerShort',receipt:d,slot:active?.mode==='allocated'?(active.slots?.[0]??null):null,rank:4,age,shortage:short});}
        const income=events.filter(d=>d.room===room&&Object.prototype.hasOwnProperty.call(incomeRank,d.kind)&&d.amount>0).sort((a,b)=>incomeRank[b.kind]-incomeRank[a.kind]||b.amount-a.amount)[0];
        if(income)c.push({kind:income.kind,receipt:income,slot:income.slots?.[0]??null,rank:income.kind==='stove'?1:3,age});
      }
      return c.sort((a,b)=>b.rank-a.rank).slice(0,overview?1:room===focus?2:1);
    }
    return {receive,choices,clear};
  }
  // Keep marks inside room floor, outside HUD bound and away from the door
  // root. Try small offsets, never draw a long fabricated transfer route.
  function locate(anchor,bounds,gate,size){
    const {left,top,right,bottom}=bounds,pad=size+2;
    if(![anchor.x,anchor.y,left,top,right,bottom,gate.x,gate.y,size].every(Number.isFinite)||right-left<pad*2||bottom-top<pad*2)return null;
    const points=[[0,size*1.66],[size*1.35,size*1.20],[-size*1.35,size*1.20],[size*1.65,0],[-size*1.65,0]];
    for(const [dx,dy] of points){const x=anchor.x+dx,y=anchor.y+dy;
      if(x>=left+pad&&x<=right-pad&&y>=top+pad&&y<=bottom-pad&&Math.hypot(x-gate.x,y-gate.y)>size*2.1)return {x,y};}
    return null;
  }
  return {create,locate,LIFE,DELAY};
})();
if(typeof module!=='undefined')module.exports=KitchenProductionPresentation;
