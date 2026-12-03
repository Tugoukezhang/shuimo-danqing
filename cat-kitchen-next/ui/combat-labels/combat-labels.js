/* Original bounded, presentation-only label placement. No state mutations,
 * draw calls, hit regions, camera scaling or asset reads. Rects are logical px. */
const KitchenCombatLabels=(()=>{
 const clamp=(v,a,b)=>Math.max(a,Math.min(b,v));
 const intersect=(a,b)=>Math.max(0,Math.min(a[0]+a[2],b[0]+b[2])-Math.max(a[0],b[0]))*Math.max(0,Math.min(a[1]+a[3],b[1]+b[3])-Math.max(a[1],b[1]));
 const rankText=(n,ranks)=>{const v=ranks.filter(Number.isFinite),lo=Math.min(...v),hi=Math.max(...v);return '×'+n+(v.length?' Lv'+lo+(hi===lo?'':'–'+hi):'');};
 const stats=cats=>({count:cats.length,ranks:cats.map(c=>c.trailRank).filter(Boolean),hp:cats.reduce((v,c)=>v+Math.max(0,c.hp),0),maxHp:cats.reduce((v,c)=>v+Math.max(1,c.maxHp||c.hp),0)});
 // Limit candidate search to same local neighbourhood. A displaced device badge
 // cannot migrate across a room; threat labels may move farther beside a crowd.
 const offsets=[[0,0],[0,-16],[0,16],[-18,0],[18,0],[-30,-12],[30,-12],[-30,12],[30,12],[0,-32],[0,32],[0,-40],[0,40],[-18,-30],[18,-30],[-18,30],[18,30],[-42,0],[42,0],[-42,-22],[42,-22],[-42,22],[42,22],[0,-48],[0,48],[-60,0],[60,0],[-54,-42],[54,-42],[-54,42],[54,42],[0,-64],[0,64],[-72,-20],[72,-20],[-72,20],[72,20]];
 function layout(labels,obstacles,bounds){
  const [l,t,w,h]=bounds,placed=[],occupied=[];
  const ordered=labels.map((v,i)=>({v,i})).sort((a,b)=>a.v.priority-b.v.priority||a.i-b.i);
  for(const {v} of ordered){
   // Keep narrow device levels attached close to their own tile.  The earlier
   // room-relative anchor is an available candidate, never an imposed answer.
   const preferred=v.rect,limit=v.role==='device'?42:76;
   const candidates=[];const seen=new Set();
   const add=(x,y)=>{const p=[clamp(x,l,l+w-preferred[2]),clamp(y,t,t+h-preferred[3]),preferred[2],preferred[3]];const k=p[0]+','+p[1];if(!seen.has(k)){seen.add(k);candidates.push(p);}};
   for(const [dx,dy] of offsets){if(Math.hypot(dx,dy)>limit)continue;add(preferred[0]+dx,preferred[1]+dy);}
   let best=null,score=Infinity;
   // Filter once against the finite search neighbourhood, not for every
   // candidate. Own device may touch its own mount; other assets never waived.
   const region=[preferred[0]-limit-12,preferred[1]-limit-12,preferred[2]+2*limit+24,preferred[3]+2*limit+24];
   const nearby=obstacles.filter(o=>o.id!==v.id&&intersect(o.rect,region)>0);
   // Close the real small gaps between body bounds. Only nearby obstacles
   // directly crossing the preferred rectangle are eligible (at most eight).
   // This avoids a coarse-grid badge landing 5px into a chef or machine.
   const edges=nearby.map(o=>({o,over:intersect(preferred,o.rect)})).filter(o=>o.over>0).sort((a,b)=>b.over*b.o.weight-a.over*a.o.weight).slice(0,8);
   const edge=(x,y)=>{if(Math.hypot(x-preferred[0],y-preferred[1])<=limit)add(x,y);};
   for(const {o} of edges){const [x,y,w,h]=o.rect;edge(x-preferred[2]-1,preferred[1]);edge(x+w+1,preferred[1]);edge(preferred[0],y-preferred[3]-1);edge(preferred[0],y+h+1);}

   for(const p of candidates){
    const dx=p[0]-preferred[0],dy=p[1]-preferred[1];
    let cost=(dx*dx+dy*dy)*.014;
    for(const q of occupied)cost+=intersect([p[0]-1,p[1]-1,p[2]+2,p[3]+2],q)*32;
    for(const o of nearby)cost+=intersect(p,o.rect)*o.weight;
    if(cost<score-1e-7){best=p;score=cost;if(cost===0)break;}
   }
   if(best){occupied.push(best);placed.push({label:v,rect:best});}
  }
  return placed;
 }
 return Object.freeze({layout,rankText,stats,intersect});
})();
