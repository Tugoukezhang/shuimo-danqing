"""Exact Stage11-only gutter refund extension; no product mutation beyond the optional observation/presentation."""
from hashlib import sha256
RULES='a80d659fcb334201634d6e3d0002ce22520469ca1ee176c0efdb56320209dea4'
SCREEN='c56e68fbf4edc4afbd7aa18d6272116426d7aa68fdfe4fa8ba10b41759e4e205'
def change(s,a,b):
    if s.count(a)!=1:raise ValueError('Gutter adapter anchor: '+a[:90]+' '+str(s.count(a)))
    return s.replace(a,b,1)
def adapt_rules(s,source):
    if sha256(s.encode()).hexdigest()!=RULES:raise ValueError('Stage11 rules required')
    a="if(miss&&waterLevels)r.food+=2*levels(r,'gutter')+(s.chapterRun?.perk===23&&c.room===s.player?3:0);"
    b="""let gutterReceipt11=null;
 if(miss&&waterLevels){
  const before=r.food,refund=2*levels(r,'gutter'),bonus=s.chapterRun?.perk===23&&c.room===s.player?3:0;
  r.food+=refund+bonus;
  if(refund>0&&typeof visual?.gutterResultMeta==='function')gutterReceipt11=KitchenGutterReceipt.collect(s,r,c,before,refund,bonus);
 }"""
    s=change(s,a,b)
    s=change(''+s,'visual(event);if(shotProbeV1)shotProbeV1.event=event;', 'visual(event);if(shotProbeV1)shotProbeV1.event=event;if(gutterReceipt11)KitchenGutterReceipt.dispatch(visual,gutterReceipt11,event);')
    return source+'\n'+s
def adapt_screen(s,source):
    if sha256(s.encode()).hexdigest()!=SCREEN:raise ValueError('Stage11 screen required')
    s=change(s,'const productionFlow=KitchenProductionPresentation.create();','const productionFlow=KitchenProductionPresentation.create();\n   const gutterRefund11=KitchenGutterRefundView.create();')
    s=change(s,'guardianExtras.clear();productionFlow.clear();','guardianExtras.clear();productionFlow.clear();gutterRefund11.clear();')
    s=change(s,'genShot.productionResultMeta=detail=>productionFlow.receive(detail,defenseClock.now());','genShot.productionResultMeta=detail=>productionFlow.receive(detail,defenseClock.now());\n  genShot.gutterResultMeta=(detail,event)=>gutterRefund11.receive(detail,event,flights,s.rooms[detail.room]);')
    s=change(s,'guardianExtras.beginFrame(defenseClock.now());','guardianExtras.beginFrame(defenseClock.now());gutterRefund11.beginFrame(s.t);')
    s=change(s,'used.push(mark);productionFlowMark(detail.kind,mark.x,mark.y,size,detail.age,!!detail.shortage);','used.push(mark);gutterRefund11.recordFlow(mark.x,mark.y,size);productionFlowMark(detail.kind,mark.x,mark.y,size,detail.age,!!detail.shortage);')
    a="  }\n  g.restore();\n }\n const labelSlot10=KitchenLabelSlot10.create();"
    b="""  }
  if(page==='workshop'&&!sceneDrawer&&!scenePaused){
   const r=s.rooms[room],w=worlds[room],a=project(w),b=project({x:w.x+w.w,y:w.y+w.h});
   const x=Math.max(4,a.x+4),y=Math.max(sceneTop+3,a.y+4),right=Math.min(356,b.x-4),bottom=Math.min(sceneBottom-3,b.y-4);
   g.font='600 12px sans-serif';
   const cue=gutterRefund11.find(s.t,defenseClock.now(),room,r,obstacles,occupied,[x,y,right-x,bottom-y],t=>g.measureText(t).width);
   if(cue){
    const [cx,cy,cw,ch]=cue.rect;panel(cx,cy,cw,ch,'#3d5143',3);
    g.fillStyle='#f5e5bd';g.textAlign='center';g.textBaseline='middle';g.fillText(cue.text,cx+cw/2,cy+ch/2);
   }
  }
  g.restore();
 }
 const labelSlot10=KitchenLabelSlot10.create();"""
    s=change(s,a,b)
    return source+'\n'+s
