"""Assemble a presentation-only candidate above a verified Studio. No mutation of input files."""
from pathlib import Path
from hashlib import sha256
import runpy, subprocess

def digest(t):
    return sha256(t.encode('utf8')).hexdigest()

PRIOR='945a001e7f8585ca2599689f391257f16883d336b0d1893cc84a987d781d2b1c'
MODULES=('counter.js','rooms.js','house.js','beats.js')

def integrate(screen,step):
    if digest(screen)!=PRIOR:
        raise ValueError('Expected the released studio renderer')
    def edit(name,start,end,insert):
        nonlocal screen
        prefix='\n function '+name+'('
        if screen.count(prefix)!=1:
            raise ValueError('Ambiguous hook '+name)
        first=screen.index(prefix)
        last=screen.index('\n }',first)+3
        piece=screen[first:last]
        if piece.count(start)!=1:
            raise ValueError((name,start,piece.count(start)))
        a=piece.index(start)
        b=piece.index(end,a+len(start)) if end else a+len(start)
        screen=screen[:first+a]+insert+screen[first+b:]
    def one(name,src,dst):
        edit(name,src,None,dst)
    def colors(names,lookup):
        nonlocal screen
        for name in names.split():
            i=screen.index('\n function '+name+'(')
            j=screen.index('\n }',i)+3
            part=screen[i:j]
            for src,dst in lookup.items():
                part=part.replace(src,dst)
            screen=screen[:i]+part+screen[j:]
    # Overlapping small controls retain the old event contract. Only the
    # contents below the paint and the purchase rows are recomposed.
    one('purchaseMeasureFor','const plan=KitchenPurchaseLayout.plan(',
        'const plan=SupperCounter.list(spec,w,hitH,measure,sceneBottom-sceneTop-14)||KitchenPurchaseLayout.plan(')
    one('drawPurchasePlan',"if(row.kind==='text')", """if(rect.purchasePlan.compactList&&['picker','count','offer'].includes(row.kind)){
    const key=SupperCounter.draw(g,row,x,y,deviceArt,purchaseText);
    if(key!==null){pressShade49(x,y,row.w,row.h,false);target(x,y,row.w,row.h,()=>actions(key));}
    continue;
   }
   if(row.kind==='text')""")
    one('buildPlan','lines=wrap(t,available,m),lh=lineHeight(size)',
        'lines=SupperCounter.balance(wrap(t,available,m),available,m),lh=lineHeight(size)')
    # Use the real projected rectangle and the unique world edge set.
    one('roomPainting','HearthPlan.room(','SupperRooms.paint(')
    one('floorMount48','HearthPlan.mount(','SupperRooms.mount(')
    edit('corridor','  g.save();g.lineJoin=', '  // Junction signs', '  SupperRooms.lane(g,edges,map);\n')
    edit('corridor','  const theme=', '  HearthPlan.yard','')
    one('corridor','HearthPlan.yard(g,map);','SupperRooms.yard(g,map);')
    # Ink contrasts under small labels are independent of gradients on the floor.
    one('mapLabel44',"panel(l,t,ww,17,'rgba(35,56,42,.9)',4);",
        """const home=name.startsWith('我 · '),danger=/猫[1-9]/.test(status);
  panel(l,t,ww,17,home?'#145443':'#213e38',5);
  panel(l,t+2,2.5,13,home?'#f6c25f':'#d6b77c',1);""")
    one('mapLabel44',"'rgba(35,56,42,.82)'","danger?'#78382b':'#284b43'")
    one('mapLabel44',"ww-8,12,'#fff4da'","ww-8,13,'#fff4da'")
    one('trailBadge45',"label,10,'#fff4d4'","label,12,'#fff4d4'")
    one('workshop',"Math.min(110,right-l-8),10,'#dfe2c6'","Math.min(110,right-l-8),12,'#fff1d4'")
    one('workshop',"'rgba(34,52,41,.72)'","'#29483e'")
    # Preserve current body size, motion sheets and visual contact position.
    one('body','Math.sin(action*Math.PI)*size','(motion.shotActor?SupperBeats.attack(action):Math.sin(action*Math.PI))*size')
    one('body','Math.sin(hit*Math.PI)*size','(motion.shotActor?SupperBeats.flinch(hit):Math.sin(hit*Math.PI))*size')
    one('chefMotion','  if(preview||',"""  if(stirring)SupperBeats.heat(g,x,foot,size,age);
  if(preview||""")
    one('spriteFX',"  if(page!=='ending'&&HearthMotion.touch","""  if(page!=='ending'&&SupperBeats.fx(g,cell,x,y,size,age))return;
  if(page!=='ending'&&HearthMotion.touch""")
    # Hand-placed accents on the independent vector title.
    edit('kitchen','    O(x+3,y+7,24,8,','   // Ceramic dish',"""    SupperHouse.paw(g,x,y,dir,r);
   }
""")
    one('kitchen','  for(let k of [42,312])','  SupperHouse.grove(g,horizon,T);\n  for(let k of [42,312])')
    one('kitchen',"    S('#ca5e4f'","    SupperHouse.fur(g);\n    S('#ca5e4f'")
    edit('kitchen','  // Mark and title.', '  g.restore();\n }','  SupperHouse.sign(g,H);\n')
    one('hallBackground46','HearthSurface.top(','SupperHouse.top(')
    edit('tile','  const colors=', '\n }','  return SupperHouse.choice(g,x,y,w,h,which);')
    one('prepareOverlay46','   pressShade49(x,y+70,102,84);\n','')
    one('menu',"' 次守胜'","' 胜'")
    one('wardrobe','13套真实外观 · 点选即保存，四种动作可查看','13 套装扮 · 点选穿戴，自动保存')
    edit('wardrobe','  panel(18,90,159,','  const visible=',"""  SupperHouse.wardrobe(g,85,141+heroExtra,outfits[selected],poses[wardrobePose]);
  const heroSize=Math.min(182,143+heroExtra*.7);
  const base=84+(141+heroExtra-heroSize)*.6;
  if(wardrobePose===0)chefMotion(0,265,base+heroSize*.96,heroSize,selected,'stir',phase,1);
  else chefArt(wardrobePose,265-heroSize/2,base,heroSize,selected);
""")
    edit('wardrobe','   panel(x,y+2,w,h,','   chefArt(', """   panel(x,y,w,h,active?'#bd722d':'#d0bc97',9);
   panel(x+1.5,y+1.5,w-3,h-3,active?'#dce9cf':'#fff5db',8);
   panel(x+10,y+h-33,w-20,7,active?'#b1c6a3':'#e2cda8',4);
""")
    one('wardrobe',"wardrobePage?15:13","wardrobePage?15:14")
    one('wardrobe',"panel(x+7,y+7,37,18,'#14554c',5);centerLabel(x+7,y+20,37,'在穿',13,'#fff6dc');",
        """panel(x+4,y+4,23,21,'#14554c',7);centerLabel(x+4,y+20,23,'✓',15,'#fff5d0');""")
    one('wardrobe',"160,12,'#594630'","160,14,'#594630'")
    one('wardrobe',"button(12,516+extra46,160,45,'动作 · '","button(12,516+extra46,160,45,'切换动作 · '")
    # Fewer surfaces in the compact HUD. Preserve title/difficulty and finance,
    # with separate door and chef health. All hit registrations remain intact.
    edit('hudStatusCommerce','  const meter=','  if(fn){','  SupperHouse.status(g,x,y,w,h,icon,value,ratio,warning,fitText);\n')
    one('sceneHeader','else hudIcon(icon,x+(w-25)/2,8,25);','else SupperHouse.icon(g,icon,x+(w-25)/2,8,25);')
    one('sceneHeader',"panel(x+1,5,w-3,52,'#275953',5);","panel(x+1,4,w-3,53,'#2d574d',10);pressShade49(x,y,w,h);")
    one('sceneHeader',"fitText(h.title.x,14.5,","fitText(h.title.x,15.5,")
    one('sceneHeader',"panel(0,0,360,sceneTop,'#113735',1);","panel(0,0,360,sceneTop,'#123932',1);panel(170,6,1,49,'#537360',1);")
    one('sceneHeader',"249,12,'#e8dcc0'","249,13,'#f6e7c4'")
    one('nightAction','  target(x,y,w,h,disabled?', '  pressShade49(x,y,w,h,disabled);\n  target(x,y,w,h,disabled?')
    one('nightAction',"w,options.note,11,","w,options.note,12,")
    colors('nightAction nightHud',{'#304535':'#163b3d','#c4a66f':'#e7b673','#988b68':'#719581','#c7a667':'#ffce72',
        'rgba(54,91,62,.94)':'#215a4b','rgba(47,57,43,.91)':'#20423f','rgba(60,59,44,.80)':'#485248'})
    one('prepareOverlay46',"105,12,'#455646'","105,13,'#35463a'")
    one('prepareOverlay46',"318,12,'#435249',15,2","318,13,'#324639',16,2")
    one('prepareOverlay46',"244,12,'#896c45'","244,13,'#775734'")
    one('chapterBook',"204,12,'#6a6250'","204,13,'#514a3d'")
    one('nightHub',"104,12,'#655a46'","104,14,'#533f32'")
    one('nightHub',"112,12,'#655a46'","112,14,'#533f32'")
    one('nightHubTile46',"tw,status,12,","tw,status,13,")
    one('nightHubTile46',"lines[2],tw,12,","lines[2],tw,13,")
    one('bookCard46',"catNotes46[index],12,","catNotes46[index],13,")
    one('journal',"lit+'/9',11,","lit+'/9',13,")
    one('journal',"'点地图进入真实厨房走廊'","'点地图，选择厨房'")
    colors('pauseOverlay lobbyOverlay',{'#20392d':'#123530','#243a2d':'#14342f','#bea975':'#e5b76e','#c1a977':'#e5b76e',
        '#314c3a':'#19453d','#314c3b':'#19453d'})
    colors('head',{'#153c3b':'#173e38','#e6a557':'#d6944c','#2b5750':'#28534c'})
    colors('contextFrame',{'#2c5b50':'#224d44','#133d3a':'#183e38','#e3b36d':'#ebb76a'})
    colors('drawSceneDrawer',{'#d5e4b5':'#fff1b8','#f5e8ca':'#fff5df','#d5cfba':'#e9e0d0','#4c6b4a':'#285a49','#78513d':'#803d2b'})
    return '\n'.join((step/name).read_text(encoding='utf8') for name in MODULES)+'\n'+screen

def build_sources(root,checkout,stage):
    d=Path(checkout)
    base,meta,parts=runpy.run_path(str(d/'studio/assemble.py'))['build_sources'](root,d,d/'studio')
    prior=parts['screen']
    if base.count(prior)!=1:
        raise ValueError('Expected exactly one renderer')
    screen=integrate(prior,Path(stage))
    check=subprocess.run(['node','--check'],input=screen,encoding='utf8',capture_output=True)
    if check.returncode:
        raise SyntaxError(check.stderr[:520])
    out=base.replace(prior,screen,1)
    if out.count('<title>')!=1 or out.count('</title>')!=1:
        raise ValueError('Unexpected document title')
    out=out[:out.index('<title>')]+'<title>别让猫进厨房 · 灯火晚餐'+out[out.index('</title>'):]
    return out,dict(meta,entrySHA256=digest(out),screenSHA256=digest(screen),entryBytes=len(out.encode('utf8')),
        supperPresentation=True),dict(parts,screen=screen)
