"""Exact 11gdrp -> 11gdrpm map status grouping; no rules/asset changes."""
import hashlib
BASE='07a6297da748ba5f3562d8a92b9f8c33879ba42d2ba1d733984e0ac2d8d4e29a'
FINAL='e965a63a06b7bbb24ba18e74399dc93b9e0e397160e610c15523d34dff8cb023'
EDITS=[
  [
    "function mapLabel44(x,y,w,h,name,status,protectedStatus=false){",
    "function mapStatusY44(y,b,t){return page==='district'&&mapViews.def.mode==='fit'&&y+5>=t+19&&y+20<=b?y+5:b-15;}\n function mapLabel44(x,y,w,h,name,status,protectedStatus=false){"
  ],
  [
    "panel(x2,b-15,w2,15,'rgba(35,56,42,.82)',3);fitText(x2+4,b-(protectedStatus?4:3),status,w2-8,protectedStatus?10:12,'#f1e3c3',650);",
    "const sy=mapStatusY44(y,b,t);panel(x2,sy,w2,15,'rgba(35,56,42,.82)',3);fitText(x2+4,sy+(protectedStatus?11:12),status,w2-8,protectedStatus?10:12,'#f1e3c3',650);"
  ],
  [
    "add([l+Math.max(0,(width-ww)/2),bot-15,ww,15],18,'mapStatus:'+i);",
    "add([l+Math.max(0,(width-ww)/2),mapStatusY44(a.y,bot,t),ww,15],18,'mapStatus:'+i);"
  ],
  [
    "if(b-t>=47)rows.push({id:'mapStatus',start:x2+4,end:x2+w2-4,y:b-15,old:status,font:'650 10px sans-serif'});",
    "const mapStatusRect=obstacles.find(o=>o.id==='mapStatus')?.rect;\n  if(b-t>=47&&mapStatusRect)rows.push({id:'mapStatus',start:mapStatusRect[0]+4,end:mapStatusRect[0]+mapStatusRect[2]-4,y:mapStatusRect[1],old:status,font:'650 10px sans-serif'});"
  ]
]
def sha(s):
    return hashlib.sha256(s.encode('utf-8')).hexdigest()
def adapt_screen(old):
    if sha(old)!=BASE:
        raise ValueError('Exact 11gdrp screen required')
    for prior,next in EDITS:
        if old.count(prior)!=1:
            raise ValueError('Map status anchor not unique')
        old=old.replace(prior,next,1)
    if sha(old)!=FINAL:
        raise ValueError('Unexpected map status screen')
    return old
