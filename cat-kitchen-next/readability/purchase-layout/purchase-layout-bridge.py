"""Exact Stage8 screen-only side tray layout; preserves original placement
side candidate, existing transaction APIs and unexposed horizontal fallback."""
from hashlib import sha256
BASE='cac63b638232446a222f5ea40df67808646115359d0267b98820f961fe5ff03b'
def adapt_screen(old,module_source,expectedSHA=BASE):
 if sha256(old.encode()).hexdigest()!=expectedSHA:raise ValueError('unexpected locked purchase layout base')
 src=old
 def change(a,b):
  nonlocal src
  if src.count(a)!=1:raise ValueError('purchase layout anchor mismatch '+a[:100])
  src=src.replace(a,b,1)
 change('function sceneContextRect(d,h){','function sceneContextRect(d,h,purchaseMeasure=null){')
 change("  const best=candidates[0]||{x:7,y:top,w:346,h,pt,fixed:false,below:false};\n  return best;", """  let best=candidates[0]||{x:7,y:top,w:346,h,pt,fixed:false,below:false};
  // Keep the original real placement side. Re-evaluate only vertical positions
  // for the measured contents; never force an unexposed horizontal branch.
  if(purchaseMeasure&&best.side){const plan=purchaseMeasure(best.w),height=plan.h;
   if(height<=bottom-top){
    const ys=[pt.y-height/2,selected.y-height-8,selected.y+selected.h+8,top,bottom-height];
    for(const o of stable)ys.push(o.box.y-height-6,o.box.y+o.box.h+6);
    const prior=best;candidates.length=0;for(const y of ys)add(prior.x,y,prior.w,height,prior.side,false);
    candidates.sort((a,b)=>a.score-b.score);best=candidates[0]||prior;
    if(best.h===height){best.purchasePlan=plan;best.headerH=plan.headerH;}
   }
  }
  return best;""")
 change("  panel(x+6,y+6,w-12,31,'#435f47',7);\n  panel(x+12,y+36,w-24,1,'rgba(215,194,142,.5)',1);", "  const headerH=rect.headerH||31;panel(x+6,y+6,w-12,headerH,'#435f47',7);\n  panel(x+12,y+5+headerH,w-24,1,'rgba(215,194,142,.5)',1);")
 marker=' function drawCommercePreview(d,rect){'
 helper=r''' function purchaseSideSpec(d,r,item,wallet,pair,mod){
  if(!['build','device','info','sell'].includes(d.kind))return null;
  const kind=d.kind,ally=room!==s.player,title=(ally?'援建 · ':'')+(kind==='build'?'空地'+(d.slot+1)+' · 预览':R.devices[item.type].name+' · '+item.level+'级');
  if(kind==='build'){
   if(d.quoteType){const q=commerceHud.quote(s,d.room,d.slot,d.quoteType);if(!q)return null;return {mode:'quote',name:q.name,effect:q.effect,price:q.price,wallet:q.wallet,shortfall:q.shortfall,allowed:q.allowed,payLabel:commerceHud.payLabel(q),forecast:powerCatalog.visibleForecast(r,d.slot,d.quoteType)};}
   if(showGroups)return {mode:'groups',title,group:groupName,groups:groupNames};
   const list=Object.keys(R.devices).filter(k=>R.categories[groupName].includes(k)),pages=Math.ceil(list.length/3);shelf=Math.max(0,Math.min(shelf,pages-1));
   const cards=list.slice(shelf*3,shelf*3+3).map(type=>{const price=R.constructionCost(r,d.slot,type,1),afford=wallet>=price&&r.hp>0;return {type,name:R.devices[type].name,priceText:commerceHud.cardPrice(price,wallet,r.hp),afford,recommended:afford&&s.record.firstGuide==='build'&&firstBuildGuide.marker(s,room,d.slot)&&type==='spray'};});
   return {mode:'list',title,group:groupName,page:shelf,pages,count:list.length,cards,ally,wallet};
  }
  const cap=item.level>=R.maxLevel(item.type),max=R.maxLevel(item.type),price=cap?null:R.constructionCost(r,d.slot,item.type,item.level+1),refund=R.saleValue?.(s,room,d.slot),effect=ruleEffect47(item.type,item.level,r),alive=!!r.hp;
  const spec={mode:kind,title,effect,cap,max,price,refund,wallet,alive,pair,nextEffect:cap?'设施已满级':ruleEffect47(item.type,item.level+1,r),upgradeLabel:cap?'已满级':wallet<price?'升级 '+price+' · 缺 '+(price-wallet):'升级 '+price,upgradeDisabled:cap||wallet<price||!r.hp,saleLabel:refund==null?'无法回收':'回收 +'+refund,refundNote:refund==null?'此设施不可回收':refund===0?'无可返还投入 · 回收 0 食材':'按已知投入返还 '+refund+' 食材'};
  if(mod){const spray=item.type==='spray',cost=spray?18:16,installed=spray?item.patrol:item.coil;spec.mod={label:installed?(spray?'巡卫已装':'线圈已装'):(spray?'改装巡卫 ':'蓄灵线圈 ')+cost,disabled:!!installed||wallet<cost||!r.hp};}
  return spec;
 }
 function purchaseMeasureFor(d,r,item,wallet,pair,mod){
  const spec=purchaseSideSpec(d,r,item,wallet,pair,mod);if(!spec)return null;
  // H5 actual CSS width already includes true safe area. Native without a
  // DOM bounding box keeps the 50 logical fallback (no guessed device px).
  const cssWidth=typeof canvas.getBoundingClientRect==='function'?canvas.getBoundingClientRect().width:NaN,hitH=KitchenPurchaseLayout.touchHeight(cssWidth/360);
  return w=>{g.save();const measure=(t,size,weight)=>{g.font=weight+' '+size+'px sans-serif';return g.measureText(String(t)).width;};const plan=KitchenPurchaseLayout.plan(spec,w,hitH,measure,sceneBottom-sceneTop-14);g.restore();plan.spec=spec;return plan;};
 }
 function purchaseText(t,x,y,size,color,weight){g.save();g.textAlign='left';g.font=weight+' '+size+'px sans-serif';g.fillStyle=color;g.fillText(String(t),x,y);g.restore();}
 function drawPurchasePlan(rect,actions){
  for(const row of rect.purchasePlan.rows){const x=rect.x+row.x,y=rect.y+row.y;
   if(row.kind==='text'){purchaseText(row.t,x,y,row.size,row.color,row.weight);continue;}
   if(row.kind==='control'){trayControl(x,y,row.w,row.h,row.label,()=>actions(row.key),{primary:row.primary,disabled:row.disabled,quiet:row.quiet});continue;}
   // Whole card is one >= measured touch-height target, not the icon alone.
   panel(x+1,y+1,row.w-2,row.h-2,row.recommended?'#bed29d':'#dfd8b7',7);
   if(row.recommended){g.save();g.strokeStyle='#edd08a';g.lineWidth=1.5;g.strokeRect(x+2,y+2,row.w-4,row.h-4);g.restore();}
   deviceArt(row.type,x+3,y+6,31);
   const tx=rect.x+row.tx;let yy=y+18;
   for(const name of row.names){purchaseText(name,tx,yy,14,'#35523d',700);yy+=18;}
   if(row.recommended){purchaseText('门边首选',tx,yy,13,'#36553a',650);yy+=16;}
   for(const price of row.prices){purchaseText(price,tx,yy,13,row.afford?'#395744':'#794c36',700);yy+=17;}
   pressShade49(x,y,row.w,row.h,false);target(x,y,row.w,row.h,()=>actions('quote:'+row.type));
  }
 }
 function drawPurchaseSide(d,rect,r,item,wallet,pair,mod){
  const spec=rect.purchasePlan.spec,kind=d.kind,expectedGroup=groupName,expectedShelf=shelf,expectedGroups=showGroups,expectedLevel=item?.level;
  const current=()=>sceneDrawer===d&&d.kind===kind&&d.room===room&&groupName===expectedGroup&&shelf===expectedShelf&&showGroups===expectedGroups&&(kind==='build'?!d.quoteType&&!r.slots[d.slot]:r.slots[d.slot]===item&&item.level===expectedLevel);
  const act=(fn,note)=>sceneAction(kind,()=>{if(!current())return false;const ok=fn();if(ok){feedback=typeof note==='function'?note():note;sound('buy');}return ok;});
  drawPurchasePlan(rect,key=>{
   if(key==='close'){if(sceneDrawer===d)closeSceneDrawer();return;}if(!current())return;
   if(kind==='build'){
    if(key==='groups')showGroups=true;else if(key.startsWith('group:')){groupName=key.slice(6);showGroups=false;shelf=0;}else if(key==='prev')shelf=Math.max(0,shelf-1);else if(key==='next')shelf=Math.min(spec.pages-1,shelf+1);else if(key.startsWith('quote:')&&!r.slots[d.slot])d.quoteType=key.slice(6);return;
   }
   if(key==='info'){d.kind='info';return;}if(key==='sell'){d.kind='sell';return;}if(key==='cancel'){d.kind='device';return;}
   if(key==='confirmSell'){const refund=R.saleValue?.(s,room,d.slot);if(refund===spec.refund&&R.sell?.(s,room,d.slot)){feedback='已回收 '+refund+' 食材';sound('buy');closeSceneDrawer();}return;}
   if(key==='upgrade'){act(()=>R.build(s,room,d.slot,item.type),()=>powerCatalog.afterNote('已升级 '+R.devices[item.type].name,r,item.type));return;}
   if(key==='combine'){act(()=>R.combine(s,room,d.slot),'同级设施已合成');return;}
   if(key==='mod'){const spray=item.type==='spray';act(()=>spray?R.fitPatrol(s,room,d.slot):R.fitCoil(s,room,d.slot),spray?'巡卫已安装':'蓄灵线圈已安装');}
  });
 }
'''
 change(marker,helper+marker)
 change("  fitText(inner+2,y+25,'建造预览',w-89,13,'#fff0d1',700);\n  trayControl(x+w-81,y+4,76,36,'返回列表',()=>{if(sceneDrawer===d&&d.quoteType===type)d.quoteType=null;},{quiet:true});", "  if(!(rect.side&&rect.purchasePlan)){fitText(inner+2,y+25,'建造预览',w-89,13,'#fff0d1',700);\n  trayControl(x+w-81,y+4,76,36,'返回列表',()=>{if(sceneDrawer===d&&d.quoteType===type)d.quoteType=null;},{quiet:true});}")
 anchor="  if(rect.side){\n   fitText(inner+2,y+57,q.name,width-4,17,'#fff3d5',700);"
 change(anchor,"  if(rect.side&&rect.purchasePlan){drawPurchasePlan(rect,key=>{if(key==='buy')doBuy();else if(key==='backList'&&sceneDrawer===d&&d.quoteType===type)d.quoteType=null;});return;}\n"+anchor)
 change('  const rect=sceneContextRect(d,height),y=rect.y,end=y+rect.h;',"  const purchaseMeasure=purchaseMeasureFor(d,r,item,wallet,pair,mod);\n  const rect=sceneContextRect(d,height,purchaseMeasure),y=rect.y,end=y+rect.h;")
 anchor="  if(rect.side){\n   const label=room!==s.player?"
 change(anchor,"  if(rect.side){\n   if(rect.purchasePlan){drawPurchaseSide(d,rect,r,item,wallet,pair,mod);return;}\n   const label=room!==s.player?")
 return module_source+'\n'+src
