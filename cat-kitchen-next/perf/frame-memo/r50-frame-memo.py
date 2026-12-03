"""Independent render-only experiment against exact Stage4 screen.
No old patch, host, rule, asset, or default manifest mutation."""
import hashlib
BASE='7cee8b97974abf0dd0cbe8860ad717c090483c688ba29a4fd380e1e0feacd3bd'
def adapt_screen(s,module_source):
    if hashlib.sha256(s.encode()).hexdigest()!=BASE:
        raise ValueError('Re-review render memo for a changed Stage4 screen')
    def edit(old,new):
        nonlocal s
        if s.count(old)!=1:raise ValueError('Frame memo anchor not unique: '+old[:96])
        s=s.replace(old,new,1)
    # The full original calculation stays untouched, only its function name
    # and default evaluation move into the public forwarding function.
    edit(" function stagedFoot48(c,f=Math.min(1,clock/1000)){",
         """ const renderGeometryMemo5=KitchenRenderMemoV1.create();
 function stagedFoot48(c,f=Math.min(1,clock/1000)){
  return renderGeometryMemo5.foot(c,f,stagedFootRaw5);
 }
 function stagedFootRaw5(c,f){""")
    edit(" function actorSize48(c,project){",
         """ function actorSize48(c,project){
  return renderGeometryMemo5.size(c,project,actorSizeRaw5);
 }
 function actorSizeRaw5(c,project){""")
    # AFTER all rule/shot/contact callbacks and terminal logic; BEFORE the
    # synchronous painter. End BEFORE scheduling the next frame, even on
    # a painter exception. No memo active on input or simulation entry.
    edit("  last=now;buttons=[];g.save();const v=env.viewport||",
         """  if(page==='workshop'||page==='district'||page==='ending')renderGeometryMemo5.begin();
  try{
  last=now;buttons=[];g.save();const v=env.viewport||""")
    edit("  g.restore();env.frame(draw);",
         "  g.restore();\n  }finally{renderGeometryMemo5.end();}\n  env.frame(draw);")
    return module_source+'\n'+s
