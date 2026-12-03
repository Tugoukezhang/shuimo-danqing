"""Exact combat-header title baseline positioning only."""
import hashlib
BASE='be8c24c6a337ab57dd7e2c4f351d327c5acf174a9decead6ce7d20e993682ef3'
FINAL='040a31be471072d01a1f9dcc219e417b03af4de0e0a606f996e8f5d2cde4834f'
ANCHOR="fitText(h.title.x,18,title,h.title.w,15,'#fff2d5',700);"
REPLACEMENT="fitText(h.title.x,14.5,title,h.title.w,15,'#fff2d5',700);"
def sha(s):return hashlib.sha256(s.encode('utf-8')).hexdigest()
def adapt_screen(old):
    if sha(old)!=BASE or old.count(ANCHOR)!=1:raise ValueError('Exact previous HUD required')
    out=old.replace(ANCHOR,REPLACEMENT,1)
    if sha(out)!=FINAL:raise ValueError('Unexpected HUD checkpoint')
    return out
