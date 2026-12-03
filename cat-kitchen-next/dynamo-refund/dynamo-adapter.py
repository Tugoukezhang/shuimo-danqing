"""Exact 11g-only dynamo extension. Qualifying freeze and refund formula unchanged."""
from hashlib import sha256
RULES='d7f890ec54368b5842496e54df6995101983599eb7b604c6edfd53269b076e6e'
SCREEN='684b3c0b84c198b360b16cb6572f65ed9cca680894e990b5705e0e633caad124'
def change(s,a,b):
    if s.count(a)!=1:raise ValueError('Dynamo adapter anchor: '+a[:100]+' '+str(s.count(a)))
    return s.replace(a,b,1)
def adapt_rules(s,source):
    if sha256(s.encode()).hexdigest()!=RULES:raise ValueError('11g rules required')
    s=change(s,'let gutterReceipt11=null;','let gutterReceipt11=null,dynamoReceipt11=null;')
    a="if(KitchenFreezeSealV1.qualifies({hp:c.hp,iceOnTarget:ice,totalIce:levels(r,'ice'),fullAtDispatch:freezeFullAtDispatchV1===null?null:freezeFullAtDispatchV1[c.room]}))r.food+=2*levels(r,'dynamo');"
    b="""if(KitchenFreezeSealV1.qualifies({hp:c.hp,iceOnTarget:ice,totalIce:levels(r,'ice'),fullAtDispatch:freezeFullAtDispatchV1===null?null:freezeFullAtDispatchV1[c.room]})){
  const before=r.food,refund=2*levels(r,'dynamo');r.food+=refund;
  if(refund>0&&typeof visual?.dynamoResultMeta==='function')dynamoReceipt11=KitchenDynamoReceipt.collect(s,r,c,before,refund,ice,freezeFullAtDispatchV1===null?null:freezeFullAtDispatchV1[c.room]);
 }"""
    s=change(s,a,b)
    s=change(s,'if(gutterReceipt11)KitchenGutterReceipt.dispatch(visual,gutterReceipt11,event);','if(gutterReceipt11)KitchenGutterReceipt.dispatch(visual,gutterReceipt11,event);if(dynamoReceipt11)KitchenDynamoReceipt.dispatch(visual,dynamoReceipt11,event);')
    return source+'\n'+s
def adapt_screen(s,source):
    if sha256(s.encode()).hexdigest()!=SCREEN:raise ValueError('11g screen required')
    s=change(s,'const gutterRefund11=KitchenGutterRefundView.create();','const gutterRefund11=KitchenGutterRefundView.create();\n   const dynamoRefund11=KitchenDynamoRefundView.create();')
    s=change(s,'gutterRefund11.clear();','gutterRefund11.clear();dynamoRefund11.clear();')
    s=change(s,'genShot.gutterResultMeta=(detail,event)=>gutterRefund11.receive(detail,event,flights,s.rooms[detail.room]);','genShot.gutterResultMeta=(detail,event)=>gutterRefund11.receive(detail,event,flights,s.rooms[detail.room]);\n  genShot.dynamoResultMeta=(detail,event)=>dynamoRefund11.receive(detail,event,flights,s.rooms[detail.room]);')
    s=change(s,'gutterRefund11.beginFrame(s.t);','gutterRefund11.beginFrame(s.t);dynamoRefund11.beginFrame(s.t);')
    s=change(s,'gutterRefund11.recordFlow(mark.x,mark.y,size);','gutterRefund11.recordFlow(mark.x,mark.y,size);dynamoRefund11.recordFlow(mark.x,mark.y,size);')
    a="""    g.fillStyle='#f5e5bd';g.textAlign='center';g.textBaseline='middle';g.fillText(cue.text,cx+cw/2,cy+ch/2);
   }
  }
  g.restore();
 }
 const labelSlot10=KitchenLabelSlot10.create();"""
    b="""    g.fillStyle='#f5e5bd';g.textAlign='center';g.textBaseline='middle';g.fillText(cue.text,cx+cw/2,cy+ch/2);
   }
   const dcue=dynamoRefund11.find(s.t,defenseClock.now(),room,r,obstacles,occupied,[x,y,right-x,bottom-y],t=>g.measureText(t).width,!!cue);
   if(dcue){
    const [cx,cy,cw,ch]=dcue.rect;panel(cx,cy,cw,ch,'#354d4b',3);
    g.fillStyle='#dbeee1';g.textAlign='center';g.textBaseline='middle';g.fillText(dcue.text,cx+cw/2,cy+ch/2);
   }
  }
  g.restore();
 }
 const labelSlot10=KitchenLabelSlot10.create();"""
    s=change(s,a,b)
    return source+'\n'+s
