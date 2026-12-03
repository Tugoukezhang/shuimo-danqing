"""Two narrowly anchored presentation edits, exact Stage4 screen only."""
from hashlib import sha256
BASE_SHA='7cee8b97974abf0dd0cbe8860ad717c090483c688ba29a4fd380e1e0feacd3bd'
def adapt_screen(src,module_source):
 if sha256(src.encode()).hexdigest()!=BASE_SHA:raise ValueError('Unexpected locked Stage4 screen')
 def change(a,b):
  nonlocal src
  if src.count(a)!=1:raise ValueError('Night skill anchor mismatch: '+a[:90])
  src=src.replace(a,b,1)
 change("  nightAction(8,height-57,111,52,n.cd?'技能冷却':ability,()=>{", "  const skillQuote=KitchenNightSkillReason.realtime(n,skillSpec[1],ability,R,p,worlds);\n  nightAction(8,height-57,111,52,skillQuote.label,()=>{")
 change("},{primary:true,disabled:!!n.cd,note:n.cd?Math.ceil(n.cd)+'秒':'技能'});", "},{primary:true,disabled:skillQuote.disabled,note:skillQuote.note});")
 change("button(186,477,162,46,a.cooldown?'技能冷却 '+a.cooldown+'步':(quickNightLabels46[R.cats.indexOf(a.kind)]||'使用专属技能'),", "button(186,477,162,46,KitchenNightSkillReason.quick(a,quickNightLabels46[R.cats.indexOf(a.kind)]||'使用专属技能'),")
 return module_source+'\n'+src
