"""Exact Stage4 host/native/screen adapters. All embedded media strings
are preserved in order and content, with source retained only in memory."""
import hashlib,re
HOST='70d902fdb745b0a5f9c6cdb092fca52fe9e0f4ef49479030eb92c3bcef203fe8'
NATIVE='85e25247a37aec1f8192cada95454fbfa60b1cf58ac8bcedd0dd4c235812e881'
SCREEN='7cee8b97974abf0dd0cbe8860ad717c090483c688ba29a4fd380e1e0feacd3bd'
def sha(s):return hashlib.sha256(s.encode()).hexdigest()
def exact(src,expected):
 if sha(src)!=expected:raise ValueError('Unexpected preceding source SHA')
def edit(src,a,b):
 if src.count(a)!=1:raise ValueError('Asset lifecycle anchor not unique: '+a[:80])
 return src.replace(a,b,1)
def adapt_native(src,module_source,expected_sha=NATIVE):
 exact(src,expected_sha)
 src=edit(src,'const images={}, pending=new Set(),ready=new Set(),timers=new Map(),failures=new Map();','const images={};')
 a=src.index('let started=false;\nfunction loadGroup(group){');b=src.index('const safe=w.safeArea',a)
 old=src[a:b]
 assert old.count('function foreground()')==1 and old.count('function sound(n)')==1 and old.count('function stopAudio()')==1
 src=src[:a]+"""let started=false;
const assetLife6=KitchenAssetLifecycle6.nativeImages(wx,images);
const audioLife6=KitchenAssetLifecycle6.nativeAudio(wx);
function loadArt(){for(const group of groups)if(started||group[0]==='core'||group[0]==='kitchenSkin')assetLife6.request(group);}
function foreground(){assetLife6.show();audioLife6.show();loadArt();}
loadArt();if(typeof wx.onShow==='function')wx.onShow(foreground);
const sound=n=>audioLife6.sound(n),stopAudio=()=>audioLife6.stop();
"""+src[b:]
 src=edit(src,"wx.onHide(()=>{touchBlocked=false;app.pointerCancel();app.hide();});",
          "wx.onHide(()=>{assetLife6.hide();audioLife6.hide();touchBlocked=false;app.pointerCancel();app.hide();});")
 return module_source+'\n'+src
def adapt_host(src,module_source,expected_sha=HOST):
 exact(src,expected_sha)
 # Keep the original table expressions and every data URI byte once.
 pattern=r'const assets=\{\};for\(const name of (\["rooms29","scenes","icons","skin"\])\)\{assets\[name\]=new Image\(\);assets\[name\]\.src=(\([^\n]+?\)\[name\]);\}'
 matches=list(re.finditer(pattern,src));assert len(matches)==1
 m=matches[0];rep='const assets={};const assetLife6=KitchenAssetLifecycle6.webImages(assets,()=>new Image());for(const name of '+m.group(1)+'){assetLife6.add(name,'+m.group(2)+');}'
 src=src[:m.start()]+rep+src[m.end():]
 pattern=r'assets\.([A-Za-z0-9_]+)=new Image\(\);assets\.\1\.src=("[^"\n]+");'
 src,n=re.subn(pattern,lambda m:'assetLife6.add("'+m.group(1)+'",'+m.group(2)+');',src);assert n==32,n
 pattern=r'const cues=\{\};for\(const n of (\["seat","buy","hit","alarm","freeze","break","reward","shield","net"\])\)cues\[n\]=new Audio\((\([^\n]+?\)\[n\])\);'
 matches=list(re.finditer(pattern,src));assert len(matches)==1
 m=matches[0];rep='const cues={};const audioLife6=KitchenAssetLifecycle6.webAudio(cues,source=>new Audio(source));for(const n of '+m.group(1)+')audioLife6.add(n,'+m.group(2)+');'
 src=src[:m.start()]+rep+src[m.end():]
 src=edit(src,"sound:n=>{const a=cues[n];a.currentTime=0;a.play().catch(()=>{});},stopAudio:()=>{for(const a of Object.values(cues)){try{a.pause()}catch{}try{a.currentTime=0}catch{}}},",
          "sound:n=>audioLife6.sound(n),stopAudio:()=>audioLife6.stop(),")
 src=edit(src,"document.onvisibilitychange=()=>{if(document.hidden)game.hide()};",
          """document.onvisibilitychange=()=>{if(document.hidden){assetLife6.hide();audioLife6.hide();game.hide();}else{assetLife6.show();audioLife6.show();}};
window.addEventListener('offline',()=>{assetLife6.offline();audioLife6.offline()});
window.addEventListener('online',()=>{assetLife6.online();audioLife6.online()});""")
 return module_source+'\n'+src
def adapt_screen(src,module_source=None,expected_sha=SCREEN):
 """Adapter-only, no module prefix: boundary defense-in-depth, no rule edit."""
 exact(src,expected_sha)
 return edit(src,'cueTimes.set(name,phase);env.sound(name);','cueTimes.set(name,phase);try{env.sound(name)}catch{}')
