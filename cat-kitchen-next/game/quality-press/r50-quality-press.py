"""Exact Stage3 new source adapters for independent presentation settings.
The host adapter is text-only and does not prefix/serialize existing media.
"""
import hashlib
SCREEN='2c0f778033857a213b95771c6015432c5458473b77d65f5dae780d8fe0bf6f8a'
HOST='b585f11cef74da3e4767d6585b75e080b21ab044b1d759c24c4efa1500cf92b6'
NATIVE='5c7c3a1a6a89bcd8fdcad10f367f4e7b7acbfe255d7c9a1c916e738bdacc699c'
def digest(s):return hashlib.sha256(s.encode()).hexdigest()
def edit(s,a,b):
    if s.count(a)!=1:raise ValueError('Non-unique quality/press anchor: '+a[:100])
    return s.replace(a,b,1)
def adapt_screen(s,module_source):
    if digest(s)!=SCREEN:raise ValueError('Wrong exact Stage3 screen')
    s=edit(s,"""  if(disabled||!gesture||gesture.page!==page||gesture.dragged)return false;
  const px=gesture.x,py=gesture.y-pageOffset;
  if(px<x||px>=x+w||py<y||py>=y+h)return false;""",
           """  if(!KitchenQualityPress.held({x,y,w,h},gesture,page,pageOffset,disabled,s,inputContextStage3))return false;""")
    s=edit(s,"""  if(sub)centerLabel(x,y+42,w,sub,12,'#e5ddb8');
  target(x,y,w,h,fn);""",
           """  if(sub)centerLabel(x,y+42,w,sub,12,'#e5ddb8');
  pressShade49(x,y,w,h);target(x,y,w,h,fn);""")
    s=edit(s,"centerLabel(x,y+63,w,label,14,'#fff3d8');target(x,y-4,w,h+4,fn);",
           "centerLabel(x,y+63,w,label,14,'#fff3d8');pressShade49(x,y-4,w,h+4);target(x,y-4,w,h+4,fn);")
    s=edit(s,"   target(x,y,w,h,()=>{s.record.outfit=i;});",
           "   pressShade49(x,y,w,h);target(x,y,w,h,()=>{s.record.outfit=i;});")
    # Three representative actionable cards; independently insert at the
    # last visual line, deliberately not touching their callback anchors.
    s=edit(s,"   if(a)panel(x+13,y+146,76,3,'#537b52',1);",
           "   if(a)panel(x+13,y+146,76,3,'#537b52',1);\n   pressShade49(x,y+70,102,84);")
    s=edit(s,"   fitText(163,y+h-15,status,174,13,open?'#fff6db':'#6e6356',700);",
           "   fitText(163,y+h-15,status,174,13,open?'#fff6db':'#6e6356',700);\n   pressShade49(10,y,340,h,!open);")
    s=edit(s,"  centerLabel(x+1,y+h-12,w-2,kind,13,selected?'#335b3c':'#514735');",
           "  centerLabel(x+1,y+h-12,w-2,kind,13,selected?'#335b3c':'#514735');\n  pressShade49(x,y,w,h);")
    s=edit(s,"  const muted=s.record.muted;\n  panel(276,9,72,40,'rgba(39,54,41,.80)',17);",
           """  if(env.quality&&typeof env.quality.get==='function'&&typeof env.quality.set==='function'){
   const mode=KitchenQualityPress.normalize(env.quality.get());
   panel(144,9,120,40,'rgba(39,54,41,.80)',17);
   centerLabel(144,25,120,mode==='low'?'低分辨画质':'清晰画质',13,'#fff0cf');
   centerLabel(144,40,120,env.quality.persisted?.()===false?'本次有效 · 规则不变':'点切换 · 规则不变',10,'#e8dcc0');
   pressShade49(141,3,126,50);target(141,3,126,50,()=>env.quality.set(mode==='low'?'high':'low'));
  }
  const muted=s.record.muted;
  panel(276,9,72,40,'rgba(39,54,41,.80)',17);""")
    return module_source+'\n'+s
def adapt_host(s,module_source):
    if digest(s)!=HOST:raise ValueError('Wrong exact Stage3 H5 host')
    # Module is already loaded from screen; host must not redeclare it.
    s=edit(s,"function resizeBoard(){const r=board.getBoundingClientRect(),d=Math.min(devicePixelRatio||1,3);board.width=Math.round(r.width*d);board.height=Math.round(r.height*d);}",
           """const qualityPreference4=KitchenQualityPress.preference(()=>localStorage.getItem(KitchenQualityPress.KEY),v=>localStorage.setItem(KitchenQualityPress.KEY,v));
function resizeBoard(){const r=board.getBoundingClientRect(),d=KitchenQualityPress.backingRatio(Math.min(devicePixelRatio||1,3),qualityPreference4.get());board.width=Math.round(r.width*d);board.height=Math.round(r.height*d);}
const quality4={get:qualityPreference4.get,persisted:qualityPreference4.persisted,set:v=>{const mode=qualityPreference4.set(v);resizeBoard();return mode;}};""")
    return edit(s,"const game=kitchenScreen(board,{images:assets,","const game=kitchenScreen(board,{images:assets,quality:quality4,")
def adapt_native(s,module_source):
    if digest(s)!=NATIVE:raise ValueError('Wrong exact Stage3 native host')
    s=edit(s,"c.width=w.windowWidth*w.pixelRatio;c.height=w.windowHeight*w.pixelRatio;",
           """const qualityPreference4=KitchenQualityPress.preference(()=>wx.getStorageSync(KitchenQualityPress.KEY),v=>wx.setStorageSync(KitchenQualityPress.KEY,v));
let backing4=KitchenQualityPress.backingRatio(w.pixelRatio,qualityPreference4.get());
c.width=w.windowWidth*backing4;c.height=w.windowHeight*backing4;""")
    s=edit(s,"const viewport={x:x*w.pixelRatio,y:y*w.pixelRatio,width:360*scale*w.pixelRatio,height:(safe.bottom-top)*w.pixelRatio};",
           """const viewport={x:x*backing4,y:y*backing4,width:360*scale*backing4,height:(safe.bottom-top)*backing4};
const quality4={get:qualityPreference4.get,persisted:qualityPreference4.persisted,set:v=>{
 const mode=qualityPreference4.set(v),d=KitchenQualityPress.backingRatio(w.pixelRatio,mode);
 if(d!==backing4){backing4=d;c.width=w.windowWidth*d;c.height=w.windowHeight*d;Object.assign(viewport,{x:x*d,y:y*d,width:360*scale*d,height:(safe.bottom-top)*d});}
 return mode;
}};""")
    s=edit(s,"const app=screen(c,{images,sound,stopAudio,viewport,","const app=screen(c,{images,sound,stopAudio,viewport,quality:quality4,")
    return module_source+'\n'+s
