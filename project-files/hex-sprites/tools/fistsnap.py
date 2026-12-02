import json, math
from PIL import Image
D = '/home/claude/astro-fighters-playtest/production/source/characters/anim/male/'
def fists(state, layer='arms'):
    """near-fist centre per frame: the end of the forearm from the arm bands, pushed along the forearm (forward fists reach ~3 px past the wrist),
    then the centroid of the rendered arm pixels within 2.5 px of it"""
    s = json.load(open(D + state + '.json')); im = Image.open(D + state + '/' + layer + '.png').convert('RGBA'); out = []
    for k in range(s['frames']):
        a = s['arms']['near'][k]; ua, fa = math.radians(a['angle']), math.radians(a['elbow']['angle'])
        sx = 32 + s['lean']['dx']['head'][k] * 0.5; sy = 23 + s['bob']['arms'][k]
        ex, ey = sx - 8 * math.sin(ua) - 7 * math.sin(fa), sy + 8 * math.cos(ua) + 7 * math.cos(fa)
        push = 3.5 if a.get('fistKind') == 'forward' else 1.5
        cx, cy = ex - push * math.sin(fa), ey + push * math.cos(fa)
        pts = [(x, y) for y in range(int(cy) - 3, int(cy) + 4) for x in range(int(cx) - 3, int(cx) + 4)
               if 0 <= x < 64 and 0 <= y < 64 and (x - cx) ** 2 + (y - cy) ** 2 <= 6.25 and im.getpixel((k * 64 + x, y))[3] == 255]
        out.append([round(sum(p[0] for p in pts) / len(pts)), round(sum(p[1] for p in pts) / len(pts))] if pts else [round(cx), round(cy)])
    return out
if __name__ == '__main__':
    import sys; print(fists(sys.argv[1]))
