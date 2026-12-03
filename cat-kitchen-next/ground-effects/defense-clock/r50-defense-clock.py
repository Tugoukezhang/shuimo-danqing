"""Exact Stage6 defense-only clock adapter. Pure source, no media writes."""
import hashlib
BASE='1518d9c41f9eac01e6410f8005646763339bb8b3855efa4bd4eb5b903c5b9fea'
def adapt_screen(old,source,expectedSHA=BASE):
    assert hashlib.sha256(old.encode()).hexdigest()==expectedSHA
    s=old
    def once(a,b):
        nonlocal s
        assert s.count(a)==1,(a,s.count(a))
        s=s.replace(a,b,1)
    once("const cueTimes=new Map(),effects=[],flights=[],recoil=new Map();let guardianFlash=null;",
         """const cueTimes=new Map(),effects=[],flights=[],recoil=new Map();let guardianFlash=null;
  const defenseClock=KitchenDefenseClock.create(s);
  const effectTime=domain=>domain==='def'?defenseClock.now():phase;
  const recoilTime=key=>key.startsWith('def')?defenseClock.now():phase;
  function clearDefenseEffects(){
   flights.length=0;for(let i=effects.length-1;i>=0;i--)if(effects[i].domain==='def')effects.splice(i,1);
   for(const key of recoil.keys())if(key.startsWith('def'))recoil.delete(key);
   guardianFlash=null;defenseClock.reset(s);
  }""")
    once("const at=phase+delay;if(effects.some(e=>", "const at=effectTime(domain)+delay;if(effects.some(e=>")
    once("for(const e of effects.filter(v=>v.domain===domain&&(onlyRoom<0||v.roomId===onlyRoom)&&phase>=v.at&&phase-v.at<560).slice(-8)){\n   const pt=project(e.point);spriteFX(e.cell,pt.x,pt.y,size*e.gain,(phase-e.at)/560);",
         "const effectNow=effectTime(domain);\n   for(const e of effects.filter(v=>v.domain===domain&&(onlyRoom<0||v.roomId===onlyRoom)&&effectNow>=v.at&&effectNow-v.at<560).slice(-8)){\n   const pt=project(e.point);spriteFX(e.cell,pt.x,pt.y,size*e.gain,(effectNow-e.at)/560);")
    once("const t=(phase-k.at)/260,beat=", "const t=(recoilTime(key)-k.at)/260,beat=")
    once("const aim=recoil.get(key),recent=aim&&phase-aim.at<960;", "const aim=recoil.get(key),recent=aim&&recoilTime(key)-aim.at<960;")
    once("const elapsed=phase-f.at,t=elapsed/f.duration;", "const elapsed=defenseClock.now()-f.at,t=elapsed/f.duration;")
    once("recoil.set('def'+event.room+'/'+j,{at:phase+delay", "recoil.set('def'+event.room+'/'+j,{at:defenseClock.now()+delay")
    once("ice:type==='ice',at:phase+delay,duration", "ice:type==='ice',at:defenseClock.now()+delay,duration")
    once("guardianFlash={room:i,kind,at:phase};", "guardianFlash={room:i,kind,at:defenseClock.now()};")
    once("const t=(phase-guardianFlash.at)/950;", "const t=(defenseClock.now()-guardianFlash.at)/950;")
    once("for(const v of effects.filter(v=>v.domain==='def'&&v.roomId===room&&phase>=v.at&&phase-v.at<560).slice(-3)){",
         "const effectNow=effectTime('def');\n   for(const v of effects.filter(v=>v.domain==='def'&&v.roomId===room&&effectNow>=v.at&&effectNow-v.at<560).slice(-3)){")
    once("spriteFX(v.cell,x,253,48*v.gain,(phase-v.at)/560);","spriteFX(v.cell,x,253,48*v.gain,(effectNow-v.at)/560);")
    # Leaving combat/menu destroys presentation. Returning from legacy guardian
    # page preserves a genuinely just-cast effect; all old effects were drained
    # when first leaving the active stage. New state identity is always reset.
    once("const running=['workshop','district','live'];if(!running.includes(page)||!running.includes(p)){",
         "const running=['workshop','district','live'];if(!defenseClock.bound(s)||!running.includes(p)&&!(p==='ending'&&running.includes(page)))clearDefenseEffects();if(!running.includes(page)||!running.includes(p)){")
    once("phase=now;syncLayout();", "phase=now;if(!defenseClock.bound(s))clearDefenseEffects();syncLayout();")
    # The exact same step that was used for rule clock, with no additional
    # mutation to the rule time or beat cadence.
    once("clock+=Math.min(250,Math.max(0,now-last));if(clock>=1000)",
         "const defenseStep=Math.min(250,Math.max(0,now-last));clock+=defenseStep;if(s.status==='live')defenseClock.advance(defenseStep);if(clock>=1000)")
    once("KitchenTerminalImpactLink.actualFlights(flights,terminalShotResults,s.t),",
         "KitchenTerminalImpactLink.actualFlights(flights,terminalShotResults,s.t).map(f=>defenseClock.wallFlight(f,now)),")
    once("go('ending');}}}\n  if(page==='ending'){const beat=terminalTail.sample(now);if(beat)clock=beat.elapsed;}else terminalTail.clear();",
         "defenseClock.beginTail();go('ending');}}}\n  if(page==='ending'){const beat=terminalTail.sample(now);if(beat)clock=beat.elapsed;if(beat?.active)defenseClock.tail(beat.elapsed);else clearDefenseEffects();}else terminalTail.clear();")
    once("hide(){gesture=null;stopAudio();terminalTail.clear();", "hide(){gesture=null;stopAudio();terminalTail.clear();clearDefenseEffects();")
    return source+'\n'+s
