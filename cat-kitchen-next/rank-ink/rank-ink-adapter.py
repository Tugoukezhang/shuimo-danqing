"""11gd exact screen-only enemy rank/count plaque typography; no layout changes."""
from hashlib import sha256
BASE='b775cc1ce576b3567c6bba7a2ecade2329ed928fd59eca3d28f5e82be0272035'
def adapt_screen(s,source):
    if sha256(s.encode()).hexdigest()!=BASE:raise ValueError('Exact 11gd screen required')
    def change(a,b):
        nonlocal s
        if s.count(a)!=1:raise ValueError('Rank ink anchor: '+a)
        s=s.replace(a,b,1)
    change("panel(x,y,w,14,label.captain?'#9d5330':'#304738',3);","panel(x,y,w,14,label.captain?'#70452f':'#304738',3);")
    change("centerLabel(x,y+11,w,text,10,'#fff4d8');","KitchenRankInk.paint(g,x,y,w,text,()=>centerLabel(x,y+11,w,text,10,'#fff4d8'));")
    return source+'\n'+s
