"""Exact salvage-map text contract link, not a change to label layout.
Stage8 protection's inline status fallback reserves its old 10px font.
Keep that measured contract only when a room has committed protection."""
import hashlib,json
BASE='d9c775b12b4e57b3de5ffa2b40abc6f16f33ad0fc03cd94c57d466060054e87a'
EXPECTED={
 'schema':1,'baseScreenSHA256':BASE,
 'functionBefore':'function mapLabel44(x,y,w,h,name,status){',
 'functionAfter':'function mapLabel44(x,y,w,h,name,status,protectedStatus=false){',
 'fontBefore':"fitText(x2+4,b-3,status,w2-8,12,'#f1e3c3',650);",
 'fontAfter':"fitText(x2+4,b-(protectedStatus?4:3),status,w2-8,protectedStatus?10:12,'#f1e3c3',650);",
 'districtBefore':"mapLabel44(x,y,w,h,(i===s.player&&!travelling?'我 · ':'')+roomName(i),vacant?(abandoned?'已弃灶 · 不可回返':'备用空灶 · 粮'+r.food):'门'+r.door+' 厨'+r.hp+' 猫'+cats.length);",
 'districtAfter':"mapLabel44(x,y,w,h,(i===s.player&&!travelling?'我 · ':'')+roomName(i),vacant?(abandoned?'已弃灶 · 不可回返':'备用空灶 · 粮'+r.food):'门'+r.door+' 厨'+r.hp+' 猫'+cats.length,!travelling&&KitchenProtectionState.read(s,r,R.trailRoomActive(s,i),R.levels).length>0);"
}
def adapt_screen(old,source,expectedSHA):
    assert expectedSHA==BASE and hashlib.sha256(old.encode()).hexdigest()==BASE, 'exact Stage9 salvage source only'
    p=json.loads(source);assert p==EXPECTED, 'exact source contract'
    for key in ('function','font','district'):
        a,b=p[key+'Before'],p[key+'After'];assert old.count(a)==1, key
        old=old.replace(a,b,1)
    return old
