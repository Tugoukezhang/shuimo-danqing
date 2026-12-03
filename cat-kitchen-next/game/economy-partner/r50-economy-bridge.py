"""Exact Stage3 screen-only adapter. No rule or host changes."""
import hashlib
SCREEN='2c0f778033857a213b95771c6015432c5458473b77d65f5dae780d8fe0bf6f8a'
def adapt_screen(src,module_source):
 if hashlib.sha256(src.encode()).hexdigest()!=SCREEN:raise ValueError('Unexpected exact Stage3 screen')
 def change(a,b):
  nonlocal src
  if src.count(a)!=1:raise ValueError('Economy/partner anchor not unique: '+a[:100])
  src=src.replace(a,b,1)
 change("fitText(65,y+38+dg*.58,R.dailyPerks[id][1],276,13,'#5f614e',550);",
        "fitText(65,y+38+dg*.58,KitchenEconomyPartner.dailyText(id,R.dailyPerks[id][1]),276,13,'#5f614e',550);")
 change("const ready=R.guardianReady(s,room,which),why=ready?'1灵':which==='heal'&&r.hp>=65?'满血':which==='mend'&&r.door>=90?'门满':which==='mend'&&!r.door?'门破':!s.guardian.charges?'无灵':'未就绪';",
        "const ready=R.guardianReady(s,room,which),why=ready?KitchenEconomyPartner.readyCost(s,which):which==='heal'&&r.hp>=65?'满血':which==='mend'&&r.door>=90?'门满':which==='mend'&&!r.door?'门破':!s.guardian.charges?KitchenEconomyPartner.noChargeReason(s,which):'未就绪';")
 change("fitText(17,y+80,s.debt?'当前借用 '+s.debt+' 食材':'可借用 30 食材，用于购买与援建',326,13,'#e0d2b1',500);",
        "fitText(17,y+80,KitchenEconomyPartner.financeText(s.debt,wallet),326,13,'#e0d2b1',500);")
 change("realtimePick?realNightNotes46[skill[1]]:'留意喷水预告，选择技能或躲藏。'",
        "realtimePick?realNightNotes46[skill[1]]:KitchenEconomyPartner.quickNote(kind)")
 change("realtimePick?'带回'+(nightTierChoice47==='advanced'?'两':'一')+'份点心，回到出口才算胜利':'十二步内取得三份点心'",
        "realtimePick?'带回'+(nightTierChoice47==='advanced'?'两':'一')+'份点心，回到出口才算胜利':KitchenEconomyPartner.partnerPicker(s.record.raidPartner)")
 change("imminent?'下一步喷水！可躲藏或侧跳':'水压蓄积 · '+until+' 步后喷水'",
        "imminent?KitchenEconomyPartner.imminentSpray(a):'水压蓄积 · '+until+' 步后喷水'")
 change("a.cooldown?'技能冷却 '+a.cooldown:(quickNightLabels46",
        "a.cooldown?'技能冷却 '+a.cooldown+'步':(quickNightLabels46")
 change("if(a.partner)button(12,591,336,43,a.partnerUsed?'搭档已行动':'呼叫搭档 · '+a.partner+'（每局一次）',()=>act('partner'),false,a.partnerUsed||(a.partner==='拆闩'?!a.door:a.hp>=5));",
        "const partner=KitchenEconomyPartner.partnerQuote(a);if(partner)button(12,591,336,43,partner.label,()=>act('partner'),false,!partner.allowed);")
 return module_source+'\n'+src
