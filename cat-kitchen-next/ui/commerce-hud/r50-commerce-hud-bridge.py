"""Exact locked R50 combat screen text adapter. No media or persisted entry."""
from hashlib import sha256
BASE_SHA='864898d9a67344ad5076b1e00cccc057f96ee8ab43857efb9d82c8ac572d68d7'
def adapt_screen(src,module_source):
    if sha256(src.encode()).hexdigest()!=BASE_SHA:raise ValueError('Expected exact recovered combat screen')
    def change(a,b,n=1):
        nonlocal src
        if src.count(a)!=n:raise ValueError('commerce/hud anchor mismatch: '+a[:70])
        src=src.replace(a,b)
    change("const g=canvas.getContext('2d'),images=env.images;",
           "const g=canvas.getContext('2d'),images=env.images;\n const commerceHud=createCommerceHud(R);")
    change("afford?(room!==s.player?'己粮 '+price:price+' 食材'):!r.hp?'房间失守':firstBuildGuide.shortageBadge(s,room,d.slot,type)||'差 '+Math.max(0,price-wallet)",
           "commerceHud.cardPrice(price,wallet,r.hp)",2)
    change("width-51,12,'#fff1d1',700)", "width-51,13,'#fff1d1',700)")
    change("yy+15,'首选',29,10,'#36553a',700)", "yy+15,'首选',29,13,'#36553a',700)")
    change("pressShade49(inner,yy,width,42,!afford);if(afford)target(inner,yy,width,42,()=>{",
           "pressShade49(inner,yy,width,42,false);target(inner,yy,width,42,()=>{")
    change("pressShade49(x,yy,108,84,!afford);if(afford)target(x,yy,108,84,()=>{",
           "pressShade49(x,yy,108,84,false);target(x,yy,108,84,()=>{")
    change("if(firstBuildGuide.build(s,room,d.slot,type)){feedback=R.devices[type].name+' 已建造';sound('buy');closeSceneDrawer();}",
           "d.quoteType=type;",2)
    change("rec?'#bed29d':afford?'#dfd8b7':'#687264'","rec?'#bed29d':'#dfd8b7'")
    change("width-(rec?78:44),14,afford?'#35523d':'#e7e0c9'","width-(rec?78:44),14,'#35523d'")
    change("rec?'#d4b66c':afford?'#b5b184':'#687261'","rec?'#d4b66c':'#b5b184'")
    change("rec?'#d5e4b5':afford?'#f5e8ca':'#d5cfba'","rec?'#d5e4b5':'#f5e8ca'")
    change("afford?'#e3ddbf':'#c8beab'","'#e3ddbf'")
    change("afford?'#4c6b4a':'#936d54'","afford?'#4c6b4a':'#78513d'")
    change("brief[type]||ruleEffect47(type,1,r).split(/[，。 ·（]/)[0],11","brief[type]||'查看用途',13")
    change("'空地 '+(d.slot+1)+' · 建造设施'","'空地 '+(d.slot+1)+' · 选设施预览'")
    change("kind==='build'?'空地 '+(d.slot+1)+' · 建造':title","kind==='build'?'空地'+(d.slot+1)+' · 预览':title")
    # One existing drawer, no new modal, no transaction until explicit confirm.
    # Both side and bottom use their exact existing context rect; no camera change.
    marker=' function drawSceneDrawer(){'
    preview=""" function drawCommercePreview(d,rect){
  const q=commerceHud.quote(s,d.room,d.slot,d.quoteType);
  if(!q){d.quoteType=null;return;}
  const {x,y,w}=rect,inner=x+7,width=w-14,type=d.quoteType;
  fitText(inner+2,y+25,'建造预览',w-89,13,'#fff0d1',700);
  trayControl(x+w-81,y+4,76,36,'返回列表',()=>{if(sceneDrawer===d&&d.quoteType===type)d.quoteType=null;},{quiet:true});
  const doBuy=()=>{
   if(sceneDrawer!==d||room!==d.room||!commerceHud.confirmation(s,d,q))return;
   if(firstBuildGuide.build(s,room,d.slot,type)){feedback=q.name+' 已建造';sound('buy');closeSceneDrawer();}
  };
  if(rect.side){
   fitText(inner+2,y+57,q.name,width-4,17,'#fff3d5',700);
   wrapText(inner+2,y+80,q.effect,width-4,13,'#e9f0d5',16,4);
   fitText(inner+2,y+149,'价格 '+q.price+' 食材',width-4,15,'#fff1c9',700);
   fitText(inner+2,y+169,'己粮 '+q.wallet+(q.shortfall?' · 缺'+q.shortfall:''),width-4,13,q.shortfall?'#ffd0ae':'#e7efcf',700);
   trayControl(inner,y+184,width,50,commerceHud.payLabel(q),doBuy,{primary:true,disabled:!q.allowed});
  }else{
   fitText(inner+2,y+56,q.name,width-4,17,'#fff3d5',700);
   wrapText(inner+2,y+76,q.effect,width-4,13,'#e9f0d5',16,2);
   fitText(inner+2,y+111,'价格 '+q.price+' 食材 · 己粮 '+q.wallet+(q.shortfall?' · 缺'+q.shortfall:''),width-4,15,q.shortfall?'#ffd0ae':'#fff1c9',700);
   trayControl(inner,y+118,width,50,commerceHud.payLabel(q),doBuy,{primary:true,disabled:!q.allowed});
  }
 }
"""
    change(marker,preview+marker)
    change("  contextFrame(rect);\n  const title=", "  contextFrame(rect);\n  if(kind==='build'&&d.quoteType){drawCommercePreview(d,rect);return;}\n  const title=")
    # HUD status layouts strictly inside original sceneTop; target boundaries
    # do not overlap each other and maps/camera remain unchanged.
    marker=' function sceneHeader(title,subtitle,overview=false,lobby=false){'
    helper=""" function hudStatusCommerce(x,y,w,h,icon,value,ratio,warning,fn){
  if(warning){g.save();g.strokeStyle='#e9b18c';g.lineWidth=1.3;g.strokeRect(x+1,y+2,w-2,h-4);g.restore();}
  hudIcon(icon,x+1,y+(h<30?3:5),17);
  fitText(x+19,y+(h<30?18:21),value,w-20,15,warning?'#ffd0ae':'#fff4dc',700);
  if(ratio!==null){panel(x+18,y+h-6,w-21,3,'#152c22',1);if(ratio>0)panel(x+18,y+h-6,(w-21)*Math.max(0,Math.min(1,ratio)),3,warning?'#e3a17c':'#a5c78c',1);}
  if(fn)target(x,y,w,h,fn);
 }
"""
    change(marker,helper+marker)
    old="""    const r=s.rooms[room],wallet=s.rooms[s.player].food,left=Math.max(0,120-s.t);
    fitText(8,18,title,94,15,'#fff4da',700);hudIcon(0,104,3,20);fitText(127,18,left+'秒',44,12,'#fff4da',650);hudIcon(3,175,3,20);fitText(197,18,String(wallet),39,12,'#fff4da',650);target(173,0,65,25,()=>openSceneDrawer('finance'));
    hudIcon(2,8,25,23);fitText(33,43,r.door+'/90',68,13,'#fff4da',650);target(6,24,101,28,()=>openSceneDrawer('door'));
    hudIcon(1,113,25,23);fitText(137,43,r.hp+'/65',65,13,'#fff4da',650);target(111,24,100,28,()=>openSceneDrawer('chef'));
    sceneControl(241,4,53,45,'回房',()=>{closeSceneDrawer();go('workshop');},{quiet:true});sceneControl(299,4,53,45,'暂停',()=>{closeSceneDrawer();scenePaused=true;},{quiet:true});"""
    new="""    const left=Math.max(0,120-s.t),v=commerceHud.statuses(s,room);
    fitText(8,18,title,94,15,'#fff4da',700);hudIcon(0,104,3,18);fitText(124,18,left+'秒',48,15,'#fff4da',700);
    hudStatusCommerce(6,22,81,32,2,v.door,v.doorRatio,v.doorDanger,()=>openSceneDrawer('door'));
    hudStatusCommerce(89,22,82,32,1,v.hp,v.hpRatio,v.hpDanger,()=>openSceneDrawer('chef'));
    hudStatusCommerce(173,0,65,26,3,v.wallet,null,false,null);
    hudStatusCommerce(173,27,65,27,4,v.power,null,v.powerDanger,null);
    target(173,0,65,54,()=>openSceneDrawer('finance'));
    sceneControl(241,2,53,50,'回房',()=>{closeSceneDrawer();go('workshop');},{quiet:true});sceneControl(299,2,53,50,'暂停',()=>{closeSceneDrawer();scenePaused=true;},{quiet:true});"""
    change(old,new)
    change("fitText(9,30,difficultyLabel47(s),78,10,'#b8cca7',500);",
           "fitText(9,30,difficultyLabel47(s),132,13,'#d2e4bf',600);")
    change("centerLabel(x+2,48,48,label,12,'#fff4dc');target(x,0,53,62,fn);",
           "centerLabel(x+2,48,48,label,13,'#fff4dc');target(x,0,53,62,fn);")
    old="""  const stats=[[7,3,String(wallet),'finance',null],[61,4,supply.made+'/'+supply.need,'finance',null],[118,2,r.door+'/90','door',r.door/90],[184,1,r.hp+'/65','chef',r.hp/65]];
  for(const [x,icon,value,kind,ratio] of stats){
   hudIcon(icon,x,35,19);const w=ratio===null?32:43;fitText(x+20,50,value,w,13,ratio!==null&&ratio<.30?'#f1a990':'#fff4dc',700);
   if(ratio!==null){panel(x+18,55,w+2,2,'#152c22',1);if(ratio>0)panel(x+18,55,(w+2)*ratio,2,ratio<.30?'#d88c6a':'#a5c78c',1);}
   target(x,33,ratio===null?55:64,29,()=>openSceneDrawer(kind));
  }"""
    new="""  const v=commerceHud.statuses(s,room);
  hudStatusCommerce(3,30,55,32,3,v.wallet,null,false,()=>openSceneDrawer('finance'));
  hudStatusCommerce(59,30,59,32,4,v.power,null,v.powerDanger,()=>openSceneDrawer('finance'));
  hudStatusCommerce(119,30,63,32,2,v.door,v.doorRatio,v.doorDanger,()=>openSceneDrawer('door'));
  hudStatusCommerce(183,30,64,32,1,v.hp,v.hpRatio,v.hpDanger,()=>openSceneDrawer('chef'));"""
    change(old,new)
    return module_source+'\n'+src
