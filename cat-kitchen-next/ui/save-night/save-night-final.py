"""Only the three final representative native-touch checks. Requires exact
screen/rules/host/native/entry SHA and stage3 checkout; no media output."""
import sys,runpy
from pathlib import Path
p=Path(__file__).with_name('save-night-browser.py')
sys.argv=[str(p),*sys.argv[1:],'--final-representative']
runpy.run_path(str(p),run_name='__main__')
