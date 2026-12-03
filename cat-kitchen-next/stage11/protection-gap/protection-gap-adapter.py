"""Exact Stage10 screen-only status correction: a real zero-buffer jam
is inactive failed regeneration, not an active invulnerability shield."""
import json,hashlib
BASE='75e192607a29e953570ecad333a9190b51198891e5beb634abe1eada147fc897'
BEFORE="""  if(finitePositive(r.barrier)){
   const jammed=levels(r,'aegis')>0&&s.t<r.wardJammedUntil;
   out.push({kind:jammed?'jammed':'buffer',text:'缓冲'+r.barrier+(jammed?'停蓄':'')});
  }"""
AFTER="""  const jammed=levels(r,'aegis')>0&&s.t<r.wardJammedUntil;
  const stored=finitePositive(r.barrier)?r.barrier:0;
  if(stored||jammed)out.push({kind:jammed?'jammed':'buffer',text:'缓冲'+stored+(jammed?'停蓄':'')});"""
def adapt_screen(old,source,expectedSHA=BASE):
    assert expectedSHA==BASE and hashlib.sha256(old.encode()).hexdigest()==BASE
    assert json.loads(source)=={'schema':1,'baseScreenSHA256':BASE,'before':BEFORE,'after':AFTER}
    assert old.count(BEFORE)==1
    return old.replace(BEFORE,AFTER,1)
