"""Exact first-build wrong-slot hint only; no rules, save or target changes."""
import hashlib
BASE='05f17a818bc92123809320ea7d6a6d10a271c2f20977b9fab07d0aaafab3c9fc'
FINAL='509a77994caefbd8dca1b2def8911c66fa1786996666353d40ed87e1b2c2a2df'
ANCHOR="    const q=selected || opts.reduce((a,b)=>a.price<=b.price?a:b);\n"
REPLACEMENT="    const q=selected || opts.reduce((a,b)=>a.price<=b.price?a:b);\n    if(drawer?.kind==='build' && drawer.room===room && !selected){\n      const step=drawer.quoteType?'返回列表→关闭':'关闭';\n      const next=q.nearDoor?'点金边':'点金格';\n      return '2/3 '+step+'→'+next+(q.shortfall?' · 差'+q.shortfall+'粮':' · 喷'+q.price+'粮');\n    }\n"
def sha(s):return hashlib.sha256(s.encode('utf-8')).hexdigest()
def adapt_screen(old):
    if sha(old)!=BASE or old.count(ANCHOR)!=1:raise ValueError('Exact 11gdrpmfrwhetm required')
    out=old.replace(ANCHOR,REPLACEMENT,1)
    if sha(out)!=FINAL:raise ValueError('Unexpected tutorial checkpoint')
    return out
