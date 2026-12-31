"""cleanseat_wide.py STATE [SNAP] [DIR]: tools/cleanseat.py --turned on a state that is already in the 96 px draw cell. The seat is redrawn on
64 px crops and only the pixels it changed go back. SNAP = the ground drop of its ground-snapped frames (the renderer prints it: SNAP k n).
Used on the approved Side Control idles, 2026-12-30, so the carries v3.2 end on the same seat."""
import json, os, shutil, sys
from PIL import Image
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import cleanseat as C
if len(sys.argv) > 3: C.D = sys.argv[3]      # another sheet folder (the testbed's own copy, which also has the shorts and trunks)
st = sys.argv[1]; snap = int(sys.argv[2]) if len(sys.argv) > 2 else 0; T = '_seat64_' + st
spec = json.load(open(f'{C.D}/{st}.json')); N = spec['frames']; files = [l + '.png' for l in C.LOOKS + ['body'] if os.path.exists(f'{C.D}/{st}/{l}.png')]
box = [((k * 96 + 16, r * 96 + 32, k * 96 + 80, r * 96 + 96), (k * 64, r * 64)) for r in (0, 1) for k in range(N)]
os.makedirs(f'{C.D}/{T}'); shutil.copy(f'{C.D}/{st}.json', f'{C.D}/{T}.json'); old = {}
try:
    for f in files:
        im = Image.open(f'{C.D}/{st}/{f}').convert('RGBA'); o = Image.new('RGBA', (N * 64, 128))
        for b, at in box: o.paste(im.crop(b), at)
        o.save(f'{C.D}/{T}/{f}'); old[f] = np.array(o)
    C.main(T, True, {k: snap for k in range(N)} if snap else {})
    for f in files:
        new = np.array(Image.open(f'{C.D}/{T}/{f}').convert('RGBA')); im = np.array(Image.open(f'{C.D}/{st}/{f}').convert('RGBA'))
        for (x, y, _, _), (u, v) in box:
            a, b = old[f][v:v + 64, u:u + 64], new[v:v + 64, u:u + 64]; m = (a != b).any(2); im[y:y + 64, x:x + 64][m] = b[m]
        Image.fromarray(im).save(f'{C.D}/{st}/{f}')
finally:
    shutil.rmtree(f'{C.D}/{T}'); os.remove(f'{C.D}/{T}.json')
