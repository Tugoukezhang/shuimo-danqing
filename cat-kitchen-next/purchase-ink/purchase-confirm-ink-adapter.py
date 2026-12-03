"""Exact 11gdr screen-only purchase confirmation palette; no touch or layout edits."""
from hashlib import sha256
BASE='ed2023ca505374ddd2d9c393b0e7b97c557f9a5680538213c1c29f890b6855f5'
def adapt_screen(s,source):
    if sha256(s.encode()).hexdigest()!=BASE:raise ValueError('Exact 11gdr screen required')
    def change(a,b):
        nonlocal s
        if s.count(a)!=1:raise ValueError('Purchase confirmation anchor: '+a[:100])
        s=s.replace(a,b,1)
    change('function sceneControl(x,y,w,h,label,fn,{iconId=-1,guardian=-1,primary=false,disabled=false,quiet=false,tray=false,compact=false}={}){',
           'function sceneControl(x,y,w,h,label,fn,{iconId=-1,guardian=-1,primary=false,disabled=false,quiet=false,tray=false,compact=false,purchaseConfirm=false}={}){')
    change("  if(tray){\n   const bg=disabled?'#506052':primary?'#66815b':quiet?'#415f4a':'#e6dabc',\n    fg=disabled?'#c3c6b0':primary||quiet?'#fff3d7':'#344d3d';",
           "  if(tray){\n   const payment=purchaseConfirm&&primary?KitchenPurchaseConfirmInk.forState(disabled):null;\n   const bg=payment?payment.bg:disabled?'#506052':primary?'#66815b':quiet?'#415f4a':'#e6dabc',\n    fg=payment?payment.fg:disabled?'#c3c6b0':primary||quiet?'#fff3d7':'#344d3d';")
    change("panel(x+8,y+h-5,w-16,1,primary?'#c6c487':disabled?'#697563':'rgba(132,108,63,.28)',1);",
           "panel(x+8,y+h-5,w-16,1,payment?payment.line:primary?'#c6c487':disabled?'#697563':'rgba(132,108,63,.28)',1);")
    change("{primary:row.primary,disabled:row.disabled,quiet:row.quiet});continue;}",
           "{primary:row.primary,disabled:row.disabled,quiet:row.quiet,purchaseConfirm:row.key==='buy'});continue;}")
    # Fallback quote layout uses exactly the same existing transactional CTA.
    for y in (184,118):
        a=f"trayControl(inner,y+{y},width,50,commerceHud.payLabel(q),doBuy,{{primary:true,disabled:!q.allowed}});"
        b=f"trayControl(inner,y+{y},width,50,commerceHud.payLabel(q),doBuy,{{primary:true,disabled:!q.allowed,purchaseConfirm:true}});"
        change(a,b)
    return source+'\n'+s
