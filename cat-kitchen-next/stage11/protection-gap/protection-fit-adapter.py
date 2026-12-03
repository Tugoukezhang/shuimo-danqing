"""Stage10 exact screen independent fit remainder; preserve the existing
inline critical shield and attempt only omitted passive positive tokens.
The same existing bounded placement/clip/obstacle function is used once."""
import hashlib,json
BASE='75e192607a29e953570ecad333a9190b51198891e5beb634abe1eada147fc897'
ANCHOR="if(fallback.length){KitchenProtectionState.paintInline(g,fallback);occupied.push(...fallback.map(v=>v.rect));}"
ADD="""
    if(fallback.some(v=>v.kind==='shield')){
     const shown=new Set(fallback.map(v=>v.kind)),remainder=tokens.filter(v=>!shown.has(v.kind));
     if(remainder.length&&remainder.every(v=>v.kind==='buffer'||v.kind==='valve')){
      g.font='600 12px sans-serif';
      const rest=KitchenProtectionState.place(remainder,[a.x,a.y,b.x-a.x,b.y-a.y],clip,occupied,t=>g.measureText(t).width);
      if(rest){KitchenProtectionState.paint(g,rest,panel);occupied.push(rest.rect);}
     }
    }"""
def adapt_screen(old,source,expectedSHA=BASE):
    assert expectedSHA==BASE and hashlib.sha256(old.encode()).hexdigest()==BASE
    assert json.loads(source)=={'schema':1,'baseScreenSHA256':BASE,'anchor':ANCHOR,'addition':ADD}
    assert old.count(ANCHOR)==1
    return old.replace(ANCHOR,ANCHOR+ADD,1)
