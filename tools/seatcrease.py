"""seatcrease.py STATE... : close every seat flag (skin or hole) that tools/seat_check.py --basic reports in rows 44-54,
in the layer it names, with the colour of the nearest cloth pixel of that layer (same row first, then the rows above and
below). For kneeling frames where the hip crease shows 1-3 px of skin between the belt and the thigh
(Christopher 2026-12-23: "check the seat in all proposals"). Cell = 64 px sheets; run before tools/widen.py."""
import sys, re, subprocess
from PIL import Image
R = '/home/claude/astro-fighters-playtest/'; D = R + 'production/source/characters/anim/male/'
ROWS = {'E': 0, 'W': 1, 'S': 2, 'N': 3}
for s in sys.argv[1:]:
    total = 0
    for _ in range(3):
        out = subprocess.run(['python3', 'tools/seat_check.py', s, '44', '54', '--basic'], cwd=R, capture_output=True, text=True).stdout
        fixes = {}
        for line in out.splitlines():
            m = re.match(rf'SEAT {s} (\S+) frame (\d+) (\w):(.*)', line)
            if not m: continue
            for p in m.group(4).split():
                if '@' in p: x, y = map(int, p.split('@')[1].split(',')); fixes.setdefault(m.group(1), []).append((int(m.group(2)), ROWS[m.group(3)], x, y))
        if not fixes: break
        for lay, pts in fixes.items():
            path = D + s + '/' + lay + '.png'; im = Image.open(path).convert('RGBA'); px = im.load()
            for f, r, x, y in pts:
                X, Y = f * 64 + x, r * 64 + y
                for dx, dy in [(-1, 0), (1, 0), (0, -1), (0, 1), (-2, 0), (2, 0), (-1, -1), (1, -1), (-1, 1), (1, 1), (0, -2), (0, 2)]:
                    if f * 64 <= X + dx < f * 64 + 64 and 0 <= Y + dy < im.height and px[X + dx, Y + dy][3] > 0 and px[X + dx, Y + dy][:3] != (0, 0, 0):
                        px[X, Y] = px[X + dx, Y + dy]; total += 1; break
            im.save(path)
    print(s, total)
