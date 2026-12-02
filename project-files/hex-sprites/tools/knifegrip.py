import json, math, sys
from PIL import Image
D = '/home/claude/astro-fighters-playtest/production/source/characters/anim/male/'
def grips(state, blade):
    s = json.load(open(D + state + '.json')); n = s['frames']
    arms = Image.open(D + state + '/arms.png').convert('RGBA')
    out = []
    for k in range(n):
        a = s['arms']['near'][k]; ua = math.radians(a['angle']); fa = math.radians(a['elbow']['angle'])
        dy = s['bob']['arms'][k]; lx = s['lean']['dx']['head'][k] * 0.5
        x = 32 + lx - 8 * math.sin(ua) - 7 * math.sin(fa); y = 23 + dy + 8 * math.cos(ua) + 7 * math.cos(fa)
        best = None
        for yy in range(int(y) - 5, int(y) + 6):
            for xx in range(int(x) - 5, int(x) + 6):
                if 0 <= xx < 64 and 0 <= yy < 64 and arms.getpixel((k * 64 + xx, yy))[3] == 255:
                    d = (xx - x) ** 2 + (yy - y) ** 2
                    if best is None or d < best[0]: best = (d, xx, yy)
        g = [best[1], best[2]] if best else [round(x), round(y)]
        out.append({'grip': g, 'angle': blade[k], 'z': 'front'})
    s['weapons'] = [{'slot': 'main', 'layer': 'arms', 'items': ['tanto'], 'status': s['status'],
                     'rule': 'per frame: grip = pixel at the centre of the near fist (snapped to the rendered fist), angle = blade direction in degrees above the facing horizontal, z = depth slot',
                     'depthRule': 'front: drawn over body and clothing, under the arms layer (the fist closes over the hilt)', 'E': out, 'mirror': {'W': 'E'}}]
    json.dump(s, open(D + state + '.json', 'w'), indent=2); open(D + state + '.json', 'a').write('\n')
grips('clinchKnife', [60, 70, 0, 0, 0, 0, 0, 40, 60])
grips('clinchHeldKnife', [60, 70, 10, 25, 25, 10, 25, 40, 60])
print('grips ok')
