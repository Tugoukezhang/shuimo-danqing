"""Stage10 exact quick-night page ownership for existing audio stop contract.
No cue, rule, media, browser/native host or play timing change."""
import hashlib,json
BASE='3b47a2870a8de858092d2f02fe522ee06d57e7b4e13fa7f810c8d3b4024e22e0'
def adapt_screen(old,source):
    assert hashlib.sha256(old.encode()).hexdigest()==BASE
    m=json.loads(source)
    assert m=={"schema":1,"baseScreenSHA256":"3b47a2870a8de858092d2f02fe522ee06d57e7b4e13fa7f810c8d3b4024e22e0","before":"  if(page==='night')return 'night';\n  return null;\n }\n function snapshot","after":"  if(page==='night')return 'night';\n  if(page==='raid')return 'raid';\n  return null;\n }\n function snapshot"}
    assert old.count(m['before'])==1
    return old.replace(m['before'],m['after'],1)
