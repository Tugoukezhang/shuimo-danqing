// Presentation-only side-drawer reflow. Receives actual Rules/commerce quote
// values; no purchases, balance, state or pointer handling here. Every text
// line is measured at its final full font, never compressed to fit a cap.
const KitchenPurchaseLayout=(()=>{
 'use strict';
 const GAP=5,BASE=50;
 function touchHeight(cssScale){return Math.max(BASE,Math.min(72,Number.isFinite(cssScale)&&cssScale>0?Math.ceil(44/cssScale):BASE));}
 function wrap(text,width,measure){
  const tokens=String(text).match(/\d+(?:[.,/]\d+)*%?|[A-Za-z][A-Za-z0-9_-]*|[\s\S]/gu)||[];
  const lines=[];let line='';
  for(const token of tokens){if(line&&measure(line+token)>width){lines.push(line.trimEnd());line=token.trimStart();}else line+=token;}
  if(line)lines.push(line.trimEnd());return lines.length?lines:[''];
 }
 const isCritical=key=>['buy','upgrade','confirmSell','cancel','close','backList'].includes(key);
 function buildPlan(spec,w,hitH,measure,secondaryH){
  const inner=7,width=w-14,rows=[];let y=8,headerH=0;
  const lineHeight=size=>size+5;
  function text(t,size=14,color='#e9f0d5',weight=600,x=inner+2,available=width-4){
   const m=v=>measure(v,size,weight),lines=wrap(t,available,m),lh=lineHeight(size);for(const line of lines){rows.push({kind:'text',t:line,x,y:y+size,w:available,size,color,weight});y+=lh;}y+=3;
  }
  function ctl(key,label,disabled=false,primary=false,quiet=false){return {key,label,disabled,primary,quiet};}
  function controls(...items){
   const half=Math.floor((width-GAP)/2),critical=items.some(q=>isCritical(q.key)),rowH=critical?hitH:secondaryH,minWidth=critical?hitH:Math.min(rowH,64),fit=items.length===2&&half>=minWidth&&items.every(q=>measure(q.label,14,600)<=half-10);
   if(fit){items.forEach((q,i)=>rows.push({kind:'control',...q,x:inner+i*(half+GAP),y,w:half,h:rowH}));y+=rowH+GAP;}
   else for(const q of items){const h=isCritical(q.key)?hitH:secondaryH;rows.push({kind:'control',...q,x:inner,y,w:width,h});y+=h+GAP;}
  }
  function header(title,backLabel,backKey){
   const bw=Math.max(hitH,52,Math.min(width-56,Math.ceil(measure(backLabel,14,600)+14),backLabel==='返回列表'?84:58));
   const tw=width-bw-GAP-2,lines=wrap(title,tw,v=>measure(v,14,700));
   const rh=Math.max(hitH,lines.length*19+8);
   lines.forEach((t,i)=>rows.push({kind:'text',t,x:inner+1,y:y+16+i*19,w:tw,size:14,weight:700,color:'#fff0d1'}));
   rows.push({kind:'control',...ctl(backKey,backLabel,false,false,true),x:inner+width-bw,y,w:bw,h:hitH});
   headerH=rh+4;y+=rh+9;
  }
  if(spec.mode==='quote'){
   header('建造预览','返回列表','backList');text(spec.name,16,'#fff3d5',700);text(spec.effect,14,'#e9f0d5',500);
   if(spec.forecast){text(spec.forecast.flow,14,'#cce5e7',650);text(spec.forecast.ice,14,'#cce5e7',650);}
   text('价格 '+spec.price+' 食材',15,'#fff1c9',700);text('己粮 '+spec.wallet+(spec.shortfall?' · 缺'+spec.shortfall:''),14,spec.shortfall?'#ffd0ae':'#e7efcf',700);
   controls(ctl('buy',spec.payLabel,!spec.allowed,true));
  }else{
   header(spec.title,'关闭','close');
   if(spec.mode==='groups'){
    for(let i=0;i<spec.groups.length;i+=2){const a=spec.groups[i],b=spec.groups[i+1];const c=[ctl('group:'+a,a,false,a===spec.group)];if(b)c.push(ctl('group:'+b,b,false,b===spec.group));controls(...c);}
   }else if(spec.mode==='list'){
    if(spec.ally)text('己粮 '+spec.wallet,14,'#e7efcf',650);
    controls(ctl('groups','分类 · '+spec.group,false,false,true));controls(ctl('prev','上一页',spec.page===0,false,true),ctl('next','下一页',spec.page>=spec.pages-1,false,true));
    text((spec.page+1)+' / '+spec.pages+' · '+spec.count+'种设施',13,'#e0d2b1',600);
    for(const q of spec.cards){
     const tx=inner+37,tw=width-41,names=wrap(q.name,tw,v=>measure(v,14,700)),prices=wrap(q.priceText,tw,v=>measure(v,13,700));
     const h=Math.max(hitH,8+names.length*18+prices.length*17+(q.recommended?16:0));
     rows.push({kind:'card',...q,x:inner,y,w:width,h,tx,tw,names,prices});y+=h+GAP;
    }
   }else{
    text(spec.effect,14,'#f7e9c8',500);
    if(spec.mode==='sell'){
     text(spec.refundNote,14,'#f4cd9f',650);controls(ctl('confirmSell','确认回收',spec.refund===null||spec.refund===undefined,true),ctl('cancel','取消'));
    }else if(spec.mode==='info'){
     text('下一级 · '+spec.nextEffect,14,'#d7e7c4',500);text(spec.cap?'最高 '+spec.max+'级':'升级费用 '+spec.price+' 食材',14,'#e8d3a9',650);controls(ctl('cancel','返回',false,false,true));
    }else{
     text('最高 '+spec.max+'级 · 己粮 '+spec.wallet,14,'#e0d2b1',650);
     controls(ctl('upgrade',spec.upgradeLabel,spec.upgradeDisabled,true));controls(ctl('info','效果详情'),ctl('sell',spec.saleLabel,spec.refund===null||spec.refund===undefined));
     const extras=[];if(spec.pair)extras.push(ctl('combine','同级合成',!spec.alive));if(spec.mod)extras.push(ctl('mod',spec.mod.label,spec.mod.disabled));if(extras.length)controls(...extras);
    }
   }
  }
  return {w,h:y+3,headerH,rows,hitH,secondaryH};
 }
 // A taller live HUD or unusually small safe area may reduce usable height.
 // Keep primary/payment/navigation-cancel rectangles and text at full size;
 // use a compact secondary row only when the measured full plan cannot fit.
 function plan(spec,w,hitH,measure,limit=536){let p;for(const secondaryH of new Set([hitH,Math.min(hitH,64),50])){p=buildPlan(spec,w,hitH,measure,secondaryH);if(p.h<=limit)return p;}return p;}
 return Object.freeze({touchHeight,wrap,plan,isCritical});
})();
if(typeof module==='object'&&module.exports)module.exports=KitchenPurchaseLayout;
