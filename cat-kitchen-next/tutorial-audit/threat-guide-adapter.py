"""Exact first ordinary threat guidance; preserves threat text and rules."""
import hashlib
BASE='509a77994caefbd8dca1b2def8911c66fa1786996666353d40ed87e1b2c2a2df'
FINAL='5a1ef5889b596694bb11f08f57d6afd6031d1e0e4abc5c23ffd5dc283d8a9a50'
EDITS=[
  [
    "function sceneHint(r=null,foe=null,lobby=false){",
    "function sceneHint(r=null,foe=null,lobby=false,firstGuideTargets=[]){"
  ],
  [
    "function workshop(){",
    "function workshop(){\n  const firstGuideTargets=[];"
  ],
  [
    "openSceneDrawer(items[j]?'device':'build',j);}});}",
    "openSceneDrawer(items[j]?'device':'build',j);}});if(guide&&x>=0&&x<360&&y>=sceneTop&&y<sceneBottom)firstGuideTargets.push({slot:j,x,y,button:buttons.at(-1)});}"
  ],
  [
    "  sceneHint(r,foe);",
    "  sceneHint(r,foe,false,firstGuideTargets);"
  ],
  [
    "  panel(0,top,360,base-top,urgent?'#754a36':'#354c3d',1);",
    "  // Preserve the exact ordinary threat line and leave emergencies/forecast/feedback alone.\n  // Only append an action when it corresponds to a real first-build target or UI path.\n  if(page==='workshop'&&teach&&foe&&!urgent&&!feedback&&!scenePaused&&r?.door&&r.hp>=25&&\n     !(trail&&R.trailTravelling(s))&&hint===foe.kind+' · '+(foe.walk?'沿走廊接近 '+foe.walk+'秒':foe.inside?'进入厨房':'正在攻击')){\n   const opts=firstBuildGuide.recommended(s,room),d=sceneDrawer;\n   const cheapest=qs=>qs.reduce((a,b)=>!a||b.price<a.price?b:a,null);\n   const shortage=q=>'喷'+q.price+'粮 差'+q.shortfall+' · 等产粮';\n   const cell=q=>q.nearDoor?'点金边':'点金格';\n   let next=null;\n   if(!d){\n    const visible=opts.filter(q=>firstGuideTargets.some(t=>t.slot===q.slot&&inputGuardStage3.pick(buttons,t.x,t.y)===t.button));\n    const q=cheapest(visible);\n    if(q)next=q.shortfall?shortage(q):cell(q)+' · 喷'+q.price+'粮'+(visible.some(v=>v.price!==q.price)?'起':'');\n   }else if(d.kind==='build'&&d.room===room&&r.slots[d.slot]===null&&opts.length){\n    const selected=opts.find(q=>q.slot===d.slot&&guide==='build'),q=selected||cheapest(opts);\n    if(!selected)next=d.quoteType?'返回列表→关闭':'关闭→'+cell(q);\n    else if(d.quoteType==='spray'){\n     const quote=commerceHud.quote(s,room,d.slot,'spray');\n     if(quote)next=q.shortfall?shortage(q):quote.allowed?'建造'+q.price+'粮':null;\n    }else if(d.quoteType)next='返回列表';\n    else if(!showGroups&&Object.keys(R.devices).filter(k=>R.categories[groupName]?.includes(k)).slice(shelf*3,shelf*3+3).includes('spray'))\n     next=q.shortfall?shortage(q):'点喷水器 · '+q.price+'粮';\n    else next='关闭→'+cell(q);\n   }\n   if(next){\n    const line=hint+' · '+next;\n    g.save();g.font='650 13px sans-serif';const fits=g.measureText(line).width<=315;g.restore();\n    if(fits)hint=line;\n   }\n  }\n  panel(0,top,360,base-top,urgent?'#754a36':'#354c3d',1);"
  ]
]
def sha(s):return hashlib.sha256(s.encode('utf-8')).hexdigest()
def adapt_screen(old):
    if sha(old)!=BASE:raise ValueError('Exact 11gdrpmfrwhetmt required')
    for anchor,replacement in EDITS:
        if old.count(anchor)!=1:raise ValueError('Threat hint anchor mismatch')
        old=old.replace(anchor,replacement,1)
    if sha(old)!=FINAL:raise ValueError('Unexpected threat hint checkpoint')
    return old
