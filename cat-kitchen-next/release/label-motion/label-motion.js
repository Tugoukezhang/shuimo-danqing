/* Independent presentation-only refinement of the existing label layout.
 * Retains exactly the existing labels, rank/HP text and dimensions. History is
 * frame-local presentation state, never persisted or written into Rules. */
const KitchenLabelMotionV1=(()=>{
 'use strict';
 const eps=1e-7,clamp=(v,a,b)=>Math.max(a,Math.min(b,v));
 const overlap=(a,b)=>Math.max(0,Math.min(a[0]+a[2],b[0]+b[2])-Math.max(a[0],b[0]))*Math.max(0,Math.min(a[1]+a[3],b[1]+b[3])-Math.max(a[1],b[1]));
 const same=(a,b)=>a&&b&&a.length===b.length&&a.every((v,i)=>v===b[i]);
 const sameRect=(a,b)=>a.every((v,i)=>Math.abs(v-b[i])<eps);
 const stats=(p,i,placed,obs,v)=>{
  const pairs=placed.map((q,k)=>k===i?0:overlap(p,q.rect));
  let soft=0,hard=[],worst=null,largest=0;
  for(const o of obs){const n=o.id===v.id?0:overlap(p,o.rect);if(o.weight>=13)hard.push(n);
   else{soft+=n*o.weight;if(n*o.weight>largest){largest=n*o.weight;worst=o;}}}
  return {pairs,soft,hard,worst};
 };
 const noWorse=(q,base)=>q.soft<=base.soft+eps&&q.pairs.every((v,i)=>v<=base.pairs[i]+eps)&&q.hard.every((v,i)=>v<=base.hard[i]+eps);
 function create(){
  let history=new Map(),session=null,signature=null,origin=null;
  function reset(){history.clear();session=null;signature=null;origin=null;}
  function place(labels,obstacles,bounds,context,identities,baseLayout){
   const nowOrigin=context.origin,changed=session!==context.session||!same(signature,context.signature)||!origin||Math.abs(origin.x-nowOrigin.x)>eps||Math.abs(origin.y-nowOrigin.y)>eps;
   if(changed)reset();session=context.session;signature=context.signature.slice();origin={...nowOrigin};
   const base=baseLayout(labels,obstacles,bounds),placed=base.map(q=>({label:q.label,rect:q.rect})),fresh=new Map();
   const [l,t,w,h]=bounds;
   for(let i=0;i<placed.length;i++){
    const q=placed[i],v=q.label,p=q.rect,ident=identities.get(v)||null,old=history.get(v.id);
    const compatible=old&&ident&&same(old.identity,ident)&&old.rect[2]===p[2]&&old.rect[3]===p[3]&&v.root&&old.root;
    const carried=compatible?[old.rect[0]+v.root.x-old.root.x,old.rect[1]+v.root.y-old.root.y,p[2],p[3]]:null;
    // Existing anchor radius was 42 for a device / 76 for a threat. Never
    // expand it just to improve an overlap metric; an old clamped edge is
    // the sole allowance, not a new displacement budget.
    const preferred=[clamp(v.rect[0],l,l+w-p[2]),clamp(v.rect[1],t,t+h-p[3])],limit=Math.max(v.role==='device'?42:76,Math.hypot(p[0]-preferred[0],p[1]-preferred[1]));
    const bounded=(r)=>r[0]>=l-eps&&r[1]>=t-eps&&r[0]+r[2]<=l+w+eps&&r[1]+r[3]<=t+h+eps&&Math.hypot(r[0]-preferred[0],r[1]-preferred[1])<=limit+eps;
    const at=(x,y)=>[clamp(x,l,l+w-p[2]),clamp(y,t,t+h-p[3]),p[2],p[3]];
    let chosen=p;
    if(!carried||!sameRect(carried,p)){
     const baseline=stats(p,i,placed,obstacles,v);
     // One exact anchor-relative previous placement. It may remain only if
     // no individual peer plate or critical obstacle gets worse, and total
     // weighted minor/fixture overlap does not increase.
     if(carried&&bounded(carried)&&noWorse(stats(carried,i,placed,obstacles,v),baseline))chosen=carried;
     else{
      // A necessary relocation has at most SIX candidates: two single-axis
      // alternatives nearest to the retained anchor, and four edges of the
      // baseline's largest minor obstruction. No unbounded search or fade.
      const options=[];if(carried){options.push(at(carried[0],p[1]),at(p[0],carried[1]));}
      if(baseline.worst&&baseline.soft>eps){const r=baseline.worst.rect;options.push(at(r[0]-p[2]-1,p[1]),at(r[0]+r[2]+1,p[1]),at(p[0],r[1]-p[3]-1),at(p[0],r[1]+r[3]+1));}
      const aim=carried||p;let bestDist=Math.hypot(p[0]-aim[0],p[1]-aim[1]),bestSoft=baseline.soft;
      for(const r of options){if(!bounded(r)||sameRect(r,p))continue;const m=stats(r,i,placed,obstacles,v);if(!noWorse(m,baseline))continue;const d=Math.hypot(r[0]-aim[0],r[1]-aim[1]);
       // No history: strictly reduce the actual layout's minor overlap.
       // Invalid history: nearest legal candidate, with minor overlap as
       // tie-break. Never force a lower-priority object away from its root.
       if(carried?(d<bestDist-eps||Math.abs(d-bestDist)<=eps&&m.soft<bestSoft-eps):(m.soft<bestSoft-eps||m.soft<=bestSoft+eps&&bestSoft<baseline.soft-eps&&d<bestDist-eps)){
        chosen=r;bestDist=d;bestSoft=m.soft;
       }
      }
     }
    }
    q.rect=chosen;if(ident&&v.root)fresh.set(v.id,{identity:ident.slice(),root:{...v.root},rect:chosen.slice()});
   }
   // Disappeared/cat-pruned/reused ids are discarded; equal numeric IDs alone
   // never restore old history. A new group member also invalidates history.
   history=fresh;return placed;
  }
  return Object.freeze({place,reset});
 }
 return Object.freeze({create,overlap});
})();
if(typeof module==='object'&&module.exports)module.exports=KitchenLabelMotionV1;
