"""Exact Stage9 local defense header only, no camera/stage/input policy edits."""
import hashlib
BASE='3b47a2870a8de858092d2f02fe522ee06d57e7b4e13fa7f810c8d3b4024e22e0'
def adapt_screen(old,source,expectedSHA=BASE):
    assert hashlib.sha256(old.encode()).hexdigest()==expectedSHA
    s=old
    def once(a,b):
        nonlocal s
        assert s.count(a)==1,(a,s.count(a))
        s=s.replace(a,b,1)
    # District / migration keep the original left status, time and danger
    # text byte-for-byte. Only existing right-edge button cells change.
    once("sceneControl(241,4,53,45,'找空灶',()=>{const v=mapViews.def;v.mode='fit';v.manual=true;},{quiet:true});sceneControl(299,4,53,45,'暂停',()=>{closeSceneDrawer();scenePaused=true;},{quiet:true});return;",
         """const edge=KitchenDefenseHeader10.district;
     sceneControl(edge.home.x,edge.home.y,edge.home.w,edge.home.h,'找空灶',()=>{const v=mapViews.def;v.mode='fit';v.manual=true;},{quiet:true});
     sceneControl(edge.pause.x,edge.pause.y,edge.pause.w,edge.pause.h,'暂停',()=>{closeSceneDrawer();scenePaused=true;},{quiet:true});return;""")
    once("sceneControl(241,2,53,50,'回己灶',()=>{",
         "const edge=KitchenDefenseHeader10.district;sceneControl(edge.home.x,edge.home.y,edge.home.w,edge.home.h,'回己灶',()=>{")
    once("},{quiet:true});sceneControl(299,2,53,50,'暂停',()=>{closeSceneDrawer();scenePaused=true;},{quiet:true});",
         "},{quiet:true});sceneControl(edge.pause.x,edge.pause.y,edge.pause.w,edge.pause.h,'暂停',()=>{closeSceneDrawer();scenePaused=true;},{quiet:true});")
    # Workshop uses the same room/time/difficulty and status values: finance
    # stacked in one actual shared-action tile, no false title/time hit.
    a=s.index("  // One rail: state first, only two navigation actions.")
    b=s.index("\n }\n function sceneHint",a)
    assert s[a:b].count("const navigation=")==1
    body="""  // Same header height: keep real status values and two right-edge actions.
  const h=KitchenDefenseHeader10.workshop;
  panel(0,0,360,sceneTop,'#283f32',1);
  panel(0,sceneTop-1,360,1,'#a38a5d',1);
  fitText(h.title.x,18,title,h.title.w,15,'#fff2d5',700);
  fitText(h.title.x,30,saveNoticeV1(true)||difficultyLabel47(s),h.title.w,13,'#d2e4bf',600);
  fitText(h.time.x,18,left+'秒',h.time.w,17,'#fff2d5',700);
  panel(h.time.x,26,h.time.w,3,'#142c21',1);if(left)panel(h.time.x,26,h.time.w*left/120,3,'#d5bb79',1);
  const navigation=[['总图',9,h.map,()=>{closeSceneDrawer();go('district');}],['暂停',8,h.pause,()=>{closeSceneDrawer();scenePaused=true;}]];
  for(const [label,icon,q,fn] of navigation){const {x,y,w,h}=q;panel(x+1,5,w-3,52,'#395344',5);if(label==='总图')miniMap46(activeLayout,x+(w-27)/2,8,27,24,false);else hudIcon(icon,x+(w-25)/2,8,25);centerLabel(x,48,w,label,13,'#fff4dc');target(x,y,w,h,fn);}
  const v=commerceHud.statuses(s,room),d=h.door,c=h.chef,f=h.finance;
  hudStatusCommerce(d.x,d.y,d.w,d.h,2,v.door,v.doorRatio,v.doorDanger,()=>openSceneDrawer('door'));
  hudStatusCommerce(c.x,c.y,c.w,c.h,1,v.hp,v.hpRatio,v.hpDanger,()=>openSceneDrawer('chef'));
  hudStatusCommerce(f.x,f.y,f.w,29,3,v.wallet,null,false,null);
  hudStatusCommerce(f.x,30,f.w,32,4,v.power,null,v.powerDanger,null);
  target(f.x,f.y,f.w,f.h,()=>openSceneDrawer('finance'));"""
    s=s[:a]+body+s[b:]
    return source+'\n'+s
