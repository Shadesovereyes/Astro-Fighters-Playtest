"""Front view for the carries (Fireman's Carry, Kata Guruma v3, 2026-12-30): under the load the thrower is side-on to the
man, so he faces the camera. This renders a helper state (carryFront: the approved karateHorseStance front view with carry arms)
and splices its S cells into the thrower's E/W rows; the man's roll frame is the approved earthWall back view turned a quarter.
usage: carry_front.py --build            write carryFront.json (then character-posed.mjs, stances.py --outline)
       carry_front.py --splice ROW       replace the frames named in carry_splice-ROW.json (64 px sheets, before widen.py)"""
import copy, json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from PIL import Image
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'production/source/characters/anim/male') + '/'
UP = lambda a, e, sc=1, at=7: (a, e, sc, 'up', at)
# screen left = R arm, screen right = L arm (S view). The man's head hangs on the left, his legs on the right.
WRAP = dict(R=UP(48, 32, .95), L=UP(-52, 178, .95))      # left hand keeps his arm down on the chest, right arm up round his thigh
ENTRY = dict(R=UP(120, 172, .95), L=UP(-50, -75, .95))    # left hand pulls his arm over, right hand going between his legs
DUMP = dict(R=UP(35, -20, .9), L=UP(-35, 20, .9))         # both hands guide him down over the front
# helper frame -> (karateHorseStance frame it stands on, arms, extra head drop, body drop)
FRAMES = [(1, WRAP, 0, 2), (3, ENTRY, 0, 10), (3, WRAP, 0, 11), (3, WRAP, 0, 10), (1, WRAP, 0, 1), (1, DUMP, 0, 3),   # 0-5 on his feet: stand, squats, stand, bow
          (1, DUMP, 0, 2), (1, WRAP, 0, 3), (1, WRAP, 0, 2), (1, ENTRY, 0, 2),
          (1, DUMP, 0, 6)]   # 6-9 on both knees (KNEEL cut): tips him off, load, load, entry; 10 tips him off standing: the knees bend; the head never drops on its own (Christopher 2026-12-30: "head shrinking into their torso")
ORDER = [4, 4, 0, 0, 6, 9, 5, 5, 7, 10, 10, 1, 1, 3, 2, 2]      # drawn by height, a pose twice where the height changes: cloth trails the frame before, so the last of each pose is at rest
AT = {h: k for k, h in enumerate(ORDER)}; AT[8] = AT[0]; FRAMES = [FRAMES[h] for h in ORDER]      # AT: pose -> helper frame that is spliced
KNEEL_CUT, KNEEL_DROP = 52, 12    # kneeling: rows below the knee are cut (the shins are behind him), the rest goes down onto the mat

def build():
    s = json.load(open(D + 'karateHorseStance.json')); n = len(FRAMES); src = [f[0] for f in FRAMES]; F0 = s['frames']
    def pick(o, key=''):
        if isinstance(o, list) and len(o) == F0 and key not in ('rows', 'poses'): return [copy.deepcopy(o[i]) for i in src]
        if isinstance(o, list): return [pick(v) if isinstance(v, (dict, list)) else v for v in o]
        if isinstance(o, dict): return {k: (pick(v, k) if k not in ('feet', 'poses', 'palette', 'partVariants', 'sections') else v) for k, v in o.items()}
        return o
    for k in ('aura', 'events', 'cell', 'stance', 'approved'): s.pop(k, None)
    var = {d: s['frontal']['views'][d]['variants'] for d in 'SN'}
    s = pick(s)
    s.update(state='carryFront', frames=n, status="helper: front view of the thrower under the load, spliced into throwFiremansCarry / throwKataGuruma (tools/carry_front.py)",
             intent='front view of a man carrying another across his shoulders; not a clip of its own')
    s['clips'] = {'rule': 'helper frames, not played', 'carryFront': {'frames': list(range(n)), 'fps': 1, 'next': 'judoGuard'}}
    s['overlays']['noLagFrames'] = list(range(n))      # separate poses, not a motion: cloth must not trail the frame before (skirts hung at the waist over bare thighs)
    b = s['bob']; b['dy'] = [f[3] for f in FRAMES]; b['head'] = [b['dy'][k] + FRAMES[k][2] for k in range(n)]; b['arms'] = list(b['dy'])
    for d in 'SN':
        v = s['frontal']['views'][d]; v['variants'] = {str(k): copy.deepcopy(var[d].get(str(src[k]), [])) for k in range(n)}
        v['bobRows'] = [49, 53, 47, 52, 45, 54, 48, 51, 46, 55, 44]
        if d == 'N': continue
        for k, (_, arms, _h, _d) in enumerate(FRAMES):
            for sd, (a, e, sc, fist, at) in arms.items():
                q = v['armBand'][sd]; q['angle'][k] = a; q['elbow'][k] = {'at': at, 'angle': e}; q['scale'][k] = sc; q['fist'][k] = fist
    json.dump(s, open(D + 'carryFront.json', 'w'), indent=2, ensure_ascii=False)

# row -> thrower frames {k: (helper frame, kneeling, dx)}, man frames {k: (turned back view: centre x, centre y)}
SPLICE = lambda row: json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'carry_splice-%s.json' % row)))   # written by throws_sheet.carry3

def cell64(state, layer, row, k):
    a = json.load(open(D + state + '/animation.json')); C = (a.get('frameSize') or [64])[0]; ox, oy = a.get('cellOrigin') or (0, 0)
    p = D + state + '/' + layer
    if not os.path.exists(p): return Image.new('RGBA', (64, 64))
    im = Image.open(p).convert('RGBA'); r = a['sheetLayout']['rows'].index(row)
    if im.width != a['frames'] * C: return Image.new('RGBA', (64, 64))
    return im.crop((k * C + ox, r * C + oy, k * C + ox + 64, r * C + oy + 64))

def trousers(c, f):
    """the plated outfits leave bare skin beside and under the skirt in the back view: it takes the trouser tone (tools/cleanseat.py TONES)"""
    from cleanseat import TONES, PLATES
    if f[:-4] not in PLATES: return c
    b = cell64('earthWall', 'body.png', 'N', 1).load(); p = c.load(); mid, shade = TONES[f[:-4]]
    for y in range(40, 56):
        for x in range(64):
            if not p[x, y][3] and b[x, y][3] and sum(b[x, y][:3]) >= 60 and b[x, y][0] > b[x, y][2] + 30:
                p[x, y] = (shade if sum(b[x, y][:3]) < 380 else mid) + (255,)
    return c

def kneel(c, dark):
    """front view on both knees: the shins are behind him, so the leg ends at the knee, closed with an outline on the mat"""
    o = Image.new('RGBA', (64, 64)); top = c.crop((0, 0, 64, KNEEL_CUT)); o.paste(top, (0, KNEEL_DROP)); px = o.load(); y = KNEEL_CUT + KNEEL_DROP - 1
    for x in range(64):
        if px[x, y][3]: px[x, y] = (0, 0, 0, 255)
    return o

def splice(row):
    for who, st in (('A', 'throw' + row), ('B', 'throw' + row + 'Hit')):
        n = json.load(open(D + st + '.json'))['frames']; files = [f for f in sorted(os.listdir(D + st)) if f.endswith('.png')]
        for f in files:
            im = Image.open(D + st + '/' + f).convert('RGBA')
            if im.size != (n * 64, 128) or f == 'fx.png': continue
            for k, v in SPLICE(row)[who].items():
                k = int(k)
                if isinstance(v[0], str):       # an approved frame taken whole: [state, row, frame] (the tie the clip opens on)
                    c = cell64(v[0], f, v[1], v[2])
                    for r, w in ((0, 'E'), (1, 'W')): im.paste(c if w == v[1] else c.transpose(Image.FLIP_LEFT_RIGHT), (k * 64, r * 64))
                    continue
                if who == 'A':
                    h, kn, dx = v; c = cell64('carryFront', f, 'S', AT[h])
                    if f == 'male-gi.png':          # the brown shadow on the outside of the hip read as skin through the trousers
                        q = c.load()
                        for y in range(40, 55):
                            for x in range(64):
                                if q[x, y][:3] == (0x3b, 0x20, 0x14) and q[x, y][3]: q[x, y] = (0xa9, 0x97, 0x7d, 255)
                    if kn: c = kneel(c, f)
                    o = Image.new('RGBA', (64, 64)); o.paste(c, (dx, 0)); face = 'E'
                else:
                    cx, cy = v; c = trousers(cell64('earthWall', f, 'N', 1), f).rotate(90)      # head to the left, back to the camera
                    o = Image.new('RGBA', (64, 64)); o.paste(c, (cx - 32, cy - 32)); face = 'W'
                m = o.transpose(Image.FLIP_LEFT_RIGHT)
                for r, q in ((0, o if face == 'E' else m), (1, m if face == 'E' else o)): im.paste(q, (k * 64, r * 64))
            im.save(D + st + '/' + f)
        if who == 'B':      # the turn-in: his arm lies over the back of the thrower's neck, so it is drawn behind him
            A, FA = (D + st + '/' + x for x in ('arms.png', 'far-arm.png')); a, b = Image.open(A).convert('RGBA'), Image.open(FA).convert('RGBA')
            for r in (0, 64):
                q = a.crop((128, r, 192, r + 64)); b.alpha_composite(q, (128, r)); a.paste(Image.new('RGBA', (64, 64)), (128, r))
            a.save(A); b.save(FA)

if __name__ == '__main__':
    if sys.argv[1] == '--build': build()
    else: splice(sys.argv[2])
