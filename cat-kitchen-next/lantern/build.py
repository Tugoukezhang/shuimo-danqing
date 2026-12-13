"""Build the standalone game from the previously published drawing library and the new game.
Run: python3 -B build.py   (any working directory). No archive or network input.
"""
from pathlib import Path
from hashlib import sha256
import subprocess
root=Path(__file__).resolve().parent
data=(root.parent/'supper/index.html').read_bytes().replace(b'\r\n',b'\n')
assert sha256(data).hexdigest()=='3991b1b2ed97a5a890fc91d56169b2497740b62d14125b965feb25c6ef70dda4'
art=data.decode().split('<script>\n',1)[1].split('const canvas=document.querySelector',1)[0].strip()
assert 'SupperBeats' in art and 'const canvas=' not in art
template=(root/'page.html').read_text(encoding='utf-8')
scripts=['pantry.js','cast.js','stage.js','table.js']
js='\n'.join([art]+[(root/f).read_text(encoding='utf-8') for f in scripts])
subprocess.run(['node','--check'],input=js,encoding='utf8',check=True)
assert template.count('/* PACK */')==1 and '</script' not in js
html=template.replace('/* PACK */',js).encode('utf8')
assert b'<script src' not in html and b'http:' not in html and b'https:' not in html and b'base64,' not in html
(root/'index.html').write_bytes(html)
print('index.html',len(html),sha256(html).hexdigest())
