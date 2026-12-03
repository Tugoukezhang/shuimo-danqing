"""Exact Stage3 presenter adapter; no chapter rule/edit, state marker or progression change."""
import hashlib
LOCK='2c0f778033857a213b95771c6015432c5458473b77d65f5dae780d8fe0bf6f8a'
def adapt_screen(screen,module_source):
 assert hashlib.sha256(screen.encode()).hexdigest()==LOCK,'stage3 screen lock mismatch'
 def swap(a,b):
  nonlocal screen
  assert screen.count(a)==1,a[:100]
  screen=screen.replace(a,b,1)
 # Keep actual preexisting urgency/action/tutorial logic and hit regions.
 swap("if(!urgent&&s.chapterRun&&!foe&&!feedback){const d=R.campaign[s.chapterRun.id];set(d.goal+' · '+Math.min(R.missionValue(s),d.target)+'/'+d.target,7);}",
      "if(!urgent&&s.chapterRun&&!feedback){const d=R.campaign[s.chapterRun.id],msg=KitchenChapterPresenter.progress(s,d,R.missionValue(s));if(msg)set(msg,7);}")
 # Settled scene is read-only; avoid showing contradictory defeat title behind card.
 swap("fitText(10,20,settledHUD.title,155,18,'#fff4da',700);",
      "const chapterResult=s.chapterRun?KitchenChapterPresenter.result(s,R.campaign[s.chapterRun.id],R.missionValue(s)):null;\n   fitText(10,20,chapterResult?.title||settledHUD.title,155,18,'#fff4da',700);")
 swap("const dawn=won&&!s.chapterRun&&s.trail?.winReason==='dawn',title=repel?'击退带头来猫':dawn?'守到天亮':won?'守住厨房了':'厨房失守';",
      "const chapterResult=s.chapterRun?KitchenChapterPresenter.result(s,R.campaign[s.chapterRun.id],R.missionValue(s)):null;\n  const dawn=won&&!s.chapterRun&&s.trail?.winReason==='dawn',title=chapterResult?.title||(repel?'击退带头来猫':dawn?'守到天亮':won?'守住厨房了':'厨房失守');")
 swap("const reason=!won&&travel?", "const reason=chapterResult?.reason||(!won&&travel?")
 swap("won&&arrived?'已迁灶守胜 · 旧灶设施留存':'';", "won&&arrived?'已迁灶守胜 · 旧灶设施留存':'');")
 swap("if(s.chapterRun)centerLabel(19,y+268,322,R.campaign[s.chapterRun.id].name+' · '+(won?'任务完成':'任务未完成'),14,'#53694c');",
      "if(chapterResult)centerLabel(19,y+268,322,chapterResult.summary,14,won?'#53694c':'#914b35');")
 return module_source+'\n'+screen
