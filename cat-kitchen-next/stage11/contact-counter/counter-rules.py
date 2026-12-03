"""Exact Stage10 observation-only thimble at actual damage mutation."""
from hashlib import sha256
BASE='8e91bde3ddbf76029493b14f2ae2b2e43501c01295b762400313e3a6fe25a941'
def adapt_rules(old,source,expectedSHA=BASE):
    assert sha256(old.encode()).hexdigest()==expectedSHA
    a="if((pressure||slam)&&target==='door'&&levels(r,'thimble')&&c.hp>1){c.hp=Math.max(1,c.hp-4*levels(r,'thimble'));c.hitAt=s.t;}"
    b="if((pressure||slam)&&target==='door'&&levels(r,'thimble')&&c.hp>1){const counterBefore11=c.hp;c.hp=Math.max(1,c.hp-4*levels(r,'thimble'));c.hitAt=s.t;KitchenCounterReceipt11.emit(visual,s,c,r,counterBefore11,c.hp);}"
    assert old.count(a)==1
    return source+'\n'+old.replace(a,b,1)
