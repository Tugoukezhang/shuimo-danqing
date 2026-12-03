"""Exact lobby status positioning only; no camera, controls or rules changes."""
import hashlib
BASE='040a31be471072d01a1f9dcc219e417b03af4de0e0a606f996e8f5d2cde4834f'
FINAL='05f17a818bc92123809320ea7d6a6d10a271c2f20977b9fab07d0aaafab3c9fc'
ANCHOR="function mapStatusY44(y,b,t){if(page==='district'&&mapViews.def.mode==='focus'){"
REPLACEMENT="function mapStatusY44(y,b,t){if(page==='mapSelect'||page==='district'&&mapViews.def.mode==='focus'){"
def sha(s):return hashlib.sha256(s.encode('utf-8')).hexdigest()
def adapt_screen(old):
    if sha(old)!=BASE or old.count(ANCHOR)!=1:raise ValueError('Exact 11gdrpmfrwhet required')
    out=old.replace(ANCHOR,REPLACEMENT,1)
    if sha(out)!=FINAL:raise ValueError('Unexpected lobby checkpoint')
    return out
