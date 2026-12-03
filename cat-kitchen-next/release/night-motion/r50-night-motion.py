"""Independent exact Stage4 nighttime presentation adapter."""
import hashlib
BASE='7cee8b97974abf0dd0cbe8860ad717c090483c688ba29a4fd380e1e0feacd3bd'
def adapt_screen(s,module_source):
    if hashlib.sha256(s.encode()).hexdigest()!=BASE:raise ValueError('Re-review exact Stage4 night motion')
    def edit(old,new):
        nonlocal s
        if s.count(old)!=1:raise ValueError('Night motion anchor not unique: '+old[:120])
        s=s.replace(old,new,1)
    edit("if(nightSession!==n){nightSession=n;nightPaused=false;",
         "if(nightSession!==n){nightSession=n;lastNightFace=KitchenNightMotion.initialFace(n,activeLayout);nightPaused=false;")
    edit("const {pose:nightPose,actionAge}=nightActionPresentation.appearance(n,motionSheetReady(images.catMotion41));",
         """const {pose:nightPose,actionAge}=KitchenNightMotion.appearance(n,skillSpec[1],nightActionPresentation.appearance(n,motionSheetReady(images.catMotion41)));""")
    edit("""   g.save();g.strokeStyle='rgba(255,226,144,.84)';g.lineWidth=1.4;g.beginPath();g.ellipse(bp.x,bp.y,catSize*.27,catSize*.105,0,0,Math.PI*2);g.stroke();g.restore();""",
         """   const pickup=KitchenNightMotion.pickup(n);
   g.save();g.strokeStyle=pickup?'rgba(255,226,144,.34)':'rgba(255,226,144,.84)';g.lineWidth=1.4;g.beginPath();g.ellipse(bp.x,bp.y,catSize*.27,catSize*.105,0,0,Math.PI*2);g.stroke();
   if(pickup){g.strokeStyle='#e1e4ac';g.lineWidth=2;g.beginPath();g.ellipse(bp.x,bp.y,catSize*.27,catSize*.105,0,-Math.PI/2,-Math.PI/2+Math.PI*2*pickup.ratio);g.stroke();}
   g.restore();""")
    edit("const sec=Math.floor(s.night.time),beforeHP=s.night.hp,beforeFood=s.night.food;R.nightTick(s,",
         "const sec=Math.floor(s.night.time),beforeHP=s.night.hp,beforeFood=s.night.food,beforeMeals=KitchenNightMotion.lootedMask(s.night);R.nightTick(s,")
    edit("   if(s.night.hp<beforeHP){pulse(6,R.nightPosition(s.night),'night',-1,80);sound('hit');}",
         """   if(s.night.food>beforeFood)for(const i of KitchenNightMotion.pantryReceipts(beforeFood,beforeMeals,s.night)){
    pulse(8,activeLayout.nodes[7+i],'night',-1,0,.55);
   }
   if(s.night.hp<beforeHP){pulse(6,R.nightPosition(s.night),'night',-1,80);sound('hit');}""")
    return module_source+'\n'+s
