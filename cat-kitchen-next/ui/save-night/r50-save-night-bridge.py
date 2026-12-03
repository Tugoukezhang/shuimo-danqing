"""Local source-only exact-stage2 adapters; no entry or assets saved."""
from hashlib import sha256
SCREEN_SHA='864898d9a67344ad5076b1e00cccc057f96ee8ab43857efb9d82c8ac572d68d7'
HOST_SHA='81f3540381375d1e7ccd6a4df3be26239ccc44f5587436391093fffca5719b54'
NATIVE_SHA='c72d2eb23f0e2b1b867b047a487ebab35a612a7e4ac3edc274a59fd11275321a'
def sha(s):return sha256(s.encode()).hexdigest()
def checked(s,expected):
    if sha(s)!=expected:raise ValueError('save guard exact host mismatch')
def replace(src,a,b):
    if src.count(a)!=1:raise ValueError('save guard anchor missing/ambiguous: '+a[:60])
    return src.replace(a,b,1)
def adapt_screen(old,source):
    checked(old,SCREEN_SHA);s=old
    changes=[
      ('let s=R.restore(saved), page=', 'let s=KitchenSaveGuardV1.restore(R,saved,env.protectSave), page='),
      ('function head(t,sub){','function saveNoticeV1(compact=false){return KitchenSaveGuardV1.message(env.saveStatus?.(),compact);}\n function head(t,sub){\n  sub=saveNoticeV1()||sub;'),
      ('function nightSubHead46(title,sub,back){','function nightSubHead46(title,sub,back){\n  sub=saveNoticeV1()||sub;'),
      ("centerLabel(14,129,332,'守住今晚的晚餐'", "centerLabel(14,129,332,saveNoticeV1()||'守住今晚的晚餐'"),
      ("fitText(12,20,n.kind+' · '+nightTierName47(n)", "fitText(12,20,saveNoticeV1(true)||n.kind+' · '+nightTierName47(n)"),
      ("centerLabel(44,266+offset,272,'倒计时和战斗进度已暂停'", "centerLabel(44,266+offset,272,saveNoticeV1()||'倒计时和战斗进度已暂停'"),
      ('fitText(9,30,difficultyLabel47(s),78','fitText(9,30,saveNoticeV1(true)||difficultyLabel47(s),78'),
      ('fitText(11,43,subtitle,249','fitText(11,43,saveNoticeV1()||subtitle,249'),
      ('fitText(8,18,title,94','fitText(8,18,saveNoticeV1(true)||title,94'),
      ("roomName(room)+' · '+difficultyLabel47(s)+' · '+s.t+' / 120 秒'","saveNoticeV1()||(roomName(room)+' · '+difficultyLabel47(s)+' · '+s.t+' / 120 秒')"),
      ("if(sec!==Math.floor(s.night.time)||s.night.result!=='live')env.save(s);","if(KitchenSaveGuardV1.shouldSaveNight(sec,beforeFood,s.night))env.save(s);")
    ]
    for a,b in changes:s=replace(s,a,b)
    return source+'\n'+s
def adapt_host(old,source):
    # H5 global lexical KitchenSaveGuardV1 already defined by screen prefix.
    # No duplicate prefix; retain the complete host media string untouched.
    checked(old,HOST_SHA)
    s=replace(old,'const game=kitchenScreen(board,','const saveGuardV1=KitchenSaveGuardV1.create({read:()=>localStorage.getItem(key),write:value=>localStorage.setItem(key,value),decode:JSON.parse,encode:JSON.stringify,absent:raw=>raw===null,validate:v=>KitchenSaveGuardV1.valid(v,Rules)});\nconst game=kitchenScreen(board,')
    s=replace(s,'save:s=>{try{localStorage.setItem(key,JSON.stringify(s))}catch{}},load:()=>{try{return JSON.parse(localStorage.getItem(key))}catch{return null}}',
      'save:saveGuardV1.save,load:saveGuardV1.load,saveStatus:saveGuardV1.status,protectSave:saveGuardV1.protect')
    return s
def adapt_native(old,source):
    # Native game.js is a separate CommonJS lexical scope, so it needs its
    # own independent helper prefix; no changes to require or asset paths.
    checked(old,NATIVE_SHA)
    s=replace(old,'const app=screen(c,',"const saveGuardV1=KitchenSaveGuardV1.create({read:()=>wx.getStorageSync('room-v1'),write:value=>wx.setStorageSync('room-v1',value),absent:raw=>raw===''||raw===undefined,validate:v=>KitchenSaveGuardV1.valid(v,R)});\nconst app=screen(c,")
    s=replace(s,"save:s=>wx.setStorageSync('room-v1',s),load:()=>wx.getStorageSync('room-v1')||null",
      'save:saveGuardV1.save,load:saveGuardV1.load,saveStatus:saveGuardV1.status,protectSave:saveGuardV1.protect')
    return source+'\n'+s
