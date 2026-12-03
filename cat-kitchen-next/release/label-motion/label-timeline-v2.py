"""Repeat identical actual timeline observer, only switching the isolated V2 module."""
from pathlib import Path
import sys
p=Path(__file__).resolve().parent/'label-timeline-browser.py';s=p.read_text();a="(D/'label-motion.js').read_text()";assert s.count(a)==1;s=s.replace(a,"(D/'label-motion-v2.js').read_text()",1);sys.argv.append('--candidate');exec(compile(s,str(p),'exec'),{'__file__':str(p),'__name__':'__main__'})
