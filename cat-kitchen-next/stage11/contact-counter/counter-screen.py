"""Exact Stage10 small ground contact cues only, screen observer."""
from hashlib import sha256
BASE='75e192607a29e953570ecad333a9190b51198891e5beb634abe1eada147fc897'
def adapt_screen(old,source,expectedSHA=BASE):
    assert sha256(old.encode()).hexdigest()==expectedSHA
    s=old
    def once(a,b):
        nonlocal s
        assert s.count(a)==1,(a,s.count(a))
        s=s.replace(a,b,1)
    once(' const shotContact=KitchenShotContact.create();',' const shotContact=KitchenShotContact.create();\n const counterFeedback11=KitchenCounterFeedback11.create();')
    once('frostState.releaseFlightWait(s);defenseClock.reset(s);','frostState.releaseFlightWait(s);counterFeedback11.clear();defenseClock.reset(s);')
    once(' genShot.contactResultMeta=(actor,mark,detail)=>{',' genShot.counterContactResultMeta=detail=>{if(page===\'workshop\'||page===\'district\')counterFeedback11.receive(s,detail,defenseClock.now(),KitchenImpactLead.CONTACT_MS);};\n genShot.contactResultMeta=(actor,mark,detail)=>{')
    once('  // Ground frost under every cat body; no overdraw of another cat\'s silhouette.', '''  // Counter cue uses the actual contact actor and installed source, ground-only.
  const counterLocal11=page==='workshop',counterVisible11=p=>p.x>=6&&p.x<=354&&p.y>=sceneTop+4&&p.y<=sceneBottom-4;
  for(const e of counterFeedback11.visible(s,defenseClock.now())){
   if(counterLocal11&&e.detail.room!==room||!cats.includes(e.actor))continue;
   const target=project(stagedFoot48(e.actor));
   if(!counterVisible11(target))continue;
   if(e.slot!==null){
    const r=s.rooms[e.detail.room],w=worlds[e.detail.room],cell=r?.floor[e.slot];
    if(w&&Number.isInteger(cell)){const src=project(w.cell(cell));if(counterVisible11(src)&&Math.hypot(src.x-target.x,src.y-target.y)>12)KitchenCounterFeedback11.ink(g,src.x,src.y,e.age,true);}
   }
   KitchenCounterFeedback11.ink(g,target.x,target.y,e.age,false);
  }
  // Ground frost under every cat body; no overdraw of another cat's silhouette.''')
    return source+'\n'+s
