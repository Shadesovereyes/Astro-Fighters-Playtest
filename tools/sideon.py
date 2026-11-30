"""Side-on lying frames for log rolls (Christopher 2026-11-30, Reversal "a roll towards the camera"): the rig's
bodyRotation skips frontal views, so a body lying on its side (front or back to the camera) is made here after
rendering: the frontal S (front) or N (back) cell of a source state is turned a quarter turn, ground-snapped and
pasted into the target state's frame on every layer (all layers take the same mapping, so they stay registered).
The cell is authored for the row named in 'row' and mirrored into the other row.
usage: python3 -I sideon.py   (run after character-posed.mjs renders the states listed in JOBS)"""
import sys
from PIL import Image
D = '/home/user/astro-fighters-playtest/production/source/characters/anim/male/'
F = 64
#  state, frame, row authored, source state, source view, source frame, turn ('cw' head to the right), dx, dy
JOBS = [
    ('sideControlReversal', 6, 'W', 'guard', 'S', 0, 'cw', 2, 0),      # the roller on its side, front to the camera
    ('sideControlReversalHit', 7, 'E', 'guard', 'N', 0, 'cw', -2, 0),  # the rolled fighter on its side, back to the camera
    ('mountTakeTheBackHit', 5, 'W', 'guard', 'S', 0, 'cw', 0, 0),
    ('mountUpa', 5, 'W', 'guard', 'S', 0, 'cw', 2, 0),               # the escapee on its side rolling after him, front to the camera
    ('mountUpaHit', 6, 'E', 'guard', 'N', 0, 'cw', -2, 0),           # the bucked mounter on its side, back to the camera      # the mounted fighter turning away onto the side, front to the camera
]
SRC_ROWS = ['S', 'E', 'N', 'W']
def run():
    import os
    only = set(sys.argv[1:])
    for st, k, row, src, view, sk, turn, dx, dy in JOBS:
        if only and st not in only: continue
        rows = ['E', 'W']
        sr = SRC_ROWS.index(view)
        body = Image.open(D + src + '/body.png').convert('RGBA').crop((sk * F, sr * F, sk * F + F, sr * F + F))
        rot = (lambda im: im.transpose(Image.ROTATE_270)) if turn == 'cw' else (lambda im: im.transpose(Image.ROTATE_90))
        b = rot(body); bb = b.getbbox()
        sx = 32 - (bb[0] + bb[2]) // 2 + dx; sy = (F - 1) - (bb[3] - 1) + dy
        for name in sorted(os.listdir(D + st)):
            if not name.endswith('.png'): continue
            sp = D + src + '/' + name
            if not os.path.exists(sp): continue
            dst = Image.open(D + st + '/' + name).convert('RGBA')
            cell = rot(Image.open(sp).convert('RGBA').crop((sk * F, sr * F, sk * F + F, sr * F + F)))
            placed = Image.new('RGBA', (F, F)); placed.paste(cell, (sx, sy))
            for r in rows:
                c = placed if r == row else placed.transpose(Image.FLIP_LEFT_RIGHT)
                ri = rows.index(r)
                dst.paste(Image.new('RGBA', (F, F)), (k * F, ri * F)); dst.paste(c, (k * F, ri * F))
            dst.save(D + st + '/' + name)
        print(st, k, view, 'ok')
if __name__ == '__main__':
    run()
