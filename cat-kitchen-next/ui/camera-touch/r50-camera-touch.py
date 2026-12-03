"""Original exact stage2 presentation-only local camera/touch adapter."""
import hashlib
BASE_SCREEN='864898d9a67344ad5076b1e00cccc057f96ee8ab43857efb9d82c8ac572d68d7'
def adapt_screen(base_screen:str,module_source:str)->str:
    if hashlib.sha256(base_screen.encode()).hexdigest()!=BASE_SCREEN:
        raise ValueError('Re-review exact stage2 camera adapter')
    def edit(old,new):
        nonlocal base_screen
        if base_screen.count(old)!=1:
            raise ValueError('Non-unique camera anchor: '+old[:100])
        base_screen=base_screen.replace(old,new,1)
    edit("sceneControl(241,4,53,45,'回房',()=>{closeSceneDrawer();go('workshop');},{quiet:true});",
         """sceneControl(241,4,53,45,'回己灶',()=>{
     const home=KitchenCameraTouch.returnHome(s,room,mapViews.def,R.trailTravelling(s));
     if(!home)return;
     closeSceneDrawer();room=home.room;
     if(home.resetFocus)mapViews.def={session:s};
     go('workshop');
    },{quiet:true});""")
    edit("const nav=buttons.splice(start);buttons.unshift(...nav);",
         "const nav=buttons.splice(start);buttons.unshift(...KitchenCameraTouch.railTargets(nav,203,y-2,354,bottom-1));")
    return module_source+"\n"+base_screen
