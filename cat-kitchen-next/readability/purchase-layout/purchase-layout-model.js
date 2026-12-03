// Browser model, not a gameplay-state write. Real Canvas font measurement and
// exact Rules quote values, with separately controlled display-level examples.
({oldRaw,geometrySource})=>{
 const R=Rules,Q=createCommerceHud(R),P=createPowerCatalog(R),L=KitchenPurchaseLayout,cp=x=>JSON.parse(JSON.stringify(x)),eq=(a,b)=>JSON.stringify(a)===JSON.stringify(b),assert=(x,why)=>{if(!x)throw Error(JSON.stringify(why))};
 const c=document.createElement('canvas').getContext('2d'),measure=(t,size,weight)=>{c.font=weight+' '+size+'px sans-serif';return c.measureText(String(t)).width;};
 const s=R.create(0,false,{wins:0,rounds:0});R.trailCalibrate(s,'standard',101);R.seat(s,0);const old=R.restore(oldRaw);assert(!Object.hasOwn(old,'freezeRuleVersion'),'real old marker');
 const poor=R.restore(cp(s));assert(R.build(poor,0,0,'spray'),'real spend');const states=[['new',s,1],['short',poor,1],['old',old,1]];
 let plans=0,maxHeight=0,minHit=Infinity,quoteCount=0,exactBuild=0;const widths=[158,183,186],heights=[50,64,72],types=Object.keys(R.devices),bad=[];
 function check(spec,w,h,tag){let p;for(const limit of [536,496]){p=L.plan(spec,w,h,measure,limit);plans++;maxHeight=Math.max(maxHeight,p.h);assert(p.h<=limit, {tag,mode:spec.mode,w,h,height:p.h,limit});
  const hits=[];for(const r of p.rows){if(r.kind==='text'){assert(measure(r.t,r.size,r.weight)<=r.w+.01,{tag,t:r.t,w:r.w,raw:measure(r.t,r.size,r.weight)});assert(r.x>=0&&r.x+r.w<=w&&r.y<=p.h,{tag,r});}
   else{assert(r.x>=0&&r.x+r.w<=w&&r.y>=0&&r.y+r.h<=p.h,{tag,r});const critical=r.kind==='card'||L.isCritical(r.key);assert(r.h>=(critical?h:p.secondaryH)&&r.w>=(critical?h:Math.min(p.secondaryH,64)),{tag,r});minHit=Math.min(minHit,r.h,r.w);hits.push(r);if(r.kind==='control')assert(measure(r.label,14,600)<=r.w-10+.01,{tag,label:r.label,w:r.w});else{for(const t of r.names)assert(measure(t,14,700)<=r.tw+.01,{tag,t,w:r.tw});for(const t of r.prices)assert(measure(t,13,700)<=r.tw+.01,{tag,t,w:r.tw});}}
  }
  for(let i=0;i<hits.length;i++)for(let j=i+1;j<hits.length;j++){const a=hits[i],b=hits[j];assert(!(Math.min(a.x+a.w,b.x+b.w)>Math.max(a.x,b.x)&&Math.min(a.y+a.h,b.y+b.h)>Math.max(a.y,b.y)),{tag,a,b});}}return p;
 }
 for(const [name,state,slot] of states){const before=cp(state);for(const type of types){const q=Q.quote(state,0,slot,type);assert(q&&q.type===type&&q.price===R.constructionCost(state.rooms[0],slot,type,1)&&q.shortfall===Math.max(0,q.price-q.wallet),'quote truth '+type);quoteCount++;
  const spec={mode:'quote',name:q.name,effect:q.effect,price:q.price,wallet:q.wallet,shortfall:q.shortfall,allowed:q.allowed,payLabel:Q.payLabel(q),forecast:P.visibleForecast(state.rooms[0],slot,type)};
  for(const w of widths)for(const h of heights)check(spec,w,h,name+'/'+type);
  // In an independent legal room try an actual first-level buy/refund round.
  const legal=R.restore(cp(state));if(q.allowed){assert(Q.confirmation(legal,{kind:'build',room:0,slot,quoteType:type},q),'quote confirmation');const b=legal.rooms[0].food;assert(R.build(legal,0,slot,type)&&legal.rooms[0].food===b-q.price,type);const refund=R.saleValue(legal,0,slot);if(refund!=null){const m=legal.rooms[0].food;assert(R.sell(legal,0,slot)&&legal.rooms[0].food===m+refund,type);}exactBuild++;}
  // Layout-only facility level variants: use actual effect and cost functions,
  // not a claimed purchased max-level save. No main state is ever mutated.
  if(name==='new')for(let level=1;level<=R.maxLevel(type);level++){
   const max=R.maxLevel(type),cap=level>=max,room=cp(state.rooms[0]);room.slots[slot]={type,level};const price=cap?null:R.constructionCost(room,slot,type,level+1),effect=R.calibratedEffectText(state,type,level,room),nextEffect=cap?'设施已满级':R.calibratedEffectText(state,type,level+1,room);
   const m={title:R.devices[type].name+' · '+level+'级',effect,cap,max,price,refund:Math.floor((price||1)/2),wallet:state.rooms[0].food,alive:true,pair:!cap,nextEffect,upgradeLabel:cap?'已满级':'升级 '+price+' · 缺 '+Math.max(0,price-state.rooms[0].food),upgradeDisabled:cap,saleLabel:'回收 +'+Math.floor((price||1)/2),refundNote:'按已知投入返还 '+Math.floor((price||1)/2)+' 食材',mod: ['spray','power'].includes(type)?{label:type==='spray'?'改装巡卫 18':'蓄灵线圈 16',disabled:false}:null};
   for(const mode of ['device','info','sell'])for(const w of widths)for(const h of heights)check({...m,mode},w,h,type+'/'+level);
  }
 }
 assert(eq(state,before),'read-only quote layout mutated state '+name);
 }
 for(const group of Object.keys(R.categories)){
  const list=types.filter(t=>R.categories[group].includes(t)),pages=Math.ceil(list.length/3);
  for(let page=0;page<pages;page++){
   const cards=list.slice(page*3,page*3+3).map(type=>{const price=R.constructionCost(s.rooms[0],1,type,1);return {type,name:R.devices[type].name,priceText:Q.cardPrice(price,s.rooms[0].food,s.rooms[0].hp),afford:true,recommended:type==='spray'};});
   for(const w of widths)for(const h of heights)check({mode:'list',title:'援建 · 空地8 · 预览',group,page,pages,count:list.length,cards,ally:true,wallet:s.rooms[0].food},w,h,group+'/'+page);
  }
 }
 for(const w of widths)for(const h of heights)check({mode:'groups',title:'援建 · 空地8 · 预览',group:'攻击',groups:Object.keys(R.categories)},w,h,'groups');
 const placement=new Function('R','s','room','worlds','sceneTop','sceneBottom','page','kind','height',geometrySource+'\nreturn s.rooms[room].floor.map((_,slot)=>sceneContextRect({kind,slot},height));');let side={left:0,right:0,below:0,above:0},placementCount=0;
 for(const version of [1,2])for(const H of [640,779.0769,1024,1280,2000])for(const [kind,h] of [['build',176],['device',166],['device',208],['info',166],['sell',166]])for(let map=0;map<27;map++){
  const state=R.create(map),worlds=R.mapLayout(map,version).worlds;for(let room=0;room<4;room++)for(const r of placement(R,state,room,worlds,62,H-28,'workshop',kind,h)){placementCount++;side[r.side|| (r.below?'below':'above')]++;}
 }
 return {facilityTypes:types.length,quoteCount,exactBuildAndRefundModel:exactBuild,plans,maxHeight,minHit,placementCount,side,oldMarkerAbsent:!Object.hasOwn(old,'freezeRuleVersion'),actualFontMeasurement:true,scope:'independent actual rule APIs and detached Canvas numeric measurement; max-level display conditions only; no main state injection'};
}
