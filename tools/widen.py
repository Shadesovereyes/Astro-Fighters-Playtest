"""Merge a state's sheets into its wide draw cell (Christopher 2026-12-15: lying and thrown fighters, Sign kit clips and
gap closers get a cell wider than 64 px, so big hair lying down is not cut flat and trails, after-images and onion
skins have room).

A spec with "cell": {"size": 96} renders (tools/character-posed.mjs) two sets of sheets: the 64 px frame in the state
folder, where every post tool (outline, despeckle, seat fill, gloves, onion skins, astro fx ...) keeps working
unchanged, and the whole cell in <state>/.wide/. Run this as the LAST step of a state's pipeline: each 64 px sheet is
placed in the cell at cellOrigin, unchanged, and only pixels outside the 64 px frame are taken from .wide/ (what the
64 px frame used to cut). Then animation.json gets the cell's frameSize, pivot and cellOrigin and .wide/ is removed.

Without a .wide/ render (an approved state widened in place) the sheets are only padded: every pixel stays where it
was relative to the pivot, and fx tools can draw into the new margin later.
A sheet that is already cell-sized is left as it is, so the tool can run again.

Usage: python3 tools/widen.py <state> [...] [--size 96]   (--size sets spec.cell for states that have none)
       python3 tools/widen.py --check <state> [...]       (every sheet cell-sized and animation.json consistent)
"""
import json, shutil, sys
from pathlib import Path
import numpy as np
from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
ANIM = ROOT / 'production/source/characters/anim/male'
FRAME = 64


def cell_of(spec):
    c = spec.get('cell') or {}
    size = c.get('size', FRAME)
    ox, oy = c.get('origin', [(size - FRAME) // 2, size - FRAME])
    return size, ox, oy


def widen(state, size=None):
    sp_path = ANIM / f'{state}.json'
    spec = json.loads(sp_path.read_text())
    if size and not spec.get('cell'):
        spec['cell'] = {'size': size}
        sp_path.write_text(json.dumps(spec, indent=2, ensure_ascii=False) + '\n')
    C, ox, oy = cell_of(spec)
    if C == FRAME: return f'{state}: no wide cell'
    d = ANIM / state
    anim = json.loads((d / 'animation.json').read_text())
    rows, F = len(anim['sheetLayout']['rows']), anim['frames']
    wide = d / '.wide'
    merged = padded = kept = recovered = 0
    for p in sorted(d.glob('*.png')):
        im = Image.open(p).convert('RGBA')
        if im.size == (F * C, rows * C): kept += 1; continue
        if im.size == (F * 128, rows * 128): continue   # a weapon sheet: its own 128 px frame (character-weapon.mjs), drawn by origin
        if im.size != (F * FRAME, rows * FRAME): raise SystemExit(f'{p}: {im.size} is neither the 64 px frame nor the {C} px cell sheet')
        a = np.array(im); out = np.zeros((rows * C, F * C, 4), np.uint8)
        src = np.array(Image.open(wide / p.name).convert('RGBA')) if (wide / p.name).exists() else None
        # post tools can reshape a sheet after the render (held impact frames, smear in-betweens): then the render no
        # longer lines up and the sheet is only padded
        if src is not None and src.shape != out.shape: src = None
        for r in range(rows):
            for k in range(F):
                Y, X = r * C, k * C
                cell = a[r * FRAME:(r + 1) * FRAME, k * FRAME:(k + 1) * FRAME]
                if src is not None:
                    s = src[Y:Y + C, X:X + C]; win = s[oy:oy + FRAME, ox:ox + FRAME, 3] > 0; mine = cell[..., 3] > 0
                    # a cell is recovered only where its render still matches the final 64 px frame (post tools touch
                    # a few pixels; a moved or swapped frame does not match) and the render reaches the frame edge
                    union = int((win | mine).sum())
                    if union and (win & mine).sum() / union >= 0.9:
                        out[Y:Y + C, X:X + C] = s
                        recovered += int((s[..., 3] > 0).sum() - win.sum())
                    out[Y:Y + C, X:X + C][oy:oy + FRAME, ox:ox + FRAME] = 0
                out[Y + oy:Y + oy + FRAME, X + ox:X + ox + FRAME] = cell
        Image.fromarray(out).save(p)
        if src is not None: merged += 1
        else: padded += 1
    anim['frameSize'] = [C, C]; anim['pivot'] = [32 + ox, 63 + oy]; anim['cellOrigin'] = [ox, oy]
    anim['cell'] = {'size': C, 'origin': [ox, oy], 'rule': 'wide draw cell (Christopher 2026-12-15): the 64 px frame sits at cellOrigin; a runtime draws the cell at (pivot origin - cellOrigin); tools/widen.py'}
    (d / 'animation.json').write_text(json.dumps(anim, indent=2, ensure_ascii=False) + '\n')
    if wide.exists(): shutil.rmtree(wide)
    return f'{state}: {C} px cell, {merged} merged, {padded} padded, {kept} already wide, {recovered} px recovered outside the 64 px frame'


def check(state):
    C, ox, oy = cell_of(json.loads((ANIM / f'{state}.json').read_text()))
    d = ANIM / state; anim = json.loads((d / 'animation.json').read_text())
    rows, F = len(anim['sheetLayout']['rows']), anim['frames']; bad = []
    if anim.get('frameSize') != [C, C] or (C != FRAME and anim.get('cellOrigin') != [ox, oy]): bad.append('animation.json frameSize/cellOrigin')
    bad += [p.name for p in d.glob('*.png') if Image.open(p).size not in ((F * C, rows * C), (F * 128, rows * 128))]
    if (d / '.wide').exists(): bad.append('.wide/ not merged')
    return bad


if __name__ == '__main__':
    args = sys.argv[1:]; size = None
    if '--size' in args: i = args.index('--size'); size = int(args[i + 1]); del args[i:i + 2]
    if args and args[0] == '--check':
        fails = {s: b for s in args[1:] if (b := check(s))}
        for s, b in fails.items(): print(f'{s}: {", ".join(b)}')
        sys.exit(1 if fails else 0)
    for s in args: print(widen(s, size))
