"""Independent exact source adapters; never write any host/embedded asset.
Audio host hunks are deliberately disjoint from storage and native load guards.
For sequential verified composition pass the actual expected previous SHA."""
import hashlib
SCREEN='864898d9a67344ad5076b1e00cccc057f96ee8ab43857efb9d82c8ac572d68d7'
NATIVE='c72d2eb23f0e2b1b867b047a487ebab35a612a7e4ac3edc274a59fd11275321a'
def sha(s):return hashlib.sha256(s.encode()).hexdigest()
def edit(s,a,b):
 if s.count(a)!=1:raise ValueError('Audio anchor not unique: '+a[:100])
 return s.replace(a,b,1)
def adapt_screen(screen,module_source):
 if sha(screen)!=SCREEN:raise ValueError('Unexpected exact combat screen')
 for a,b in [
 (" if(!saved){s.record.firstGuide='seat';R.trailCalibrate(s,'novice');}",
 """ KitchenSettingsAudio.keepConfirmedFoyer(saved,s);
 if(!saved){s.record.firstGuide='seat';R.trailCalibrate(s,'novice');}"""),
 (" const sound=name=>{\n  if(s.record.muted||!env.sound||phase-",
 """ const stopAudio=()=>KitchenSettingsAudio.stop(env,cueTimes);
 const audioSnapshot=()=>KitchenSettingsAudio.snapshot(page,s.record,scenePaused,nightPaused);
 const sound=name=>{
  if(audioSnapshot().paused||s.record.muted||!env.sound||phase-"""),
 ("page=p;feedback='';}", "if(p==='mapSelect'&&s.status==='seat')KitchenSettingsAudio.ensureConfirmedFoyer(s,R,runner);page=p;feedback='';}"),
 ("const trail=R.trailActive(s),f=trail?R.trailLobbyInit(s):s.foyer||(s.foyer={time:0,player:runner(0),mates:[runner(0),runner(0),runner(0)],owners:[0,0,0,0]});",
  "const trail=R.trailActive(s),f=KitchenSettingsAudio.ensureConfirmedFoyer(s,R,runner);"),
 ("beforePage=page,beforeRoom=room,drawer=sceneDrawer?",
  "beforePage=page,beforeRoom=room,beforeAudio=audioSnapshot(),drawer=sceneDrawer?"),
 ("if(page==='room'||page==='shop')origin=page;b.fn();",
  "if(page==='room'||page==='shop')origin=page;b.fn();\n  if(KitchenSettingsAudio.shouldStop(beforeAudio,audioSnapshot()))stopAudio();"),
 ("hide(){gesture=null;terminalTail.clear();","hide(){gesture=null;stopAudio();terminalTail.clear();")
 ]:screen=edit(screen,a,b)
 return module_source+'\n'+screen
def adapt_entry(entry,expected_sha=None):
 if expected_sha is not None and sha(entry)!=expected_sha:raise ValueError('Unexpected preceding H5 host/entry SHA')
 return edit(entry,
 "sound:n=>{const a=cues[n];a.currentTime=0;a.play().catch(()=>{});},frame:",
 "sound:n=>{const a=cues[n];a.currentTime=0;a.play().catch(()=>{});},stopAudio:()=>{for(const a of Object.values(cues)){try{a.pause()}catch{}try{a.currentTime=0}catch{}}},frame:")
def adapt_native(native,expected_sha=NATIVE):
 if sha(native)!=expected_sha:raise ValueError('Unexpected preceding native host SHA')
 old='const sounds={};function sound(n){if(!sounds[n]){sounds[n]=wx.createInnerAudioContext();sounds[n].src="sound/"+n+".wav";}sounds[n].stop();sounds[n].play();}'
 native=edit(native,old,old+'\nfunction stopAudio(){for(const a of Object.values(sounds))try{a.stop()}catch{}}')
 return edit(native,'{images,sound,viewport,frame:','{images,sound,stopAudio,viewport,frame:')
