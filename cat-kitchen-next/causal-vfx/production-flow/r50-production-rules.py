"""Strict Stage7 source adapter. Only optional post-commit receipts added."""
import hashlib
BASE='7537a8f6e987cffa7710d91b419e00c2a67ee67d83ffef019a06b5672eff7de9'
def adapt_rules(old,source,expectedSHA=BASE):
    assert hashlib.sha256(old.encode()).hexdigest()==expectedSHA
    s=old
    def once(a,b):
        nonlocal s
        assert s.count(a)==1,(a,s.count(a))
        s=s.replace(a,b,1)
    once("function second(s,visual){\n", "function second(s,visual){\n const productionObserved=typeof visual?.productionResultMeta==='function';\n")
    once("if(r.emberUntil>0&&s.t===r.emberUntil+1)r.food+=4*levels(r,'ladle');",
         "if(r.emberUntil>0&&s.t===r.emberUntil+1){const before=r.food;r.food+=4*levels(r,'ladle');if(productionObserved)KitchenProductionReceipt.credit(visual,s.t,i,'ladle',before,r.food,KitchenProductionReceipt.slots(r,'ladle'));}")
    once("if(!(s.t<=r.emberUntil))r.food+=r.stove*2;else r.food+=2*levels(r,'ember');",
         "if(!(s.t<=r.emberUntil)){const before=r.food;r.food+=r.stove*2;if(productionObserved)KitchenProductionReceipt.credit(visual,s.t,i,'stove',before,r.food);}else{const before=r.food;r.food+=2*levels(r,'ember');if(productionObserved)KitchenProductionReceipt.credit(visual,s.t,i,'ember',before,r.food,KitchenProductionReceipt.slots(r,'ember'));}")
    once("if(s.t%7===0)r.food+=3*pairedLevels(r,'apiary','garden');",
         "if(s.t%7===0){const before=r.food;r.food+=3*pairedLevels(r,'apiary','garden');if(productionObserved)KitchenProductionReceipt.credit(visual,s.t,i,'apiary',before,r.food,KitchenProductionReceipt.paired(r,'apiary','garden'));}")
    once("if(s.cats.some(c=>c.room===i&&c.hp>0)){r.food+=r.reserve||0;r.reserve=0;}",
         "if(s.cats.some(c=>c.room===i&&c.hp>0)){const before=r.food;r.food+=r.reserve||0;r.reserve=0;if(productionObserved)KitchenProductionReceipt.credit(visual,s.t,i,'reserve',before,r.food,KitchenProductionReceipt.slots(r,'flask'));}")
    once("if(r.aisle&&Math.floor(s.map/9)===1&&s.t%15===0&&levels(r,'garden'))r.food+=3;",
         "if(r.aisle&&Math.floor(s.map/9)===1&&s.t%15===0&&levels(r,'garden')){const before=r.food;r.food+=3;if(productionObserved)KitchenProductionReceipt.credit(visual,s.t,i,'greenhouse',before,r.food,KitchenProductionReceipt.slots(r,'garden'));}")
    once("r.food+=crop;if(s.chapterRun&&i===s.player)s.chapterRun.harvest+=crop;",
         "const before=r.food;r.food+=crop;if(s.chapterRun&&i===s.player)s.chapterRun.harvest+=crop;if(productionObserved)KitchenProductionReceipt.credit(visual,s.t,i,'garden',before,r.food,KitchenProductionReceipt.slots(r,'garden'));")
    # Intentionally leave the cart door mutation suffix byte-identical.
    once("if(amount){r.food-=amount;s.rooms[dst].food+=amount+levels(r,'basket');",
         "if(amount){const before=r.food,recipientBefore=s.rooms[dst].food;r.food-=amount;s.rooms[dst].food+=amount+levels(r,'basket');if(productionObserved)KitchenProductionReceipt.emit(visual,{t:s.t,kind:'relay',room:i,target:dst,amount:before-r.food,before,after:r.food,recipientBefore,recipientAfter:s.rooms[dst].food,bonus:s.rooms[dst].food-recipientBefore-amount,slots:KitchenProductionReceipt.slots(r,'relay')});")
    once("const allocated=trailVolley(s);",
         "const allocated=trailVolley(s);\n const productionPower=productionObserved&&allocated?s.rooms.map(r=>energy(r)):null;")
    once("const ice=coldShell||resistant&&!levels(r,'power')?0:allocated?(volley?.ice||0):energy(r).ice;",
         "const ice=coldShell||resistant&&!levels(r,'power')?0:allocated?(volley?.ice||0):energy(r).ice;\n const productionIceSupply=productionObserved?(productionPower?productionPower[c.room]:energy(r)):null;")
    # Read exact values only after the actual shot mutation (including dodge,
    # protection and freeze). Aggregate legacy has no physical slot identity.
    once("if(shotProbeV1){shotProbeV1.afterVolley=c.hp;shotProbeV1.stunAfterVolley=c.stun||0;}",
         """if(shotProbeV1){shotProbeV1.afterVolley=c.hp;shotProbeV1.stunAfterVolley=c.stun||0;}
 if(productionIceSupply?.need>0&&(ice>0||productionIceSupply.ice<productionIceSupply.need))KitchenProductionReceipt.emit(visual,{t:s.t,kind:'power',room:c.room,mode:allocated?'allocated':'aggregate',supply:productionIceSupply.made,demand:productionIceSupply.need,available:productionIceSupply.ice,levels:ice,slots:allocated?fireSlots.filter(j=>r.slots[j]?.type==='ice'):null,miss:!!miss,frozen:!!(!miss&&!protectedNow&&ice&&s.t%4===0&&c.hp>0),blockedBy:coldShell?'coldShell':resistant&&!levels(r,'power')?'resistant':null});""")
    return source+'\n'+s
