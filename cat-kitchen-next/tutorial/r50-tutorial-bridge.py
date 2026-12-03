"""Exact-anchor R50 adapter, source text only. Does not write a game build/art.
Call adapt_screen on matching R50 source, and prepend tutorial-guide.js to the
same script context before kitchenScreen. compose_entry is in-memory test
composition of the existing read-only H5 play.html; callers must not write it.
"""
from pathlib import Path
import hashlib

SCREEN_SHA='e3c99183b6fd6ec7b10d72ccedab94d2af8b753f13d1fce7d60c4912355dd7f7'
RULES_SHA='6d8fdd2cbc9d9b25bb2496e10ae575e3ed9600f7a313de6b975abe6cf8b0926b'
ENTRY_SHA='0d5f92738c093e71f282369e6325266796ea01b5f1d0e175ae1df840ab51d722'
def sha(v):
    return hashlib.sha256(v if isinstance(v,bytes) else v.encode()).hexdigest()

def adapt_screen(src):
    if sha(src)!=SCREEN_SHA: raise ValueError('R50 screen hash mismatch')
    def change(a,b,n=1):
        nonlocal src
        if src.count(a)!=n: raise ValueError('R50 tutorial anchor mismatch: '+a[:50])
        src=src.replace(a,b)
    change("const saved=env.load();","const saved=env.load();const firstBuildGuide=createFirstBuildGuide(R);")
    change("function closeSceneDrawer(){sceneDrawer=null;","function closeSceneDrawer(){firstBuildGuide.close(s,sceneDrawer);sceneDrawer=null;")
    change("guide==='edge'?'2/3 点亮金边空格建造':'3/3 选择设施，消耗食材建造'","firstBuildGuide.hint(s,room,sceneDrawer)||'2/3 返回己灶建喷水器'")
    change("const guide=s.record.firstGuide==='edge'&&room===s.player&&R.nearDoor(r,j)&&!item;","const guide=!sceneDrawer&&firstBuildGuide.marker(s,room,j);")
    change("if(s.record.firstGuide==='edge'&&room===s.player&&!items[j])s.record.firstGuide='build';","if(!items[j])firstBuildGuide.select(s,room,j);")
    change("if(R.build(s,room,d.slot,type)){if(room===s.player&&s.record.firstGuide==='build')s.record.firstGuide='done';","if(firstBuildGuide.build(s,room,d.slot,type)){",2)
    change("afford&&room===s.player&&s.record.firstGuide==='build'&&R.nearDoor(r,d.slot)&&type==='spray'","afford&&s.record.firstGuide==='build'&&firstBuildGuide.marker(s,room,d.slot)&&type==='spray'",2)
    change("!r.hp?'房间失守':'差 '+Math.max(0,price-wallet)","!r.hp?'房间失守':firstBuildGuide.shortageBadge(s,room,d.slot,type)||'差 '+Math.max(0,price-wallet)",2)
    change("if(R.firstSprayer(s,borrow)){","if(firstBuildGuide.firstSprayer(s,borrow)){")
    change("if(R.build(s,room,slot,detail)){","if(firstBuildGuide.build(s,room,slot,detail)){")
    return src

def compose_entry(base, candidate):
    base=Path(base)
    html=(base/'play.html').read_bytes()
    screen=(base/'wechat/screen.js').read_bytes()
    if sha(html)!=ENTRY_SHA or sha((base/'wechat/rules.js').read_bytes())!=RULES_SHA or sha(screen)!=SCREEN_SHA:
        raise ValueError('R50 entry/Rules/screen hash mismatch')
    if html.count(screen)!=1: raise ValueError('R50 inline screen not exact')
    if not candidate:return html
    module=Path(__file__).with_name('tutorial-guide.js').read_bytes()
    return html.replace(screen,module+b'\n'+adapt_screen(screen.decode()).encode(),1)
