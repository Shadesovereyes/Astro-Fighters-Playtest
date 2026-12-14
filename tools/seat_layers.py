"""Outfit layers that clothe the seat: those covering >= 90% of the body in rows 44-54 of the standing clinchHold frame 0
(gi, the armours). Shorts, trunks and boots leave skin there by design, so seatfill.py / seat_check.py leave them alone."""
import glob
from PIL import Image
D = '/home/user/astro-fighters-playtest/production/source/characters/anim/male/'
def seat_layers():
    B = Image.open(D + 'clinchHold/body.png').convert('RGBA'); out = []
    for L in sorted(glob.glob(D + 'clinchHold/male-*.png')):
        G = Image.open(L).convert('RGBA')
        px = [(x, y) for y in range(44, 55) for x in range(64) if B.getpixel((x, y))[3]]
        if sum(bool(G.getpixel(p)[3]) for p in px) >= 0.9 * len(px): out.append(L.split('/')[-1])
    return out
