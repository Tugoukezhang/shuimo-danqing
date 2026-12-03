// Numeric real browser font/Rule API model; creates independent objects only,
// never writes the live game or save. Re-use Stage4's official forecast helper.
()=>{
 const R=Rules,C=createPowerCatalog(R),U=KitchenUpgradeForecast,L=KitchenPurchaseLayout,cp=x=>JSON.parse(JSON.stringify(x)),equal=(a,b)=>JSON.stringify(a)===JSON.stringify(b),assert=(x,why)=>{if(!x)throw Error(JSON.stringify(why))};
 const make=()=>{const s=R.create(0,false,{wins:0,rounds:0});R.seat(s,0);assert(R.finance(s,false),'finance');return s;},types=Object.keys(R.devices),relevant=['ice','power','bridge','crank','charcoal'];let mapped=0,nullForecast=0,nonNull=0,actualUpgrades=[],states=[],plans=0,maxHeight=0;
 for(const type of types){const s=make(),r=s.rooms[0];assert(R.build(s,0,1,type),type);const item=r.slots[1],max=R.maxLevel(type),before=JSON.stringify(s),q=U.quote(C,r,1,item,max),p=C.visibleForecast(r,1,type,2);assert(equal(q,p?{flow:p.flow,ice:p.ice}:null),type);assert(JSON.stringify(s)===before,'observed mutation');assert(U.quote(C,r,1,{...item},max)===null&&U.quote(C,r,1,item,item.level)===null,'stale/cap');mapped++;if(q)nonNull++;else nullForecast++;}
 // Legal installed upgrade cases, paired with actual Rules.energy after true
 // existing R.build. Unpowered, powered, and bridge adjacency are separate.
 for(const type of relevant)for(const connected of type==='ice'||type==='bridge'?[false,true]:[false]){
  const s=make(),r=s.rooms[0];if(connected)assert(R.build(s,0,0,'power'),'power');assert(R.build(s,0,1,type),type);
  const item=r.slots[1],price=R.constructionCost(r,1,type,2);while(r.food<price&&s.t<29&&s.status==='live')R.second(s);assert(r.food>=price,{'case':type,connected,food:r.food,price,t:s.t});
  const frozenBefore=JSON.stringify(s),q=C.visibleForecast(r,1,type,2),view=U.quote(C,r,1,item,R.maxLevel(type));assert(q&&equal(view,{flow:q.flow,ice:q.ice}),'same display');assert(JSON.stringify(s)===frozenBefore,'mutated');const before=R.energy(r),food=r.food;assert(R.build(s,0,1,type),'real upgrade');const after=R.energy(r);assert(equal(q.before,before)&&equal(q.after,after)&&r.food===food-price&&r.slots[1].level===2,{'case':type,connected,q,before,after});actualUpgrades.push({type,connected,t:s.t,price,before,after,view});
 }
 // All actual levels of only the affected facility types. High levels are
 // controlled layout-only state examples, not claimed purchased saves.
 const canvas=document.createElement('canvas').getContext('2d'),measure=(t,size,weight)=>{canvas.font=weight+' '+size+'px sans-serif';return canvas.measureText(String(t)).width;};
 for(const type of relevant){const s=make();for(let level=1;level<=R.maxLevel(type);level++){
  const r=cp(s.rooms[0]);r.slots[0]={type:'power',level:1};r.slots[1]={type,level};const item=r.slots[1],max=R.maxLevel(type),cap=level===max,price=cap?null:R.constructionCost(r,1,type,level+1),q=U.quote(C,r,1,item,max);assert((q===null)===cap,{type,level,q});
  const base={title:R.devices[type].name+' · '+level+'级',effect:R.calibratedEffectText(s,type,level,r),cap,max,price,refund:0,wallet:50,alive:true,pair:!cap,nextEffect:cap?'设施已满级':R.calibratedEffectText(s,type,level+1,r),upgradeLabel:cap?'已满级':'升级 '+price+' · 缺 '+Math.max(0,price-50),upgradeDisabled:cap||price>50,saleLabel:'回收 +0',refundNote:'无可返还投入 · 回收 0 食材',upgradeForecast:q,mod:type==='power'?{label:'蓄灵线圈 16',disabled:false}:null};
  for(const mode of ['device','info'])for(const w of [158,183,186])for(const h of [50,64,72])for(const limit of [496,536]){
   const p=L.plan({...base,mode},w,h,measure,limit);plans++;maxHeight=Math.max(maxHeight,p.h);assert(p.h<=limit,{type,level,mode,w,h,limit,height:p.h});
   for(const row of p.rows){if(row.kind==='text')assert(measure(row.t,row.size,row.weight)<=row.w+.01,{type,row});else assert(row.x>=0&&row.x+row.w<=w&&row.y+row.h<=p.h,{type,row});}
   if(q){assert(p.rows.some(row=>row.kind==='text'&&row.t===q.flow)&&p.rows.some(row=>row.kind==='text'&&row.t===q.ice),{type,level,mode,w,q,rows:p.rows});}
  }
 }}
 return {mappedFacilityIDs:mapped,nullForecast,nonNullForecast:nonNull,actualUpgrades,plans,maxHeight,actualFontMeasurement:true,scope:'68 actual first build model/quote mapping; real upgrade API on affected energy branches, controlled higher level layout variants only; no live save mutation'};
}
