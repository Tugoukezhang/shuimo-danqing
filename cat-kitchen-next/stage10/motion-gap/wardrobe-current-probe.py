"""Current exact Stage9 wardrobe: actual 13 selections × four existing static
preview poses each, both sizes, true save/reload. Numeric crop identity only,
not anatomical/copyright/real motion evidence. No product or media changes."""
from pathlib import Path
import hashlib,sys
D=Path(__file__).resolve().parent;H=D/'quick-motion-browser.py';s=H.read_text()
assert hashlib.sha256(s.encode()).hexdigest()=='ba8a3d8dd81d724504ff107e5bb8d030a1374de1dd964997107bb06314c9a86d'
def edit(old,new):
 global s
 assert s.count(old)==1,(old[:110],s.count(old));s=s.replace(old,new,1)
# Read-only instrumentation for wardrobe source-selected hero and actual card.
a=s.index("parts=re.findall")
add=r'''
sub('chefArt(wardrobePose,265-heroSize/2,84+(141+heroExtra-heroSize)*.6,heroSize,selected);','chefArt(wardrobePose,265-heroSize/2,84+(141+heroExtra-heroSize)*.6,heroSize,selected);qaQuick.chefHero={pose:wardrobePose,outfit:selected,draw:qaQuick.draws.at(-1)};')
sub("const i=wardrobePage*9+j,x=10+j%cols*dx,y=237+heroExtra+Math.floor(j/cols)*dy,active=selected===i,size=(wardrobePage?94:64)+Math.min(wardrobePage?32:21,cg*.7);","const i=wardrobePage*9+j,x=10+j%cols*dx,y=237+heroExtra+Math.floor(j/cols)*dy,active=selected===i,size=(wardrobePage?94:64)+Math.min(wardrobePage?32:21,cg*.7);qaQuick.chefCards.push({name,i,x,y,w,h,active});")
'''
s=s[:a]+add+s[a:]
edit("qaQuick={draws:[],cards:[],labels:[],main:null,preview:null};","qaQuick={draws:[],cards:[],labels:[],main:null,preview:null,chefCards:[],chefHero:null};")
edit("qaQuick.page=page;qaQuick.selected=", "qaQuick.page=page;qaQuick.wardrobePage=wardrobePage;qaQuick.wardrobePose=wardrobePose;qaQuick.outfit=s.record.outfit||0;qaQuick.selected=")
edit("['founders','pantry','flight','stoveVisitors','kitchenVisitors','visitors','cats','catMotion41']","['founders','pantry','flight','stoveVisitors','kitchenVisitors','visitors','cats','catMotion41','actors','garments','finalGarments','chefMotion41']")
a=s.index("  assert f()['page']=='title';label('猫咪夜访')");b=s.index(" except Exception as e:",a)
s=s[:a]+r'''
  assert not A.candidate
  assert f()['page']=='title';label('衣橱');assert f()['page']=='wardrobe'
  poses=['做饭','休息','受击','欢呼'];seen=[]
  def crop(i,pose,draw):
   if i==0:return 'actors',[pose*220,0,220,220]
   if i<=8:return 'garments',[pose*192,(i-1)*192,192,192]
   return 'finalGarments',[pose*192,(i-9)*192,192,192]
  for pg in [0,1]:
   assert f()['wardrobePage']==pg;cards=f()['chefCards']
   for c in cards:
    i=c['i'];tap(c['x']+c['w']/2,c['y']+c['h']/2,c['name']);q=f();assert q['outfit']==i and q['wardrobePose']==0
    assert [v['i'] for v in q['chefCards'] if v['active']]==[i]
    assert any(abs(t['x']-c['x'])<.01 and abs(t['y']-c['y'])<.01 and t['w']==c['w'] and t['h']==c['h'] for t in q['targets'])
    actual=[]
    for pose in range(4):
     q=f();hero=q['chefHero'];d=hero['draw'];key,src=crop(i,pose,d)
     assert q['outfit']==i and q['wardrobePose']==pose and hero['pose']==pose and hero['outfit']==i
     assert d['key']==key and d['source']==src,(i,pose,d,key,src)
     actual.append(hero);label('动作 · '+poses[pose])
    assert f()['wardrobePose']==0
    assert json.loads(p.evaluate("localStorage.getItem('kitchen-room-v1')"))['record'].get('outfit',0)==i
    r['cards'].append({'i':i,'name':c['name'],'heroPoses':actual,'selectedSaved':True});seen.append(i)
   if pg==0:label('下一页')
  assert seen==list(range(13))
  label('返回大厅');assert f()['page']=='title';saved=p.evaluate("localStorage.getItem('kitchen-room-v1')");assert json.loads(saved)['record']['outfit']==12
  preReload=sum(v['trusted'] and v['type']=='touch' for v in p.evaluate('qaQuickTouches'))
  p.reload(wait_until='domcontentloaded');p.wait_for_function('Object.values(assets).every(a=>a.naturalWidth)',timeout=25000);p.clock.install(time=origin);p.clock.pause_at(origin+timedelta(seconds=1));p.clock.run_for(100)
  assert p.evaluate("localStorage.getItem('kitchen-room-v1')")==saved
  label('衣橱');q=f();assert q['outfit']==12 and q['chefHero']['draw']['key']=='finalGarments' and q['chefHero']['draw']['source']==[0,576,192,192]
  r['reload']={'savedSHA':sha(saved),'hero':q['chefHero'],'sameStore':True}
  r['trustedTouches']=preReload+sum(v['trusted'] and v['type']=='touch' for v in p.evaluate('qaQuickTouches'));r['pass']=r['trustedTouches']==len(r['actions']) and not r['errors']
'''+s[b:]
exec(compile(s,str(H),'exec'),{'__file__':str(H),'__name__':'__main__'})
