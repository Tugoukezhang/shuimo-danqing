"""Explicit disjoint merge of the two verified finance presentation edits.
Only the existing left text is shared. Keep all other independent edits and both
new functions; no economy, energy, touch, layout or rules are changed.
"""
import hashlib
import runpy
from pathlib import Path
def sha(s):return hashlib.sha256(s.encode()).hexdigest()
def once(s,a,b):
 if s.count(a)!=1:raise ValueError("Shared finance text not unique")
 return s.replace(a,b,1)
def adapt_economy(old,source):
 p=Path(__file__).resolve().parent.parent/"economy-partner/r50-economy-bridge.py"
 if hashlib.sha256(p.read_bytes()).hexdigest()!="0b0a76921040a68c6370a39ace35e8fe898cfb5b1c040542cfd5113c332179e3":
  raise ValueError("Independent economy adapter changed")
 result=runpy.run_path(str(p))["adapt_screen"](old,source)
 return once(result,
  "fitText(17,y+80,KitchenEconomyPartner.financeText(s.debt,wallet),326,13,'#e0d2b1',500);",
  "fitText(17,y+80,s.debt?'当前借用 '+s.debt+' 食材':'可借用 30 食材，用于购买与援建',326,13,'#e0d2b1',500);")
def adapt_link(screen,source,expected_sha):
 if sha(screen)!=expected_sha:raise ValueError("Combined finance base changed")
 return source+"\n"+once(screen,
  "fitText(17,y+80,s.debt?'已借 '+s.debt+' 食材':'可借30粮 · 购买/援建',181,13,'#e0d2b1',500);",
  "fitText(17,y+80,KitchenFinanceLink.compact(s.debt,wallet),181,13,'#e0d2b1',500);")
