"""Remove single stray pixels: an opaque pixel in a layer with no 4-neighbour in the union of the figure layers
(body, arms, far-arm, male-*, hair, eyes) is cleared in that layer. usage: despeckle.py STATE"""
import sys, glob, os
import numpy as np
from PIL import Image
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), '../production/source/characters/anim/male/')
st = sys.argv[1]; P = D + st + '/'
look = [P + n + '.png' for n in ('body', 'arms', 'far-arm', 'male-gi', 'fade-hair', 'brown-eyes')]
L = {p: np.array(Image.open(p).convert('RGBA')) for p in look if os.path.exists(p)}
U = sum((a[:, :, 3] > 0).astype(int) for a in L.values()) > 0
n4 = np.zeros_like(U, dtype=int)
n4[1:] += U[:-1]; n4[:-1] += U[1:]; n4[:, 1:] += U[:, :-1]; n4[:, :-1] += U[:, 1:]
lone = U & (n4 == 0)
n = 0
for p, a in L.items():
    m = lone & (a[:, :, 3] > 0); n += int(m.sum()); a[m] = 0; Image.fromarray(a).save(p)
print(st, 'despeckled', n)
