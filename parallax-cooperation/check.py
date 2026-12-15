"""Regenerate numerical data, check PDF structure and compare the movie to a fresh replay."""
import subprocess
import sys
import hashlib
from pathlib import Path
import cv2
import numpy as np
import networkx
import scipy
import reportlab
import imageio_ffmpeg
import PIL
import pypdf

def digest(p):
    return hashlib.sha256(Path(p).read_bytes()).digest()

if not __debug__:
    raise RuntimeError("Run with assertions enabled.")
assert Path.cwd().resolve()==Path(__file__).resolve().parent
logs=['initial.txt','exchanges.csv','four-initial.txt','four-exchanges.csv']
before=[digest(f) for f in logs]
log=['COOPERATION / finite checks and replay','Python '+sys.version.split()[0],
     *(k.__name__+' '+k.__version__ for k in (np,networkx,scipy,cv2,reportlab,imageio_ffmpeg,PIL,pypdf)),'']
for name in ('reference/verify.py','reference/threshold.py','cooperation.py','incidence.py','four.py','closed.py','experiment.py'):
    lines=subprocess.check_output([sys.executable,name],encoding='utf8').strip()
    log.extend(['> python '+name,lines,''])
    print(name,lines.splitlines()[-1][:90],flush=True)
assert [digest(f) for f in logs]==before
log.append('Both initial gap sets and both event logs matched the saved files byte for byte.')
r=pypdf.PdfReader('output/pdf/Cooperation.pdf')
assert len(r.pages)==len(r.outline)==18 and all(len(p.extract_text())>450 and '\ufffd' not in p.extract_text() for p in r.pages)
from film import single,run
sample={i:single(i/287) for i in (0,131,138,201,287)}
idx=[0,88,240,431]
sample.update({288+i:img for i,img in zip(idx,run(np.linspace(0,70,432)[idx]))})
cap=cv2.VideoCapture('Cooperation.mp4')
assert cap.get(cv2.CAP_PROP_FPS)==24
for i in range(720):
    ok,f=cap.read()
    assert ok and f.shape==(1000,1600,3)
    if i in sample:
        mae=float(cv2.absdiff(f,cv2.cvtColor(np.asarray(sample[i]),cv2.COLOR_RGB2BGR)).mean())
        assert mae<5,mae
        log.append(f'Frame {i} mean RGB error vs replay {mae:.3f}')
assert not cap.read()[0]
cap.release()
log.extend(['All 720 frames decoded at 1600 x 1000, 24 fps, 30 seconds.','18 PDF pages and bookmarks checked.','The finite checks do not independently establish the infinite arguments.'])
Path('results.txt').write_text('\n'.join(log)+'\n',encoding='utf8',newline='\n')
print(log[-3:])
