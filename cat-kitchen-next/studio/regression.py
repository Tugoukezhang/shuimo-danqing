"""Execute original H5 entry and seven reference paths against the new immutable renderer.
Use the same private local fixtures as qa/playtest-combined.py. Saves and raw test
logs stay on the tester's computer. No visual, media or session data are exported.
"""
import sys
from pathlib import Path
sys.dont_write_bytecode=True
D=Path(__file__).resolve().parents[1]
def change(a,b):
 global source
 if source.count(a)!=1:raise ValueError(a[:80])
 source=source.replace(a,b)
if '--entry' in sys.argv:
 sys.argv.remove('--entry')
 test=D/'qa/playtest-entry.py'
 source=test.read_text(encoding='utf8').split('# Essential actual rollback entries')[0]
 change("default=8782","default=8783")
 change("['--stage','playtest-20261204'","['--stage','studio-20261212'")
 change("L['STAGE_ALIASES']['playtest-20261204']","'studio-20261212'")
 change("assert alias['requestedStage']=='playtest-20261204'","assert alias['stage']=='studio-20261212'")
else:
 test=D/'qa/playtest-combined.py'
 source=test.read_text(encoding='utf8')
 change("stage='11gdrpmfrwhetmtavr';alias='playtest-20261204'\nassert L['STAGE_ALIASES'][alias]==stage","stage='studio-20261212'\nassert L['STAGE_ALIASES']['playtest-20261204']=='11gdrpmfrwhetmtavr'")
 # Detect the new paint in the locked page. The terminal moment, legal-history
 # fixture, actor check and all timing/guard assertions are unchanged.
 change("body=drivers[phase]",'''body=drivers[phase]
 if phase=='terminal':
  at="p=C/'release/terminal-release-qa.py';s=p.read_text()"
  paint=";s=s.replace('rgba(30, 45, 35, 0.7)','rgba(10, 28, 33, 0.76)').replace('rgba(164, 218, 234, 0.42)','#164e68').replace('rgba(169, 223, 235, 0.42)','#394e85')"
  body=one(body,at,at+paint)''')
 if '--after-natural' in sys.argv:
  sys.argv.remove('--after-natural')
  change("for phase in ('natural','terminal','night','flow'):","for phase in ('terminal','night','flow'):")
 change('settlement-audit/assemble-chapter-reward.py','studio/assemble.py')
 change("BASE,C,C/'settlement-audit'","BASE,C,C/'studio'")
 source=source.replace("'playtest-'+stem+","'studio-'+stem+").replace('playtest-natural-check','studio-natural-check').replace('playtest-quick-check','studio-quick-check').replace('playtest-flow-check','studio-flow-check')
 source=source.replace("'studio-'+stem+'-check.jsonl'","'studio-'+stem+('-paint-check.jsonl' if stem=='terminal' else '-check.jsonl')")
exec(compile(source,str(test),'exec'),dict(__name__='__main__',__file__=str(test)))
