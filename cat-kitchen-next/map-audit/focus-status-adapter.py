"""11gdrpm -> 11gdrpmf: one shared focus-only plaque anchor change."""
import hashlib
BASE='e965a63a06b7bbb24ba18e74399dc93b9e0e397160e610c15523d34dff8cb023'
FINAL='b0064dc86ec53b50a5264ff61399884912573a7aa0c2fa374081fdc609d37f00'
ANCHOR="function mapStatusY44(y,b,t){return page==='district'&&mapViews.def.mode==='fit'&&y+5>=t+19&&y+20<=b?y+5:b-15;}"
REPLACEMENT="function mapStatusY44(y,b,t){if(page==='district'&&mapViews.def.mode==='focus'){const sy=Math.max(y+5,t+19);return sy+15<=b?sy:b-15;}return page==='district'&&mapViews.def.mode==='fit'&&y+5>=t+19&&y+20<=b?y+5:b-15;}"
def sha(s):return hashlib.sha256(s.encode('utf-8')).hexdigest()
def adapt_screen(old):
    if sha(old)!=BASE or old.count(ANCHOR)!=1:
        raise ValueError('Exact 11gdrpm screen required')
    result=old.replace(ANCHOR,REPLACEMENT,1)
    if sha(result)!=FINAL:raise ValueError('Unexpected focus screen')
    return result
