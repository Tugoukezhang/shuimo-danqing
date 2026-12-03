"""Only exact Stage9 installed upgrade preview disclosure (screen-only)."""
from hashlib import sha256
BASE='3b47a2870a8de858092d2f02fe522ee06d57e7b4e13fa7f810c8d3b4024e22e0'
def adapt_screen(old,module_source,expectedSHA=BASE):
 if sha256(old.encode()).hexdigest()!=expectedSHA:raise ValueError('unexpected locked upgrade preview base')
 src=old
 def change(a,b):
  nonlocal src
  if src.count(a)!=1:raise ValueError('upgrade preview anchor mismatch '+a[:120])
  src=src.replace(a,b,1)
 # Existing purchase-side specification: only actual next-level, exactly the
 # same installed object and current room, no made-up forecast on sale/cap.
 a="  if(mod){const spray=item.type==='spray',cost=spray?18:16,installed=spray?item.patrol:item.coil;spec.mod="
 change(a,"  if(kind==='device'||kind==='info')spec.upgradeForecast=KitchenUpgradeForecast.quote(powerCatalog,r,d.slot,item,max);\n"+a)
 # Existing plan's full-width measured text. Not a new panel or dialog, and
 # the existing layout still budgets actual safe-area control height.
 a="text('下一级 · '+spec.nextEffect,14,'#d7e7c4',500);text(spec.cap?'最高 '+spec.max+'级':'升级费用 '+spec.price+' 食材',14,'#e8d3a9',650);"
 change(a,"text('下一级 · '+spec.nextEffect,14,'#d7e7c4',500);if(spec.upgradeForecast){text(spec.upgradeForecast.flow,14,'#cce5e7',650);text(spec.upgradeForecast.ice,14,'#cce5e7',650);}text(spec.cap?'最高 '+spec.max+'级':'升级费用 '+spec.price+' 食材',14,'#e8d3a9',650);")
 a="text('最高 '+spec.max+'级 · 己粮 '+spec.wallet,14,'#e0d2b1',650);"
 change(a,a+"\n     if(spec.upgradeForecast){text(spec.upgradeForecast.flow,14,'#cce5e7',650);text(spec.upgradeForecast.ice,14,'#cce5e7',650);}")
 return module_source+'\n'+src
