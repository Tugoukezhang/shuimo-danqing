"""Fail-closed renderer assembly. Never modifies source, saves, assets or rule data."""
from pathlib import Path
import hashlib,runpy,subprocess,re
PRIOR='5cf9895cf479d4d291103680ec608e6c7468f01111a631ebf8ffd377ae492916'
def sha(s):return hashlib.sha256(s.encode('utf-8')).hexdigest()

def restyle(screen,step):
 if sha(screen)!=PRIOR:raise ValueError('Expected exact December 4 renderer')
 def mutate(name,op):
  nonlocal screen
  key='\n function '+name+'('
  if screen.count(key)!=1:raise ValueError(name)
  i=screen.index(key)
  j=screen.index('\n }',i)+3
  original=screen[i:j]
  if '\n function ' in original[2:]:raise ValueError('ambiguous block '+name)
  changed=op(original)
  if original==changed:raise ValueError('no change '+name)
  screen=screen[:i]+changed+screen[j:]
 def body(name,code):
  mutate(name,lambda f:f.split('\n',2)[0]+'\n'+f.split('\n',2)[1]+'\n  '+code+'\n }')
 def cut(name,first,stop,code):
  def insert(f):
   a=f.index(first);b=f.index(stop,a+1)
   return f[:a]+code+f[b:]
  mutate(name,insert)
 def once(name,old,new):
  def change(f):
   if f.count(old)!=1:raise ValueError((name,old))
   return f.replace(old,new)
  mutate(name,change)
 def palette(names,colors):
  for name in names.split():
   def repaint(f):
    for a,b in colors.items():f=f.replace(a,b)
    return f
   mutate(name,repaint)
 body('hallBackground46',"""const q=env.quality,ready=q&&typeof q.get==='function'&&typeof q.set==='function';
  const mode=ready?KitchenQualityPress.normalize(q.get()):null;
  HearthSurface.top(g,viewH,page==='prepare'?0:phase,saveNoticeV1(),mode,s.record.muted,!ready||q.persisted?.()!==false);
  if(ready){
   pressShade49(141,3,126,50);
   target(141,3,126,50,()=>q.set(mode==='low'?'high':'low'));
  }
  pressShade49(270,3,86,50);
  target(270,3,86,50,()=>{s.record.muted=!s.record.muted;});""")
 body('hallAction46',"""HearthSurface.action(g,x,y,w,h,label,primary,sub);
  pressShade49(x,y,w,h);target(x,y,w,h,fn);""")
 body('hallGlyph46',"""HearthSurface.shortcut(g,x,y,w,label,art);
  pressShade49(x,y-4,w,h+4);target(x,y-4,w,h+4,fn);""")
 # End the heavy library of nine-slices under labels. Keep registered hitboxes and pressed state.
 body('paper',"""panel(x,y+2,w,h-2,'#c1a47d',10);
  panel(x+1,y,w-2,h-4,'#fff6df',9);""")
 body('card',"""const tones={green:['#82a997','#e4f1df'],red:['#bc7049','#ffe8d3'],muted:['#cbbea4','#eee5d2']};
  const [rim,base]=tones[tone]||['#ccaf82','#fff6e1'];
  panel(x,y+1,w,h-1,rim,10);panel(x+1,y,w-2,h-3,base,9);""")
 cut('button','const face=','const size=h',"""const state=disabled?'dim':urgent?'alert':primary?'leaf':'back';
  const ink=HearthSurface.tile(g,x+1,y+2,w-2,h-4,state);
  if(active&&!disabled)panel(x+6,y+9,3,h-18,'#ffcb73',1);
  """)
 once('button','  if(!disabled)target','  pressShade49(x,y,w,h,disabled);\n  if(!disabled)target')
 palette('head',{'#344f40':'#153c3b','#c9aa73':'#e6a557','#516a50':'#2b5750','#eee7cf':'#e0ecd4'})
 palette('prepareOverlay46',{'rgba(26,39,30,.54)':'rgba(10,30,31,.61)','#2f3d2c':'#103431','#b99f72':'#dcaa62','#fbefd5':'#fff4d9','#36533f':'#194742','#6b8a65':'#226151','#e3ecd4':'#c4e6ce','#f8f1df':'#fcf7e7','#537b52':'#226150','#466c4a':'#245c51','#e8dfc8':'#eae0c7','#65725b':'#455646','#5e634c':'#435249','#d8c68f':'#ffce77'})
 once('prepareOverlay46',"panel(17,y+8","panel(156,y+4,48,2,'#a77747',1);panel(17,y+8")
 # Do not change any fee, target or active mode. Keep the highlight on the pressed item.
 once('prepareOverlay46','target(x,y+70,','pressShade49(x,y+70,102,84);target(x,y+70,')
 palette('chapterBook',{'#446f53':'#235e52','#b4874d':'#91502a','#72675b':'#534337','#d0c7b5':'#e4d9bf','#f9f1db':'#ffefd0','#b98b45':'#cc762e','#648960':'#509077','#e9e4d8':'#e9e2d1','#885f31':'#984f25'})
 once('chapterBook','String(i+1),11,','String(i+1),13,')
 palette('wardrobe',{'#426947':'#14554c','#b68b45':'#ce7b2e','#ccdcbf':'#bedfcf','#c6b89b':'#cec0a2','#eae0c8':'#eaddc1','#7d6b52':'#594630','rgba(44,63,47,.92)':'rgba(18,55,52,.96)',"'在穿',11":"'在穿',13"})
 palette('bookHeader46 bookTab46 bookCard46',{'#34513e':'#16413e','#496e50':'#1d5c50','#c5a875':'#e6ac60','#e6ddc4':'#e7d9bb','#caba83':'#ffbf68','#d9ccad':'#c5ab80','#fbf2dd':'#fff7e4','#e8e5cb':'#f3e5c7','#e4e9ce':'#cde3cf','rgba(55,78,57,.86)':'#1d4e46'})
 once('bookCard46','cat?47:39,19','cat?64:51,20')
 once('bookCard46','cat?47:39,group,11','cat?64:51,group,13')
 palette('nightHubTile46',{'#365740':'#173e43','#be9e65':'#bd995c','#607f56':'#31685f','#d3bc79':'#ffc572','#557451':'#225d52','#77634a':'#674c35'})
 palette('resultCard46',{'rgba(30,45,35,.70)':'rgba(10,28,33,.76)','#263b2d':'#0e3935','#c5a774':'#edb96e','#f9ead0':'#fff1d7','#365742':'#154b43','#665a42':'#594231','rgba(44,65,44,.94)':'rgba(11,43,43,.98)'})
 palette('sceneHeader',{'#304a3b':'#123a38','#c6aa78':'#e7a452','#283f32':'#113735','#a38a5d':'#db9c58','#395344':'#275953','#d5bb79':'#ffc46a','#d2e4bf':'#c3e3ce'})
 palette('sceneHint',{'#354c3d':'#153b38','#754a36':'#863b2a','#b4996c':'#efaf60'})
 palette('contextFrame',{'#344e3d':'#133d3a','#435f47':'#2c5b50','#bba77c':'#e3b36d','#bea87b':'#efc07a'})
 palette('sceneControl',{'#496c4c':'#245a4b','#506952':'#25534d','#796e5f':'#5f5044','#66815b':'#21624f','#415f4a':'#24534d','#c3c6b0':'#f1ead9','#506052':'#4a544e','#e6dabc':'#f4e5c5','#344d3d':'#234237'})
 cut('sceneControl','if(!quiet&&!disabled){','if(iconId>=0||guardian>=0){',"""if(primary&&!disabled)panel(x+8,y+3,w-16,1,'#73a38c',1);
  """)
 body('hudStatusCommerce',"""const meter=ratio!==null,alert=!!warning;
  panel(x+1,y+1,w-2,h-2,alert?'#7c3729':meter?'#204a43':'#183f3c',6);
  hudIcon(icon,x+1,y+Math.max(2,(h-17)/2-(meter?1:0)),17);
  fitText(x+19,y+(h<30?18:21),value,w-20,15,alert?'#fff3ce':icon===3?'#ffda90':'#fff6da',700);
  if(meter){
   const q=Math.min(1,Math.max(0,ratio)),span=w-22;
   panel(x+18,y+h-6,span,3,'#0d2928',1);
   if(q>0)HearthSurface.round(g,x+18,y+h-6,q*span,3,1,alert?'#ffb176':icon===2?'#edc57a':'#92d7ab');
  }
  if(fn){pressShade49(x,y,w,h);target(x,y,w,h,fn);}""")
 body('roomPainting','HearthPlan.room(g,i,x,y,w,h,map,portrait);')
 body('floorMount48','HearthPlan.mount(g,x,y,w,h,selected,guide,active,occupied);')
 cut('corridor','const theme=','const edges=[];',"""const theme=Math.floor(map/9);
  const [edge,planks]=[['#553c33','#e9b875'],['#334b3a','#d9ca89'],['#3a3d47','#cfb589']][theme]||['#553c33','#e9b875'];
  HearthPlan.yard(g,map);
  """)
 cut('corridor','// Clip original','// Junction signs',"""g.restore();
  """)
 body('projectile','HearthMotion.bolt(g,x,y,dx,dy,ice,scale);')
 once('spriteFX','if(!images.vfx34',"""if(page!=='ending'&&HearthMotion.touch(g,cell,x,y,size,age))return;
  if(!images.vfx34""")
 cut('body','const stride=','// A single authored',"""const lift=walking?HearthMotion.stride(motion.age??phase,walkingSheet?220:kind==='穿堂猫'?165:265,walkingSheet?0:Math.max(0,R.cats.indexOf(kind))*.073):0;
  """)
 once('body','lift*(walkingSheet ? .022 : .048)','lift*(walkingSheet ? .014 : 0)')
 cut('body','const bodyScaleX=','g.scale(bodyScaleX',"""const bodyScaleX=(face<0?-1:1)*native,bodyScaleY=1;
  """)
 return '\n'.join((step/n).read_text(encoding='utf-8') for n in ('window.js','surface.js','world.js','motion.js'))+'\n'+screen

def build_sources(root,checkout,stage):
 d=Path(checkout)
 html,meta,parts=runpy.run_path(str(d/'settlement-audit/assemble-chapter-reward.py'))['build_sources'](root,d,d/'settlement-audit')
 screen=restyle(parts['screen'],Path(stage))
 if html.count(parts['screen'])!=1:raise ValueError('Unique renderer required')
 out=html.replace(parts['screen'],screen,1)
 subprocess.run(['node','--check'],input=screen,text=True,capture_output=True,check=True)
 return out,{**meta,'entrySHA256':sha(out),'entryBytes':len(out.encode()),'screenSHA256':sha(screen),'studioPresentation':True},{**parts,'screen':screen}
