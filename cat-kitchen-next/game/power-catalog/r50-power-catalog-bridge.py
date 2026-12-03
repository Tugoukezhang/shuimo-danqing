"""Exact Stage3 screen view-only adapter; no full entry or media writes."""
from hashlib import sha256
BASE_SHA='2c0f778033857a213b95771c6015432c5458473b77d65f5dae780d8fe0bf6f8a'
def adapt_screen(src,module_source):
    if sha256(src.encode()).hexdigest()!=BASE_SHA:raise ValueError('Expected exact Stage3 screen')
    def change(a,b,n=1):
        nonlocal src
        if src.count(a)!=n:raise ValueError('power/catalog anchor mismatch: '+a[:80])
        src=src.replace(a,b)
    change('const commerceHud=createCommerceHud(R);','const commerceHud=createCommerceHud(R);\n const powerCatalog=createPowerCatalog(R);')
    # Existing commerce stage, no new dialog or changed hit rectangles.
    change("const {x,y,w}=rect,inner=x+7,width=w-14,type=d.quoteType;",
           "const {x,y,w}=rect,inner=x+7,width=w-14,type=d.quoteType,pf=powerCatalog.visibleForecast(s.rooms[d.room],d.slot,type);")
    change("if(firstBuildGuide.build(s,room,d.slot,type)){feedback=q.name+' 已建造';",
           "if(firstBuildGuide.build(s,room,d.slot,type)){feedback=powerCatalog.afterNote(q.name+' 已建造',s.rooms[room],type);")
    change("""   wrapText(inner+2,y+80,q.effect,width-4,13,'#e9f0d5',16,4);
   fitText(inner+2,y+149,'价格 '+q.price+' 食材',width-4,15,'#fff1c9',700);
   fitText(inner+2,y+169,'己粮 '+q.wallet+(q.shortfall?' · 缺'+q.shortfall:''),width-4,13,q.shortfall?'#ffd0ae':'#e7efcf',700);""",
           """   wrapText(inner+2,y+(pf?76:80),q.effect,width-4,13,'#e9f0d5',16,pf?3:4);
   if(pf){
    fitText(inner+2,y+126,pf.flow,width-4,13,'#cce5e7',650);
    fitText(inner+2,y+143,pf.ice,width-4,13,'#cce5e7',650);
   }
   fitText(inner+2,y+(pf?160:149),'价格 '+q.price+' 食材',width-4,15,'#fff1c9',700);
   fitText(inner+2,y+(pf?176:169),'己粮 '+q.wallet+(q.shortfall?' · 缺'+q.shortfall:''),width-4,13,q.shortfall?'#ffd0ae':'#e7efcf',700);""")
    change("   fitText(inner+2,y+56,q.name,width-4,17,'#fff3d5',700);",
           """   fitText(inner+2,y+56,q.name,pf?125:width-4,17,'#fff3d5',700);
   if(pf)fitText(inner+129,y+56,pf.flow+' · '+pf.ice,width-131,13,'#cce5e7',650);""")
    # After a successful committed upgrade, recalculate from the actual room.
    change("const ok=fn();if(ok){feedback=note;sound('buy');}return ok;});",
           "const ok=fn();if(ok){feedback=typeof note==='function'?note():note;sound('buy');}return ok;});")
    change("()=>act(()=>R.build(s,room,d.slot,item.type),'已升级 '+R.devices[item.type].name)",
           "()=>act(()=>R.build(s,room,d.slot,item.type),()=>powerCatalog.afterNote('已升级 '+R.devices[item.type].name,r,item.type))")
    change("if(ok){feedback='已升级 '+R.devices[item.type].name;sound('buy');}return ok;",
           "if(ok){feedback=powerCatalog.afterNote('已升级 '+R.devices[item.type].name,r,item.type);sound('buy');}return ok;")
    # Existing fixed finance panel: use existing two text rows, preserve borrow
    # and confirm target. Explicit powered total is not a promise of hit/freeze.
    change("""   hudIcon(5,194,y+43,27);fitText(226,y+60,'供电 '+supply.made+'/'+supply.need,116,14,'#dce6cb',600);
   fitText(17,y+80,s.debt?'当前借用 '+s.debt+' 食材':'可借用 30 食材，用于购买与援建',326,13,'#e0d2b1',500);""",
           """   hudIcon(5,194,y+44,21);fitText(218,y+60,'供/需 '+supply.made+'/'+supply.need,124,14,supply.need>supply.made?'#ffd0ae':'#dce6cb',700);
   fitText(17,y+80,s.debt?'已借 '+s.debt+' 食材':'可借30粮 · 购买/援建',181,13,'#e0d2b1',500);
   fitText(218,y+80,'有效冰喷 '+supply.ice+'级',124,13,supply.ice<supply.need?'#ffd0ae':'#dce6cb',650);""")
    # Catalog is informational; no arbitrary unlock introduced. Preserve true
    # view context after an existing page-return routine resets its counters.
    change("types.length+' 种设施 · '+selectedGroup","types.length+' 种设施 · 无需解锁 · '+selectedGroup")
    change("bookHeader46(d.name,'设施图鉴 · 每级基础费用',()=>go('book'));",
           "bookHeader46(d.name,'无需解锁 · 每级基础费用',()=>go('book'));")
    change("button(12,575,146,46,'返回',()=>go(guideOnly?'book':'live'));",
           """button(12,575,146,46,'返回',()=>{
   if(!guideOnly){go('live');return;}
   const savedView=powerCatalog.bookContext({selectedGroup,devicePage,catPage,bookCats});
   go('book');({selectedGroup,devicePage,catPage,bookCats}=savedView);
  });""")
    # Existing book route primary taps fit within original header/footer:
    # same cards and layout; avoid shrinking text/targets.
    change("hallAction46(10,10,63,43,'返回',back,false);","hallAction46(10,8,63,50,'返回',back,false);")
    change("bookTab46(10,77,109,43,'设施'","bookTab46(10,77,109,50,'设施'")
    change("bookTab46(125,77,109,43,'来猫'","bookTab46(125,77,109,50,'来猫'")
    change("bookTab46(240,77,109,43,'守护灵'","bookTab46(240,77,109,50,'守护灵'")
    change("hallAction46(10,H-105,167,42,'筛选 · '","hallAction46(10,H-110,167,50,'筛选 · '")
    change("hallAction46(183,H-105,167,42,'页目录'","hallAction46(183,H-110,167,50,'页目录'")
    change("hallAction46(10,H-58,93,44,'上一页'","hallAction46(10,H-56,93,50,'上一页'")
    change("hallAction46(257,H-58,93,44,'下一页'","hallAction46(257,H-56,93,50,'下一页'")
    return module_source+'\n'+src
