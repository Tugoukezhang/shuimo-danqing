"""Independent exact Stage6 screen adapter. No source/art persistence."""
from hashlib import sha256
BASE='1518d9c41f9eac01e6410f8005646763339bb8b3855efa4bd4eb5b903c5b9fea'
def adapt_screen(base_screen,module_source):
    if sha256(base_screen.encode()).hexdigest()!=BASE:raise ValueError('Expected exact Stage6 screen')
    a="  if(preview||!motionSheetReady(im)||!walking&&!stirring){chefArt(pose,x-size/2,foot-size*.93,size,preview);return;}"
    b="""  if(preview||!motionSheetReady(im)||!walking&&!stirring){
   KitchenChefFeet.paint(g,images,pose,x,foot,size,preview,face,(px,py,side)=>chefArt(pose,px,py,side,preview));return;
  }"""
    if base_screen.count(a)!=1:raise ValueError('Static chefMotion fallback anchor changed')
    return module_source+"\n"+base_screen.replace(a,b,1)
