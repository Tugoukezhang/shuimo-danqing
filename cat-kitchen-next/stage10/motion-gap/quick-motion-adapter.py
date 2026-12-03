"""Exact Stage9 quick-only ordinary attack sheet gate; no rules/assets/poses changed."""
from hashlib import sha256
BASE='3b47a2870a8de858092d2f02fe522ee06d57e7b4e13fa7f810c8d3b4024e22e0'
def adapt_screen(src,module_source):
 if sha256(src.encode()).hexdigest()!=BASE:raise ValueError('Unexpected Stage9 quick motion base')
 old="if(a.kind==='橘猫'&&motionSheetReady(images.catMotion41)&&(a.pose===1||a.pose===2)&&pose!==3&&age>=0&&age<480)motionCell(images.catMotion41,1,Math.min(3,Math.floor(age/120)),x,y,125);"
 new="if(KitchenQuickRaidMotion.ordinarySheet(a,pose,age)&&motionSheetReady(images.catMotion41))motionCell(images.catMotion41,1,Math.min(3,Math.floor(age/120)),x,y,125);"
 if src.count(old)!=1:raise ValueError('Quick ordinary motion gate anchor mismatch')
 return module_source+'\n'+src.replace(old,new,1)
