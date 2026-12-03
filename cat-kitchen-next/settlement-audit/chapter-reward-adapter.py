"""Exact chapter completion card auto-reward acknowledgment; no reward mutation."""
import hashlib
BASE='0935799450215d18af70a21cfbf01096dd9f8e3791e998b81ddb97b1e895a8e7'
FINAL='5cf9895cf479d4d291103680ec608e6c7468f01111a631ebf8ffd377ae492916'
ANCHOR="  if(chapterResult)centerLabel(19,y+268,322,chapterResult.summary,14,won?'#53694c':'#914b35');"
REPLACEMENT="  if(chapterResult){\n   // Rules settles the chapter reward once, before the card is drawn.\n   // Confirm the actual credited point in the existing summary row; don't add a claim action.\n   const rewarded=won&&s.credited===true&&Number.isInteger(s.pantry?.points)&&s.pantry.points>0;\n   const line=rewarded?R.campaign[s.chapterRun.id].name+' · 研习点+1 已到账':chapterResult.summary;\n   centerLabel(19,y+268,322,line,14,won?'#53694c':'#914b35');\n  }"
def sha(s):return hashlib.sha256(s.encode('utf-8')).hexdigest()
def adapt_screen(old):
    if sha(old)!=BASE or old.count(ANCHOR)!=1:raise ValueError('Exact 11gdrpmfrwhetmtav required')
    out=old.replace(ANCHOR,REPLACEMENT,1)
    if sha(out)!=FINAL:raise ValueError('Unexpected chapter reward checkpoint')
    return out
