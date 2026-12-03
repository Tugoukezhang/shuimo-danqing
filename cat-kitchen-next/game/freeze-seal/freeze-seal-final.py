"""Exact final stage4 in-memory native touch three-case representative test.
Requires all component hashes; no original source or media output."""
import sys,runpy
from pathlib import Path
p=Path(__file__).with_name('freeze-seal-browser.py')
sys.argv=[str(p),*sys.argv[1:],'--final-representative']
runpy.run_path(str(p),run_name='__main__')
