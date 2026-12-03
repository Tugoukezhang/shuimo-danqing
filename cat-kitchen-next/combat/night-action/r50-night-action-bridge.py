"""Independent exact-source adapter. No disk build or media export."""
from hashlib import sha256
BASE_SHA='7615204232b7c79eeed451e47bed6df0b6851977dfbf7ec45853e200bb57f3c2'
def adapt_screen(src,module):
    if sha256(src.encode()).hexdigest()!=BASE_SHA: raise ValueError('expected locked four-module R50 screen')
    def change(a,b):
        nonlocal src
        if src.count(a)!=1:raise ValueError('night presentation anchor mismatch '+a[:55])
        src=src.replace(a,b,1)
    change("const g=canvas.getContext('2d'),images=env.images;",
           "const g=canvas.getContext('2d'),images=env.images;\n const nightActionPresentation=createNightActionPresentation();")
    change("function pulse(cell,point,domain,roomId=-1,delay=0,gain=1){",
           "function pulse(cell,point,domain,roomId=-1,delay=0,gain=1){\n  if(domain==='night'){nightActionPresentation.pulse(s.night,cell,point,roomId,delay,gain);return;}")
    change("function emitLayer(domain,project,size,onlyRoom=-1){",
           "function emitLayer(domain,project,size,onlyRoom=-1){\n  if(domain==='night'){for(const e of nightActionPresentation.visible(s.night,onlyRoom)){const pt=project(e.point);spriteFX(e.cell,pt.x,pt.y,size*e.gain,e.age);}return;}")
    change("const skill=n.skillUntil>n.time,injured=n.hitUntil>n.time,moving=n.at!==n.next,bp=nightPlayerFoot(n,p,project,scale),paw=!moving&&n.paw>.28;",
           "const injured=n.hitUntil>n.time,moving=n.at!==n.next,bp=nightPlayerFoot(n,p,project,scale);")
    change("const actionAge=skill?Math.max(0,(.7-(n.skillUntil-n.time))*1000):paw?Math.max(0,(.7-n.paw)*1000):undefined;",
           "const {pose:nightPose,actionAge}=nightActionPresentation.appearance(n,motionSheetReady(images.catMotion41));")
    change("body(n.kind,injured?3:skill||paw?2:moving?1:0,bp.x,bp.y,catSize,lastNightFace,moving,",
           "body(n.kind,nightPose,bp.x,bp.y,catSize,lastNightFace,moving,")
    return module+"\n"+src
