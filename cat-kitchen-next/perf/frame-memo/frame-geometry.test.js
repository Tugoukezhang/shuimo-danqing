/* Exact host math extraction and repeated render-call model.
 * Not a browser paint/performance measurement or natural encounter. */
'use strict';
const A=require('node:assert/strict'),fs=require('node:fs'),Module=require('node:module'),path=require('node:path');
const Memo=require('./frame-memo.js'),input=JSON.parse(fs.readFileSync(0,'utf8'));
const ruleFile=path.resolve(input.rulesFile),m=new Module(ruleFile,module);m.filename=ruleFile;m.paths=Module._nodeModulePaths(path.dirname(ruleFile));m._compile(input.rules,ruleFile);const R=m.exports;
function chunk(source,start,end){
 const a=source.indexOf(start),b=source.indexOf(end,a+start.length);A(a>=0&&b>a, start);return source.slice(a,b);
}
const footOld=chunk(input.old,' function stagedFoot48(c,f=Math.min(1,clock/1000)){',' function actorSize48(c,project){').replace('function stagedFoot48(c,f=Math.min(1,clock/1000)){','function stagedFootRaw5(c,f){');
const footNew=chunk(input.new,' function stagedFootRaw5(c,f){',' function actorSize48(c,project){');
A.equal(footOld,footNew,'exact unchanged foot math');
const sizeOld=chunk(input.old,' function actorSize48(c,project){',' function defenseBody(').replace('function actorSize48(c,project){','function actorSizeRaw5(c,project){');
const sizeNew=chunk(input.new,' function actorSizeRaw5(c,project){',' function defenseBody(');
A.equal(sizeOld,sizeNew,'exact unchanged size math');
function harness(source,memoized){
 const optics=chunk(source,' function opticalCatSize50(', ' function body(');
 let geom=chunk(source,' function pathPoint48(', ' function defenseBody(');
 const fmark=memoized?'function stagedFootRaw5(c,f){':'function stagedFoot48(c,f=Math.min(1,clock/1000)){';
 const smark=memoized?'function actorSizeRaw5(c,project){':'function actorSize48(c,project){';
 A.equal(geom.split(fmark).length,2);A.equal(geom.split(smark).length,2);
 geom=geom.replace(fmark,fmark+'calls.foot++;').replace(smark,smark+'calls.size++;');
 return new Function('KitchenRenderMemoV1','R',`
 let s,activeLayout,worlds,clock=0,page='workshop',room=0,sceneResultView='workshop',sceneTop=62,sceneBottom=612;
 let calls={foot:0,size:0};const clamp44=(n,a,b)=>Math.max(a,Math.min(b,n));
 const images={flight:{width:704},kitchenVisitors:{width:704},stoveVisitors:{width:704}};
 ${optics}
 ${geom}
 const begin=()=>{${memoized?'renderGeometryMemo5.begin();':''}},end=()=>{${memoized?'renderGeometryMemo5.end();':''}};
 return {
  state:(state,config)=>{s=state;activeLayout=R.mapLayout(s.map,s.layoutVersion||1);worlds=activeLayout.worlds;clock=config.clock;page=config.page;room=config.room;sceneResultView=config.sceneResultView||'workshop';sceneTop=config.top;sceneBottom=config.bottom;calls={foot:0,size:0};},
  begin,end,active:()=>${memoized?'renderGeometryMemo5.active()':'false'},
  foot:stagedFoot48,size:actorSize48,counts:()=>({...calls}),
  sorted:()=>s.cats.filter(c=>!c.delay&&c.hp>0).sort((a,b)=>{const p=stagedFoot48(a),q=stagedFoot48(b);return p.y-q.y||Math.abs(p.x-worlds[a.room].gate.x)-Math.abs(q.x-worlds[b.room].gate.x);})
 };
 `)(Memo,R);
}
const original=harness(input.old,false),candidate=harness(input.new,true);
const project=(z,zy,ox,oy)=>Object.assign(p=>({x:ox+p.x*z,y:oy+p.y*zy}),{z,zy,portrait49:zy>z*1.04});
const projections=[project(1.05,1.05,-3,-40),project(2.03,3.4,-20,-250)];
const cases=[];
function sample(h,state,f,proj,dead){
 h.begin();try{
  const active=h.sorted(),records=[];
  // Repeat actual shape consumers: sort, body and obstacle, visible/count,
  // contact-fraction and shot fallback. No host/rule callbacks in this scope.
  for(const c of active){
   const p=h.foot(c),q=h.foot(c,f),v=proj(p),size=h.size(c,proj);
   const vis=v.x>=10&&v.x<=350&&v.y>=72&&v.y<=606;
   const label=proj(h.foot(c)),labelSize=h.size(c,proj),obstacle=proj(h.foot(c)),obsSize=h.size(c,proj);
   const contact=proj(h.foot(c,.24));
   records.push({id:state.cats.indexOf(c),p,q,v,size,vis,label,labelSize,obstacle,obsSize,contact});
  }
  const fallback={foot:h.foot(dead,0),size:h.size(dead,proj)};
  return {records,fallback};
 }finally{h.end();}
}
for(let map=0;map<27;map++)for(const n of [1,6,12])for(const style of ['stationary','mixed']){
 const state=R.create(map,false,{wins:0,rounds:0});R.seat(state,map%4);state.workshop=true;
 const kinds=['蒸汽猫','穿堂猫','熄火猫','橘猫','长舌猫','灵巧猫'];
 state.cats=Array.from({length:n},(_,i)=>({room:style==='stationary'?map%4:(i+map)%4,kind:kinds[i%kinds.length],hp:28+i,
  walk:style==='mixed'&&i%3===0?2:0,walkTotal:3,treadChecked:i%2===0,treadHold:i%5===1?1:0,
  inside:style==='mixed'&&i%4===1,entryStep:style==='mixed'&&i%4===2?1:0,delay:style==='mixed'&&i%6===5?1:0,trailCaptain:i===2,follower:i===7}));
 const dead={...state.cats[0],hp:0,walk:0,inside:false,entryStep:0};
 for(const f of [0,.24,.4,.99])for(const proj of projections){
  const config={clock:f*1000,page:proj===projections[0]?'district':'workshop',room:map%4,top:62,bottom:612};
  original.state(state,config);candidate.state(state,config);
  const a=sample(original,state,Math.min(1,config.clock/1000),proj,dead),b=sample(candidate,state,Math.min(1,config.clock/1000),proj,dead);
  A.deepEqual(a,b);A(!candidate.active());const raw=original.counts(),cached=candidate.counts();
  A(cached.foot<=raw.foot&&cached.size<=raw.size);
  // Sequential post-rule callbacks outside paint cannot reuse stale actor.
  const c=state.cats[0],prev=c.inside;c.inside=!prev;
  const before=candidate.counts();A.deepEqual(candidate.foot(c,0),original.foot(c,0));A.deepEqual(candidate.foot(c,0),original.foot(c,0));A.equal(candidate.counts().foot-before.foot,2);c.inside=prev;
  cases.push({map,n,style,f,view:config.page,raw,cached});
 }
}
const sum=(key,field)=>cases.reduce((a,b)=>a+b[key][field],0);
const totals={cases:cases.length,rawFoot:sum('raw','foot'),memoFoot:sum('cached','foot'),rawSize:sum('raw','size'),memoSize:sum('cached','size')};
A(totals.memoFoot<totals.rawFoot&&totals.memoSize<totals.rawSize);
console.log(JSON.stringify({scope:'Exact original function-body equivalence + controlled repeated geometry calls, no browser/performance claim',totals,allNumericEqual:true,allOutsideFrameFresh:true},null,2));
