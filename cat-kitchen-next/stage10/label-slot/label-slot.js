/* Cheap obstacle-side rail token. Presentation only, one active rank.
 * No trajectory sampling, per-beat planning, broad candidate search or
 * hidden labels. Original layout remains the authoritative fallback. */
const KitchenLabelSlot10=(()=>{
 'use strict';
 const EPS=1e-7,MAX_LABELS=12,MAX_OBS=64,MAX_TESTS=1000,MAX_RANKS=6;
 const overlap=(a,b)=>Math.max(0,Math.min(a[0]+a[2],b[0]+b[2])-Math.max(a[0],b[0]))*Math.max(0,Math.min(a[1]+a[3],b[1]+b[3])-Math.max(a[1],b[1]));
 const same=(a,b)=>!!a&&!!b&&a.length===b.length&&a.every((v,i)=>v===b[i]);
 const clamp=(v,a,b)=>Math.max(a,Math.min(b,v));
 const rel=(v,r)=>[r[0]-v.root.x,r[1]-v.root.y],dist=(a,b)=>Math.hypot(a[0]-b[0],a[1]-b[1]);
 function actorOf(o,actors){return o.id.startsWith('body:cat:')?actors[Number(o.id.slice(9))]||null:null;}
 function edgeX(o,side,w){return side<0?o.rect[0]-w-1:o.rect[0]+o.rect[2]+1;}
 function railRect(v,token,o,b){
  const x=edgeX(o,token.side,v.rect[2]),y=clamp(v.root.y+token.ry,b[1],b[1]+b[3]-v.rect[3]);
  if(x<b[0]-EPS||x+v.rect[2]>b[0]+b[2]+EPS||Math.hypot(x-v.rect[0],y-v.rect[1])>76+EPS)return null;
  return [x,y,v.rect[2],v.rect[3]];
 }
 // Actual obstacle or peer gap witness. Never compare a new arbitrary
 // placement to a soft score; only a zero-intersection existing rail may stay.
 function conflict(id,r,base,obs,work){
  for(const o of obs){if(++work.tests>MAX_TESTS)return {id:'budget'};if(o.id!==id&&overlap(r,o.rect)>EPS)return o;}
  const m=[r[0]-1,r[1]-1,r[2]+2,r[3]+2];
  for(const p of base){if(++work.tests>MAX_TESTS)return {id:'budget'};if(p.label.id!==id&&overlap(m,p.rect)>EPS)return {id:'peer:'+p.label.id,rect:p.rect};}
  return null;
 }
 function memberSignature(labels,ids){return labels.map(v=>({id:v.id,role:v.role,w:v.rect[2],h:v.rect[3],members:ids.get(v)?.slice()}));}
 function sameMembership(a,b){return !!a&&a.length===b.length&&a.every((v,i)=>{const q=b[i];return v.id===q.id&&v.role===q.role&&v.w===q.w&&v.h===q.h&&same(v.members,q.members);});}
 function observe(v,r,base,obs,actors,work){
  for(const o of obs){
   if(++work.tests>MAX_TESTS)return null;const actor=actorOf(o,actors);if(!actor)continue;
   for(const side of [-1,1])if(Math.abs(r[0]-edgeX(o,side,r[2]))<1e-5){
    if(conflict(v.id,r,base,obs,work))return null;
    return {actor,side,ry:r[1]-v.root.y};
   }
  }
  return null;
 }
 function create(){
  let session=null,view=null,members=null,prior=new Map(),active=null,exhausted=new Set();
  const summary={frames:0,activated:0,retained:0,conflicts:0,smallSteps:0,expired:0,maxTests:0,maxAlternatives:0,last:null};
  function reset(){session=null;view=null;members=null;prior.clear();active=null;exhausted.clear();}
  function place(labels,obs,bounds,ids,ctx,baseLayout){
   const base=baseLayout(labels,obs,bounds),work={tests:0,alternatives:0};let out=base;summary.frames++;
   if(!ctx.allowed||labels.length>MAX_LABELS||obs.length>MAX_OBS){reset();return base;}
   const signature=memberSignature(labels,ids);
   if(session!==ctx.session||view!==ctx.view||!sameMembership(members,signature)){
    prior.clear();active=null;exhausted.clear();session=ctx.session;view=ctx.view;members=signature;
   }
   const ranks=base.filter(p=>p.label.role==='rank'&&p.label.root&&ids.get(p.label)?.length===1);
   // One active rank; only activate on a real abrupt baseline slot change
   // from an observed edge of a persistent actual obstacle, never search for
   // arbitrary better layouts every frame.
   if(!ctx.eligible)active=null;
   else if(!active){let best=null,value=0;
    for(const p of ranks.slice(0,MAX_RANKS)){
     const v=p.label,h=prior.get(v.id);if(!h?.token||!same(h.identity,ids.get(v))||exhausted.has(h.identity[0]))continue;
     const rootDelta=Math.hypot(v.root.x-h.root.x,v.root.y-h.root.y),d=dist(h.rel,rel(v,p.rect));
     if(rootDelta<=6+EPS&&d>=12-EPS&&d>value){value=d;best={id:v.id,identity:h.identity.slice(),token:{...h.token}};}
    }
    if(best){active=best;summary.activated++;summary.last={id:best.id,event:'actual-baseline-jump',jump:value};}
   }
   function expire(reason){if(active){exhausted.add(active.identity[0]);summary.expired++;summary.last={id:active.id,event:'expired',reason};active=null;}}
   if(active){
    const p=ranks.find(x=>x.label.id===active.id),v=p?.label,h=v&&prior.get(v.id),token=active.token;
    // Numeric index is not identity. Resolve the same obstacle's real actor
    // object each frame; removal/replacement expires rather than reassigns.
    const o=obs.find(x=>actorOf(x,ctx.actors)===token.actor);
    if(!v||!h||!same(active.identity,ids.get(v))||!o)expire('identity/rail absent');
    else{
     let r=railRect(v,token,o,bounds);
     const acceptable=q=>{if(!q)return false;const d=dist(h.rel,rel(v,q)),dBase=dist(h.rel,rel(v,p.rect));return d<12-EPS||d<=dBase+EPS;};
     if(!r||!acceptable(r))expire('radius/clip/motion');
     else{
      const blocker=conflict(v.id,r,base,obs,work);
      if(blocker){
       summary.conflicts++;let chosen=null;
       // A real intersecting rectangle determines the tangent sign. Only four
       // fixed local shifts, <=8px; no global/baseline alternate slot search.
       if(blocker.rect){const away=r[1]+r[3]/2>=blocker.rect[1]+blocker.rect[3]/2?1:-1;
        for(const d of [4*away,-4*away,8*away,-8*away]){
         work.alternatives++;const next={...token,ry:token.ry+d},q=railRect(v,next,o,bounds);
         if(q&&acceptable(q)&&!conflict(v.id,q,base,obs,work)){chosen={next,q};break;}
         if(work.tests>MAX_TESTS)break;
        }
       }
       if(chosen){active.token=chosen.next;r=chosen.q;summary.smallSteps++;summary.last={id:v.id,event:'actual-conflict-tangent',blocker:blocker.id,step:chosen.next.ry-token.ry};}
       else expire(blocker.id);
      }
      if(active){out=base.map(q=>q.label.id===v.id?{label:q.label,rect:r}:q);summary.retained++;}
     }
    }
   }
   const fresh=new Map();
   for(const p of out.filter(p=>p.label.role==='rank'&&p.label.root&&ids.get(p.label)?.length===1).slice(0,MAX_RANKS)){
    const v=p.label,identity=ids.get(v),token=active?.id===v.id?{...active.token}:observe(v,p.rect,out,obs,ctx.actors,work);
    fresh.set(v.id,{identity:identity.slice(),root:{x:v.root.x,y:v.root.y},rel:rel(v,p.rect),token});
   }
   prior=fresh;summary.maxTests=Math.max(summary.maxTests,work.tests);summary.maxAlternatives=Math.max(summary.maxAlternatives,work.alternatives);
   return out;
  }
  return Object.freeze({place,reset,stats:()=>({...summary})});
 }
 return Object.freeze({create,limits:Object.freeze({maxLabels:MAX_LABELS,maxObs:MAX_OBS,maxTests:MAX_TESTS,maxRanks:MAX_RANKS,alternatives:4})});
})();
if(typeof module==='object'&&module.exports)module.exports=KitchenLabelSlot10;
