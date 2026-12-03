"""Exact C0 independent candidate lifecycle on actual 390/12. Reuse
hash-locked numeric probe and add true pause/resume/title/reload taps."""
from pathlib import Path
import hashlib,sys
D=Path(__file__).resolve().parent;H=D/'kill-browser.py';s=H.read_text()
assert hashlib.sha256(s.encode()).hexdigest()=='7045c6a5592c85f207cb859466599cfcfc733c2090128f447fc30451125a734f'
a=s.index('exec(compile(s,str(H)')
addition=r'''
edit("activeShotTime:defenseClock.now(),state:", "activeShotTime:defenseClock.now(),scenePaused,state:")
edit("""ctx.add_init_script('localStorage.setItem("kitchen-room-v1",'+""", """ctx.add_init_script('if(localStorage.getItem("kitchen-room-v1")===null)localStorage.setItem("kitchen-room-v1",'+""")
edit("for target in [80,110,150,200,250,300,350,410,500,600,720,825]:", "for target in [80,110,150,200,250,300,350,410]:")
edit("  observations=[]", """  # All observations above came from ordinary playback; now pause at the first visible withdrawal cue.
  def touch(label):
   matches=[x for x in frame()['labels'] if x['t']==label];assert matches,(label,[x['t'] for x in frame()['labels']])
   p=matches[-1];b=pg.locator('canvas').bounding_box();k=b['width']/360
   pg.touchscreen.tap(b['x']+p['x']*k,b['y']+(p['y']-4)*k);tick(22)
   assert pg.evaluate('qaShotTouch.at(-1)')=={'trusted':True,'type':'touch'}
  def saved():return pg.evaluate('localStorage.getItem("kitchen-room-v1")')
  assert frame()['killMarkers'],frame()['ui']['clock']
  touch('暂停');paused0=frame();assert paused0['ui']['scenePaused'] and paused0['killMarkers']
  saved0=saved();tick(720);paused1=frame()
  assert paused1['ui']['scenePaused'] and paused0['ui']['activeShotTime']==paused1['ui']['activeShotTime'] and paused0['killMarkers']==paused1['killMarkers'] and saved()==saved0
  touch('继续守厨房');tick(45);resumed=frame();assert resumed['ui']['page']=='workshop' and not resumed['ui']['scenePaused'] and resumed['killMarkers'] and resumed['killMarkers'][0]['age']>paused1['killMarkers'][0]['age'] and saved()==saved0
  touch('暂停');touch('保存并返回标题');exitFrame=frame();assert exitFrame['ui']['page']=='title' and not exitFrame['killMarkers'] and saved()==saved0
  touch('继续守厨房');same=frame();assert same['ui']['page']=='workshop' and not same['killMarkers'] and not same['flights'] and saved()==saved0
  touchCount=pg.evaluate('qaShotTouch.filter(v=>v.trusted&&v.type==="touch").length')
  pg.reload(wait_until='domcontentloaded');pg.wait_for_function('Object.values(assets).every(v=>v.naturalWidth)',timeout=25000)
  pg.clock.install();pg.clock.pause_at(pg.evaluate('Date.now()/1000')+.25);tick(70);assert saved()==saved0
  touch('继续守厨房');reloaded=frame();assert reloaded['ui']['page']=='workshop' and not reloaded['killMarkers'] and not reloaded['flights'] and saved()==saved0
  res['lifecycle']={'pausedStable':True,'pauseWallMs':720,'pausedClock':paused0['ui']['activeShotTime'],'pausedMarkers':paused0['killMarkers'],'resumedMarkers':resumed['killMarkers'],'exitClear':True,'sameSessionReentryClear':True,'reloadClear':True,'sameSavedSHA':sha(saved0),'trustedTouches':touchCount+pg.evaluate('qaShotTouch.filter(v=>v.trusted&&v.type==="touch").length')}
  observations=[]""")
'''
s=s[:a]+addition+s[a:]
sys.argv.extend(['--kill-candidate','--width','390','--density','12'])
exec(compile(s,str(H),'exec'),{'__file__':str(H),'__name__':'__main__'})
