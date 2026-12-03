"""Exact 11gdrpmf -> 11gdrpmfr district rail, no world/rules change."""
import hashlib
BASE='b0064dc86ec53b50a5264ff61399884912573a7aa0c2fa374081fdc609d37f00'
FINAL='055544d2c52839855fc424b7337b0401f6e9cd41b1ca2e5ac798b8cc6710f234'
EDITS=[
  [
    "const view=mapViews[viewKey(kind)];overviewCamera(top,bottom,kind);const fit=mapGeometry44().bounds,low=Math.min(360/(fit.r-fit.l),(exitMapBottom(kind,bottom)-top)/(fit.b-fit.t));\n  const y=bottom-43,start=buttons.length;panel(203,y-2,151,42,'rgba(33,49,39,.84)',9);",
    "const view=mapViews[viewKey(kind)],project=overviewCamera(top,bottom,kind);const fit=mapGeometry44().bounds,low=Math.min(360/(fit.r-fit.l),(exitMapBottom(kind,bottom)-top)/(fit.b-fit.t));\n  const district=page==='district',lift=district&&view.mode==='fit'&&project({x:fit.l,y:fit.b}).y<=bottom-53?6:0;\n  const y=bottom-43-lift,start=buttons.length;panel(203,y-2,151,42+lift,'rgba(33,49,39,.84)',9);"
  ],
  [
    "sceneControl(207,y,41,38,'−'",
    "sceneControl(207,y,district?45:41,38+lift,'−'"
  ],
  [
    "sceneControl(251,y,56,38,view.mode",
    "sceneControl(district?255:251,y,district?47:56,38+lift,view.mode"
  ],
  [
    "sceneControl(310,y,41,38,'＋'",
    "sceneControl(district?305:310,y,district?46:41,38+lift,'＋'"
  ],
  [
    "if(y<top||y>=bottom||x>=203&&y>=bottom-45)return null;",
    "const railTop=page==='district'&&mapViews.def.mode==='fit'&&buttons[0]?.x===203&&buttons[0].y===bottom-51?bottom-51:bottom-45;\n  if(y<top||y>=bottom||x>=203&&y>=railTop)return null;"
  ]
]
def sha(s):return hashlib.sha256(s.encode('utf-8')).hexdigest()
def adapt_screen(old):
    if sha(old)!=BASE:raise ValueError('Exact 11gdrpmf screen required')
    for prior,next in EDITS:
        if old.count(prior)!=1:raise ValueError('Rail anchor not unique')
        old=old.replace(prior,next,1)
    if sha(old)!=FINAL:raise ValueError('Unexpected rail screen')
    return old
