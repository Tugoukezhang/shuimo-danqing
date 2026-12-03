"""Exact independent screen link. No rules, actor/depth, asset or host changes."""
def adapt_screen(base_screen,module_source):
    def one(old,new):
        nonlocal base_screen
        if base_screen.count(old)!=1:raise ValueError('map-night-exit anchor mismatch: '+old[:160])
        base_screen=base_screen.replace(old,new,1)
    one('function focusView44(kind,top,bottom,anchor=mapAnchor(kind)){',
        "function exitMapBottom(kind,bottom){return kind==='night'&&s.night?KitchenNightExit.mapBottom(s.night,R.nightQuota(s.night),bottom):bottom;}\n function focusView44(kind,top,bottom,anchor=mapAnchor(kind)){\n  bottom=exitMapBottom(kind,bottom);")
    one("function overviewCamera(top=sceneTop,bottom=sceneBottom,kind='def'){", "function overviewCamera(top=sceneTop,bottom=sceneBottom,kind='def'){\n  const rawBottom=bottom;bottom=exitMapBottom(kind,bottom);")
    one('if(view.layout!==activeLayout||!view.z||Math.abs((view.height||0)-h)>30)focusView44(kind,top,bottom);',
        'if(view.layout!==activeLayout||!view.z||Math.abs((view.height||0)-h)>30)focusView44(kind,top,rawBottom);')
    one('low=Math.min(360/(fit.r-fit.l),(bottom-top)/(fit.b-fit.t));','low=Math.min(360/(fit.r-fit.l),(exitMapBottom(kind,bottom)-top)/(fit.b-fit.t));')
    one("centerOverview('night',{x:(position.x+exit.x)/2,y:(position.y+exit.y)/2});n.event=n.food>=quota?", "centerOverview('night',{x:(position.x+exit.x)/2,y:(position.y+exit.y)/2});KitchenNightExit.reveal(mapViews[viewKey('night')],n,quota);n.event=n.food>=quota?")
    return module_source+'\n'+base_screen
