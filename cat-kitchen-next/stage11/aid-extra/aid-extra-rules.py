"""Exact locked independent manual trowel optional receipt adapter."""
from hashlib import sha256
BASE='8e91bde3ddbf76029493b14f2ae2b2e43501c01295b762400313e3a6fe25a941'
def adapt_rules(old,module_source,expectedSHA=BASE):
 if sha256(old.encode()).hexdigest()!=expectedSHA:raise ValueError('manual aid rules base mismatch')
 s=old
 def change(a,b):
  nonlocal s
  if s.count(a)!=1:raise ValueError('manual aid rules anchor '+a[:100])
  s=s.replace(a,b,1)
 change('function build(s,i,j,type){','function build(s,i,j,type,visual){')
 a=' if(i!==s.player&&r.door>0)r.door=Math.min(90,r.door+4*levels(r,\'trowel\'));'
 change(a,' const manualAid=visual?KitchenManualAidReceipt.begin(visual,s,i,j,item,price):null;\n'+a)
 change(' r.slots[j]=next;return true;\n}\nfunction combine(s,room,slot){',' r.slots[j]=next;KitchenManualAidReceipt.complete(manualAid,r.door);return true;\n}\nfunction combine(s,room,slot){')
 return module_source+'\n'+s
