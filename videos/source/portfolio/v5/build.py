# Wraps each parts/NN-name.html body in the shared UNiLENZ window, then renders 1600x900 JPGs.
# Usage: python3 build.py   (needs node + playwright; shot.js path passed via SHOT env)
import os, subprocess, glob
from PIL import Image
D=os.path.dirname(os.path.abspath(__file__))
TABS=['Devices','Edge','Data','Applications','Command centre']
for f in sorted(glob.glob(D+'/parts/*.html')):
    n=os.path.basename(f)[:-5]; k=int(n[:2])
    tabs=''.join(f'<span class="{"on" if i+1==k else ""}"><b>0{i+1}</b>{t}</span>' for i,t in enumerate(TABS))
    html=f'''<!DOCTYPE html><html><head><meta charset="utf-8">
<link href="https://fonts.googleapis.com/css2?family=Titillium+Web:wght@300;400;600;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="base.css"></head><body><div class="grid"></div>
<div class="win"><div class="bar"><div class="brand"><i></i>UNiLENZ</div><div class="tabs">{tabs}</div><div class="live">● Live</div></div>
<div class="body">{open(f).read()}</div></div></body></html>'''
    out=f'{D}/{n}.html'; open(out,'w').write(html)
    png=f'{D}/{n}@2x.png'
    subprocess.run(['node',os.environ['SHOT'],out,png],check=True)
    Image.open(png).convert('RGB').resize((1600,900),Image.LANCZOS).save(f'{D}/{n}.jpg',quality=86,optimize=True,progressive=True)
    os.remove(png); print(n)
