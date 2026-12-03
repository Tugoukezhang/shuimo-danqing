"""Exact Stage10 screen adapter; existing repair and production cue painters."""
from hashlib import sha256
BASE='75e192607a29e953570ecad333a9190b51198891e5beb634abe1eada147fc897'
def adapt_screen(old,source,expectedSHA=BASE):
    if sha256(old.encode()).hexdigest()!=expectedSHA:raise ValueError('guardian exact screen base mismatch')
    s=old
    def one(a,b):
        nonlocal s
        if s.count(a)!=1:raise ValueError('guardian screen anchor mismatch: '+a[:100])
        s=s.replace(a,b,1)
    one('const repairFeedback=KitchenRepairFeedback.create();','const repairFeedback=KitchenRepairFeedback.create();\n const guardianExtras=KitchenGuardianExtraView.create();')
    one('productionFlow.clear();','guardianExtras.clear();productionFlow.clear();')
    one('if(!R.invokeGuardian(s,i,kind))return false;',"""const guardianExtraReceipts=[];
  if(!R.invokeGuardian(s,i,kind,{guardianExtraMeta:d=>guardianExtraReceipts.push(d)}))return false;
  if(page==='workshop'||page==='district')guardianExtras.commit(guardianExtraReceipts,defenseClock.now(),(d,sites,now)=>{
   const w=worlds[d.targetRoom],src=worlds[d.sourceRoom],r=s.rooms[d.sourceRoom];
   if(!w||!src||!r)return;
   const origins=sites.flatMap(v=>Number.isInteger(r.floor[v.slot])?[{room:d.sourceRoom,slot:v.slot,point:src.cell(r.floor[v.slot])}]:[]);
   repairFeedback.receive(d,now,d.target==='door'?w.gate:w.chef,origins);
  });""")
    one('for(const detail of productionFlow.choices(roomId,focus,overview,defenseClock.now())){',
        'for(const detail of guardianExtras.choices(productionFlow.choices(roomId,focus,overview,defenseClock.now()),roomId,focus,overview,defenseClock.now())){')
    one("}else if(detail.kind==='receive')worldAnchor=activeLayout.nodes[7+roomId];",
        "}else if(detail.kind==='receive'||detail.kind==='pickle')worldAnchor=activeLayout.nodes[7+roomId];")
    return source+'\n'+s
