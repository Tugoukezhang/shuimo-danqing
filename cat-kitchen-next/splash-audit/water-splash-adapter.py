"""Exact single direct nonlethal water splash contact anchor only."""
import hashlib
BASE='5a1ef5889b596694bb11f08f57d6afd6031d1e0e4abc5c23ffd5dc283d8a9a50'
FINAL='0935799450215d18af70a21cfbf01096dd9f8e3791e998b81ddb97b1e895a8e7'
ANCHOR="   if(t<=1)projectile(start.x+(b.x-start.x)*t,start.y+(b.y-start.y)*t,b.x-start.x,b.y-start.y,f.ice,scale);\n   else if(shotContact.effect(f))spriteFX(f.ice&&f.frozen&&!f.miss?1:0,b.x,b.y,Math.min(54,34*scale)*(f.miss?.62:1),(elapsed-f.duration)/560);"
REPLACEMENT="   if(t<=1)projectile(start.x+(b.x-start.x)*t,start.y+(b.y-start.y)*t,b.x-start.x,b.y-start.y,f.ice,scale);\n   else if(shotContact.effect(f)){\n    let impact=b;\n    // A direct ordinary water contact is a spatial splash, not a status\n    // attached to later recoil. Keep the first rendered contact in world\n    // coordinates so the remaining authored drift and camera still work.\n    if(!f.ice&&!f.miss&&f.actualSource===true&&f.receipt.actualFireSlots?.length===1&&f.receipt.committedProjectileDamage>0&&f.receipt.passiveDamage===0&&!f.receipt.shotKilled&&!f.receipt.revived){\n     if(!f.waterImpactWorld){\n      const origin=project({x:0,y:0}),unit=project({x:1,y:1}),sx=unit.x-origin.x,sy=unit.y-origin.y;\n      if(Number.isFinite(sx)&&sx>0&&Number.isFinite(sy)&&sy>0){\n       const x=(b.x-origin.x)/sx,y=(b.y-origin.y)/sy;if(Number.isFinite(x)&&Number.isFinite(y))f.waterImpactWorld={x,y};\n      }\n     }\n     if(f.waterImpactWorld)impact=project(f.waterImpactWorld);\n    }\n    spriteFX(f.ice&&f.frozen&&!f.miss?1:0,impact.x,impact.y,Math.min(54,34*scale)*(f.miss?.62:1),(elapsed-f.duration)/560);\n   }"
def sha(s):return hashlib.sha256(s.encode('utf-8')).hexdigest()
def adapt_screen(old):
    if sha(old)!=BASE or old.count(ANCHOR)!=1:raise ValueError('Exact 11gdrpmfrwhetmta required')
    out=old.replace(ANCHOR,REPLACEMENT,1)
    if sha(out)!=FINAL:raise ValueError('Unexpected water splash checkpoint')
    return out
