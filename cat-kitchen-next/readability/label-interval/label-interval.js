/* Current committed-beat anchor-relative interval graph. Presentation only.
 * A single individual rank may use a predicted zero-obstruction schedule;
 * all labels/semantics stay present. No prior-frame repositioning search. */
const KitchenLabelInterval=(()=>{
 'use strict';
 const E=1e-7,STEPS=8,MAX_LABELS=12,MAX_OBS=64,MAX_SAFE=48,MAX_CHECKS=180000,MAX_EDGES=180000;
 const overlap=(a,b)=>Math.max(0,Math.min(a[0]+a[2],b[0]+b[2])-Math.max(a[0],b[0]))*Math.max(0,Math.min(a[1]+a[3],b[1]+b[3])-Math.max(a[1],b[1]));
 const clamp=(x,a,b)=>Math.max(a,Math.min(b,x)),same=(a,b)=>!!a&&!!b&&a.length===b.length&&a.every((x,i)=>x===b[i]);
 const at=(v,o,b)=>[clamp(v.rect[0]+o[0],b[0],b[0]+b[2]-v.rect[2]),clamp(v.rect[1]+o[1],b[1],b[1]+b[3]-v.rect[3]),v.rect[2],v.rect[3]];
 const rel=(v,r)=>[r[0]-v.root.x,r[1]-v.root.y],delta=(v,r)=>[r[0]-v.rect[0],r[1]-v.rect[1]],dist=(a,b)=>Math.hypot(a[0]-b[0],a[1]-b[1]);
 const jump=d=>d>=12-E?1:0;
 const better=(a,b)=>!b||a.max<b.max-E||Math.abs(a.max-b.max)<=E&&(a.count<b.count||a.count===b.count&&a.travel<b.travel-E);
 function snap(q,base,bounds){
  if(!q||q.labels.length>MAX_LABELS||q.obstacles.length>MAX_OBS)return null;
  const placed=q.placed||base(q.labels,q.obstacles,bounds),by=new Map(q.labels.map(v=>[v.id,v])),rects=new Map(placed.map(v=>[v.label.id,v.rect])),obstacles=new Map(q.obstacles.map(v=>[v.id,v.rect]));
  if(placed.length!==q.labels.length||by.size!==q.labels.length||obstacles.size!==q.obstacles.length)return null;
  return {...q,placed,by,rects,obs:obstacles};
 }
 function compatible(a,b){
  if(!a||!b||a.labels.length!==b.labels.length||a.obs.size!==b.obs.size)return false;
  for(const k of a.obs.keys())if(!b.obs.has(k))return false;
  for(let i=0;i<a.labels.length;i++){
   const x=a.labels[i],y=b.labels[i];if(x.id!==y.id||x.role!==y.role||x.priority!==y.priority||x.rect[2]!==y.rect[2]||x.rect[3]!==y.rect[3]||!same(a.identities.get(x),b.identities.get(y)))return false;
  }
  return true;
 }
 function baselineMotion(samples,id,prior){
  let max=0,count=0,travel=0,last=prior;
  for(const s of samples){const v=s.by.get(id),r=s.rects.get(id),q=rel(v,r),d=dist(last,q);max=Math.max(max,d);count+=jump(d);travel+=d;last=q;}
  return {max,count,travel};
 }
 function safeActual(id,r,base,obs){
  for(const o of obs)if(o.id!==id&&overlap(r,o.rect)>E)return false;
  for(const o of base)if(o.label.id!==id&&overlap(r,o.rect)>E)return false;
  return true;
 }
 // Swept *relative* rectangles of both endpoints. No midpoint interpolation
 // is rendered; unknown/discontinuous actual geometry is validated each RAF.
 function intervalPairs(a,b,id){const pairs=[];for(const [k,r] of a.obs)if(k!==id)pairs.push([r,b.obs.get(k)]);for(const [k,r] of a.rects)if(k!==id)pairs.push([r,b.rects.get(k)]);return pairs;}
 function safeInterval(a,b,id,o,bounds,work,pairs=intervalPairs(a,b,id)){
  const r0=at(a.by.get(id),o,bounds),r1=at(b.by.get(id),o,bounds),w=r0[2],h=r0[3];
  for(const [q0,q1] of pairs){
   if(++work.checks>MAX_CHECKS)return false;
   const l=Math.min(q0[0]-r0[0],q1[0]-r1[0]),t=Math.min(q0[1]-r0[1],q1[1]-r1[1]);
   const rr=Math.max(q0[0]+q0[2]-r0[0],q1[0]+q1[2]-r1[0]),bb=Math.max(q0[1]+q0[3]-r0[1],q1[1]+q1[3]-r1[1]);
   // Same scalar rectangle formula and comparison, no per-pair array/closure.
   if(Math.max(0,Math.min(w,l+(rr-l))-Math.max(0,l))*Math.max(0,Math.min(h,t+(bb-t))-Math.max(0,t))>E)return false;
  }
  return true;
 }
 function choose(samples,id,prior,bounds,work){
  const end=samples[STEPS],vEnd=end.by.get(id),endSlot=delta(vEnd,end.rects.get(id)),baseline=baselineMotion(samples,id,prior);
  if(baseline.max<12-E||baseline.count<1)return null;
  // Original local radius 76. Fixed 8px configuration-space lattice, not a
  // carry-local search. Also exact sampled baseline offsets/closing slot.
  const slots=[],seen=new Set(),add=o=>{if(!o.every(Number.isFinite)||Math.hypot(...o)>76+E)return;const key=o.map(x=>Math.round(x*1e6)).join(',');if(!seen.has(key)){seen.add(key);slots.push(o);}};
  for(let x=-72;x<=72;x+=8)for(let y=-72;y<=72;y+=8)add([x,y]);
  for(const s of samples)add(delta(s.by.get(id),s.rects.get(id)));
  add(endSlot);work.slots=slots.length;
  if(Math.hypot(...endSlot)>76+E)return null;
  const allowed=[];
  for(let i=0;i<STEPS;i++){
   // Close on the exact baseline endpoint throughout the last interval. This
   // never defers a jump into future uncommitted rule time.
   const source=i===STEPS-1?[endSlot]:slots,ok=[],pairs=intervalPairs(samples[i],samples[i+1],id);
   for(const o of source){if(safeInterval(samples[i],samples[i+1],id,o,bounds,work,pairs))ok.push(o);if(work.checks>MAX_CHECKS)return null;}
   if(!ok.length)return null;
   // Fixed vertex budget. Prefer original-anchor distance then deterministic
   // tie order; a pruned/no-path case stays with production baseline.
   if(ok.length>MAX_SAFE)ok.sort((a,b)=>dist(a,[0,0])-dist(b,[0,0]));
   allowed.push(ok.slice(0,MAX_SAFE));work.maxSafe=Math.max(work.maxSafe,Math.min(ok.length,MAX_SAFE));
  }
  const first=samples[0].by.get(id),limit=baseline.count,dp=[];
  for(const o of allowed[0]){
   const d=dist(prior,rel(first,at(first,o,bounds))),n=jump(d),row=new Array(limit+1);
   if(d<=baseline.max+E&&n<=limit)row[n]={slot:o,max:d,count:n,travel:d,prev:null};dp.push(row);
  }
  let rows=dp;
  for(let i=1;i<STEPS;i++){
   const v=samples[i].by.get(id),next=[],priorRects=allowed[i-1].map(o=>at(v,o,bounds));
   for(const o of allowed[i]){
    const row=new Array(limit+1),r=at(v,o,bounds);
    for(let j=0;j<rows.length;j++){const lastRow=rows[j],other=priorRects[j],d=Math.hypot(r[0]-other[0],r[1]-other[1]),inc=jump(d);
     for(const p of lastRow)if(p){
      if(++work.edges>MAX_EDGES)return null;
      const n=p.count+inc;if(n>limit||d>baseline.max+E)continue;
      const max=Math.max(p.max,d),travel=p.travel+d;const old=row[n];
      if(!old||max<old.max-E||Math.abs(max-old.max)<=E&&travel<old.travel-E)row[n]={slot:o,max,count:n,travel,prev:p};
     }
    }
    next.push(row);
   }
   rows=next;
  }
  let best=null;for(const row of rows)for(const p of row)if(p&&better(p,best))best=p;
  if(!best||best.max>baseline.max+E||best.count>baseline.count||!(best.max<baseline.max-E||best.count<baseline.count))return null;
  const schedule=[];for(let p=best;p;p=p.prev)schedule.unshift(p.slot);
  if(schedule.length!==STEPS)return null;
  return {id,schedule,baseline,planned:{max:best.max,count:best.count,travel:best.travel}};
 }
 function create(){
  let session=null,view=null,beat=null,previous=new Map(),plan=null;const summary={beats:0,sampleCalls:0,solved:0,activeFrames:0,aborted:0,maxChecks:0,maxEdges:0,maxSlots:0,maxSafe:0,maxSamples:0,last:null};
  function reset(){session=null;view=null;beat=null;previous.clear();plan=null;}
  function place(labels,obstacles,bounds,identities,ctx,base,sample){
   const baseline=base(labels,obstacles,bounds);let out=baseline;
   const changed=session!==ctx.session||view!==ctx.view;
   if(changed){previous.clear();plan=null;beat=ctx.beat;session=ctx.session;view=ctx.view;}
   const actual={labels,obstacles,identities,placed:baseline};
   if(!changed&&beat!==ctx.beat){
    beat=ctx.beat;plan=null;
    if(ctx.eligible&&ctx.f<=.08&&previous.size&&labels.length<=MAX_LABELS&&obstacles.length<=MAX_OBS){
     summary.beats++;const w={checks:0,edges:0,slots:0,maxSafe:0,samples:0};
     const get=f=>{w.samples++;summary.sampleCalls++;return snap(f===ctx.f?actual:sample(f),base,bounds);};
     const a=get(0),b=get(1),now=snap(actual,base,bounds);
     if(compatible(a,b)&&compatible(a,now)){
      // Only the single strongest endpoint motion witness enters graph work.
      let choice=null,value=0;
      for(const v of a.labels){if(v.role!=='rank'||!v.root)continue;const old=previous.get(v.id);if(!old||!same(old.identity,a.identities.get(v)))continue;
       const q=b.by.get(v.id),d=dist(rel(v,a.rects.get(v.id)),rel(q,b.rects.get(v.id))),e=dist(old.rel,rel(q,b.rects.get(v.id))),score=Math.max(d,e);if(score>value&&score>=12-E){value=score;choice={id:v.id,prior:old.rel};}}
      if(choice){const samples=[a];for(let i=1;i<STEPS;i++)samples.push(get(i/STEPS));samples.push(b);
       if(samples.every(s=>compatible(a,s))){const v0=a.by.get(choice.id),pref0=rel(v0,v0.rect);
        if(samples.every(s=>{const v=s.by.get(choice.id);return dist(pref0,rel(v,v.rect))<=E;})){
         const next=choose(samples,choice.id,choice.prior,bounds,w);if(next){plan={...next,reference:a};summary.solved++;}
        }
       }
      }
     }
     summary.maxChecks=Math.max(summary.maxChecks,w.checks);summary.maxEdges=Math.max(summary.maxEdges,w.edges);summary.maxSlots=Math.max(summary.maxSlots,w.slots);summary.maxSafe=Math.max(summary.maxSafe,w.maxSafe);summary.maxSamples=Math.max(summary.maxSamples,w.samples);summary.last={beat:ctx.beat,work:{...w},planned:plan?{id:plan.id,baseline:plan.baseline,planned:plan.planned,schedule:plan.schedule}:null};
    }
   }
   if(plan){const now=snap(actual,base,bounds),slot=plan.schedule[clamp(Math.floor(ctx.f*STEPS),0,STEPS-1)],v=now?.by.get(plan.id);
    const r=v&&at(v,slot,bounds);
    if(!ctx.eligible||!compatible(plan.reference,now)||!r||!safeActual(plan.id,r,baseline,obstacles)){plan=null;summary.aborted++;}
    else{out=baseline.map(p=>p.label.id===plan.id?{label:p.label,rect:r}:p);summary.activeFrames++;}
   }
   previous=new Map(out.filter(p=>p.label.role==='rank'&&p.label.root).map(p=>[p.label.id,{identity:identities.get(p.label)?.slice(),rel:rel(p.label,p.rect)}]));
   return out;
  }
  return Object.freeze({place,reset,stats:()=>({...summary})});
 }
 return Object.freeze({create,choose,snap,compatible,safeInterval,limits:Object.freeze({steps:STEPS,maxLabels:MAX_LABELS,maxObstacles:MAX_OBS,maxSafe:MAX_SAFE,maxChecks:MAX_CHECKS,maxEdges:MAX_EDGES})});
})();
if(typeof module==='object'&&module.exports)module.exports=KitchenLabelInterval;
