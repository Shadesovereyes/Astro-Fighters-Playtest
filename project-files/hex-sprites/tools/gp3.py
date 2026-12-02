"""Pair preview with per-frame layering modes.
usage: gp3.py TOP BOT out PDX 'mode:a-b,mode:c-' [ms_json]   TOP faces E at x, BOT faces W at x+PDX (W preview mirrors roles)"""
import json, sys, os
from PIL import Image
A = '/home/user/astro-fighters-playtest/production/source/characters/anim/male/'
TOP, BOT, out, PDX, LM = sys.argv[1], sys.argv[2], sys.argv[3], int(sys.argv[4]), sys.argv[5]
F = 64; CW = 128; S = 4
LOOKS = {'A': ['male-gi', 'fade-hair', 'brown-eyes'], 'P': ['male-plate-harness', 'plate-harness-shoulders', 'plate-bascinet', 'brown-eyes'],
         'C': ['male-gi', 'afro-hair', 'brown-eyes'], 'R': ['male-red-armor', 'red-armor-shoulders', 'long-hair', 'brown-eyes']}
modes = []
for part in LM.split(','):
    m, r = part.split(':'); a, b = r.split('-'); modes.append((m, int(a), int(b) if b else 99))
def mode(k): return next(m for m, a, b in modes if a <= k <= b)
cache = {}
def cell(st, layer, row, k):
    p = A + st + '/' + layer + '.png'
    if p not in cache: cache[p] = Image.open(p).convert('RGBA') if os.path.exists(p) else None
    s = cache[p]
    return None if s is None else s.crop((k * F, row * F, k * F + F, row * F + F))
def spec(st): return json.load(open(A + st + '.json'))
ST, SB = spec(TOP), spec(BOT)
n = ST['frames']
def cum(m, k): return (sum(v[0] for v in m[:k + 1]), sum(v[1] for v in m[:k + 1]))
def comp(k, d, lt, lb):
    img = Image.new('RGBA', (CW, F), (0, 0, 0, 0))
    od = 'W' if d == 'E' else 'E'
    rt, rb = ST['directions'].index(d), SB['directions'].index(od)
    base = 40
    xt, xb = (base, base + PDX) if d == 'E' else (base + PDX, base)
    mt, mb = cum(ST['rootMotion'][d], k), cum(SB['rootMotion'][od], k % SB['frames'])
    T = lambda L: put(TOP, L, rt, xt, mt)
    B = lambda L: put(BOT, L, rb, xb, mb)
    def put(st, layers, row, x, m):
        for L in layers:
            c = cell(st, L, row, k % (ST if st == TOP else SB)['frames'])
            if c: img.alpha_composite(c, (x - 32 + m[0], m[1]))
    M = mode(k)
    if M == 'guard': B(['far-arm']); T(['far-arm', 'body'] + LOOKS[lt]); B(['body'] + LOOKS[lb]); T(['arms']); B(['arms'])
    elif M == 'side': T(['far-arm', 'body'] + LOOKS[lt]); T(['arms']); B(['far-arm', 'body'] + LOOKS[lb]); B(['arms'])
    elif M == 'mount': B(['far-arm', 'body'] + LOOKS[lb]); T(['far-arm', 'body'] + LOOKS[lt]); B(['arms']); T(['arms'])
    elif M == 'topfront': B(['far-arm', 'body'] + LOOKS[lb]); B(['arms']); T(['far-arm', 'body'] + LOOKS[lt]); T(['arms'])
    elif M == 'back':
        T(['far-arm', 'body'] + LOOKS[lt]); B(['far-arm', 'body'] + LOOKS[lb])
        for L in ['body'] + LOOKS[lt]:
            c = cell(TOP, L, rt, k)
            if c:
                c2 = Image.new('RGBA', c.size); c2.paste(c.crop((0, 42, F, F)), (0, 42)); img.alpha_composite(c2, (xt - 32 + mt[0], mt[1]))
        B(['arms']); T(['arms'])
    elif M == 'guardswap': T(['far-arm']); B(['far-arm', 'body'] + LOOKS[lb]); T(['body'] + LOOKS[lt]); B(['arms']); T(['arms'])
    elif M == 'clinch': T(['far-arm']); B(['far-arm']); T(['body'] + LOOKS[lt]); B(['body'] + LOOKS[lb]); B(['arms']); T(['arms'])
    elif M == 'sideswap': B(['far-arm', 'body'] + LOOKS[lb]); B(['arms']); T(['far-arm', 'body'] + LOOKS[lt]); T(['arms'])
    elif M == 'bcswap': B(['far-arm', 'body'] + LOOKS[lb]); T(['far-arm', 'body'] + LOOKS[lt]); T(['arms']); B(['arms'])
    elif M == 'bc': T(['far-arm', 'body'] + LOOKS[lt]); B(['far-arm', 'body'] + LOOKS[lb]); B(['arms']); T(['arms'])
    elif M == 'clinchswap': B(['far-arm']); T(['far-arm']); B(['body'] + LOOKS[lb]); T(['body'] + LOOKS[lt]); T(['arms']); B(['arms'])
    elif M == 'sep': T(['far-arm', 'body'] + LOOKS[lt] + ['arms']); B(['far-arm', 'body'] + LOOKS[lb] + ['arms'])
    B(['fx']); T(['fx'])
    return img
rows = [('E', 'A', 'R'), ('E', 'P', 'C'), ('W', 'A', 'R'), ('W', 'C', 'P')]
strip = Image.new('RGBA', (CW * n, F * len(rows)), (58, 74, 52, 255))
for k in range(n):
    for i, (d, lt, lb) in enumerate(rows): strip.alpha_composite(comp(k, d, lt, lb), (k * CW, i * F))
strip.resize((CW * n * 3, F * len(rows) * 3), Image.NEAREST).save(out + '-strip.png')
frames = [strip.crop((k * CW, 0, (k + 1) * CW, F * len(rows))).resize((CW * S, F * len(rows) * S), Image.NEAREST) for k in range(n)]
fps = ST['clips'][TOP].get('fps', 10) if TOP in ST.get('clips', {}) else 10
ms = json.loads(sys.argv[6]) if len(sys.argv) > 6 else [1000 // fps] * n
frames[0].save(out + '.gif', save_all=True, append_images=frames[1:], duration=ms, loop=0, disposal=2)
