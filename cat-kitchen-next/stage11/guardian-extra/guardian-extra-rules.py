"""Exact Stage10 rules adapter, only invokeGuardian four supplementary branches."""
from hashlib import sha256
BASE='8e91bde3ddbf76029493b14f2ae2b2e43501c01295b762400313e3a6fe25a941'
def adapt_rules(old,source,expectedSHA=BASE):
    if sha256(old.encode()).hexdigest()!=expectedSHA:raise ValueError('guardian exact rule base mismatch')
    start=old.index('function invokeGuardian(s,i,kind){');end=old.index('function aidTarget(',start);s=old[start:end]
    def one(a,b):
        nonlocal s
        if s.count(a)!=1:raise ValueError('guardian mutation anchor mismatch: '+a[:110])
        s=s.replace(a,b,1)
    one('function invokeGuardian(s,i,kind){','function invokeGuardian(s,i,kind,visual){')
    one("if(r.door>0)r.door=Math.min(90,r.door+Math.min(Math.max(0,healed-65),3*levels(r,'glaze')));",
        "if(r.door>0){const glazeBefore=r.door;r.door=Math.min(90,r.door+Math.min(Math.max(0,healed-65),3*levels(r,'glaze')));KitchenGuardianExtraReceipt.emit(visual,s.t,i,i,'door','glaze',r,glazeBefore,r.door,kind);}")
    one("if(ally)ally.hp=Math.min(65,ally.hp+4*levels(r,'bandage'));",
        "if(ally){const bandageBefore=ally.hp;ally.hp=Math.min(65,ally.hp+4*levels(r,'bandage'));KitchenGuardianExtraReceipt.emit(visual,s.t,i,s.rooms.indexOf(ally),'chef','bandage',r,bandageBefore,ally.hp,kind);}")
    one("if(kind==='heal'&&s.chapterRun?.perk===17){const ally=s.rooms[(i+1)%4];if(ally.hp)ally.hp=Math.min(65,ally.hp+6);}",
        "if(kind==='heal'&&s.chapterRun?.perk===17){const ally=s.rooms[(i+1)%4];if(ally.hp){const perk17Before=ally.hp;ally.hp=Math.min(65,ally.hp+6);KitchenGuardianExtraReceipt.emit(visual,s.t,i,(i+1)%4,'chef','perk17',r,perk17Before,ally.hp,kind);}}")
    one("s.rooms[i].food+=3*levels(s.rooms[i],'pickle');",
        "const guardianFoodBefore=s.rooms[i].food;s.rooms[i].food+=3*levels(s.rooms[i],'pickle');KitchenGuardianExtraReceipt.emit(visual,s.t,i,i,'food','pickle',r,guardianFoodBefore,s.rooms[i].food,kind);")
    return source+'\n'+old[:start]+s+old[end:]
