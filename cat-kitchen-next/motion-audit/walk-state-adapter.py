"""Exact 11gdrpmfr -> optional single-pose walk continuity; no new artwork."""
import hashlib
BASE='055544d2c52839855fc424b7337b0401f6e9cd41b1ca2e5ac798b8cc6710f234'
FINAL='56448ab527fa663bb540b8d5bd7963e0ce90c7dfaf519506c9590fc5bde6d01e'
ANCHOR="if(!walkingSheet&&walking&&pose===1&&plant)pose=0;"
REPLACEMENT="// A single authored walk pose remains a walk pose while the cat is actually moving; idle is chosen only by the state presenter."
def sha(s):return hashlib.sha256(s.encode('utf-8')).hexdigest()
def adapt_screen(old):
    if sha(old)!=BASE or old.count(ANCHOR)!=1:raise ValueError('Exact 11gdrpmfr screen required')
    s=old.replace(ANCHOR,REPLACEMENT,1)
    if sha(s)!=FINAL:raise ValueError('Unexpected walk presentation checkpoint')
    return s
