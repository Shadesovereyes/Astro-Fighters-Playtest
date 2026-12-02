"""Kyudo technique clips (Christopher 2026-10-27: every Kyudo ability that lacks its own animation gets one), built on
the approved bowShot (bowshot.py: set, draw, kai x2, release with yugaeri, zanshin x2, lower) instead of reusing it:
  kyudoArrowRain    Arrow Rain: the whole draw is raised about 40 degrees, so the arrow is loosed high into the sky
                    to drop on the target area; the archer leans back a little.
  kyudoDoubleNock   Double Nock: two arrows nocked one above the other and loosed together (release event count 2).
  kyudoAchillesShot Achilles Shot: the knees sink and the draw is angled about 15 degrees down at the legs.
  kyudoCalledShot   Called Shot (Charge, two rounds): draw to kai, then a held aim loop (the archer is rooted) with a
                    white glint pulsing on the arrowhead; the release plays when the shot fires next round.
E/W first (W mirrors E); S/N after approval. Expects the playtest repo at /home/claude/playtest.
Run: python3 kyudo.py [state ...] ; then per state, in the playtest repo: node tools/character-posed.mjs male <state> ;
     back here: python3 kyudo.py --layers <state>"""
import sys, json, math, copy, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from build_spec import PT, new_spec, band
import bowshot_keys as K
from PIL import Image
from grips import fist, dvec
import bow_shot_layers as B

STAT = 'CANDIDATE 2026-10-27 (E/W; W mirrors E; S/N to author after approval)'
LOW = [{'name': 'kyudo-low-lead', 'construction': 'band', 'hipX': 32, 'kneeX': 37, 'footX': 38, 'hipRow': 44, 'kneeRow': 51, 'wrapRow': 56, 'foot': 'flat'},
       {'name': 'kyudo-low-rear', 'construction': 'band', 'hipX': 31, 'kneeX': 28, 'footX': 23, 'hipRow': 44, 'kneeRow': 51, 'wrapRow': 56, 'foot': 'flat'}]

# per state: key frames of bowShot (0 set, 1 draw, 2-3 kai, 4 release, 5-6 zanshin, 7 lower), elevation per frame
# (degrees up), arrows on the string, low stance, release frame, clips, intent
S = {
 'kyudoArrowRain': dict(keys=[0, 1, 2, 3, 4, 5, 6, 7], elev=[5, 25, 40, 40, 40, 40, 35, 5], arrows=1, low=False, lean=-1, release=4,
    clips={'shot': {'frames': list(range(8)), 'fps': 10, 'next': 'bowGuard', 'release': 4}},
    intent='Kyudo Arrow Rain, user 2026-10-27: from the bow guard the archer sets the arrow and raises the whole draw about 40 degrees, leaning back a little, holds kai aimed into the sky, looses high (yugaeri) so the arrows drop on the target area, holds zanshin and lowers back to the bow guard.'),
 'kyudoDoubleNock': dict(keys=[0, 1, 2, 3, 4, 5, 6, 7], elev=[0] * 8, arrows=2, low=False, lean=0, release=4,
    clips={'shot': {'frames': list(range(8)), 'fps': 10, 'next': 'bowGuard', 'release': 4, 'count': 2}},
    intent='Kyudo Double Nock, user 2026-10-27: the bowShot draw with two arrows nocked one above the other on the string; both leave together on the release (two projectiles), then zanshin and back to the bow guard.'),
 # v2 (user 2026-10-28: the arrow is shot from range, it must not look like the archer shoots down at the ground):
 # the low stance stays, the draw is held level (2 degrees down at most), so the arrow flies flat at leg height
 'kyudoAchillesShot': dict(keys=[0, 1, 2, 3, 4, 5, 6, 7], elev=[0, 0, -2, -2, -2, -2, -1, 0], arrows=1, low=True, lean=1, release=4,
    clips={'shot': {'frames': list(range(8)), 'fps': 10, 'next': 'bowGuard', 'release': 4}},
    intent='Kyudo Achilles Shot v2, user 2026-10-28 (the arrow is shot from range, so the archer must not look like he shoots down at the ground): the knees sink into a low stance that brings the draw down toward the target\'s leg height, and the draw is held level (2 degrees down at most), so the arrow flies flat and low across the field into the distant target\'s legs; kai, release (yugaeri), zanshin, rise back to the bow guard.'),
 'kyudoCalledShot': dict(keys=[0, 1, 2, 3, 3, 3, 4, 5, 6, 7], elev=[0] * 10, arrows=1, low=False, lean=0, release=6,
    clips={'rule': 'Called Shot spans two rounds: draw plays when it is picked, aim loops while the archer is rooted, release plays when the shot fires the next round; next: bowGuard',
           'draw': {'frames': [0, 1, 2, 3], 'fps': 10, 'next': 'aim'}, 'aim': {'frames': [3, 4, 5], 'fps': 6, 'loop': True},
           'release': {'frames': [6, 7, 8, 9], 'fps': 10, 'next': 'bowGuard', 'release': 6}},
    intent='Kyudo Called Shot (Charge), user 2026-10-27: the archer draws to kai and holds it, rooted, through the charge round while a white glint pulses on the arrowhead (aim loop); when the shot fires the next round the release (yugaeri), zanshin and lowering play back to the bow guard.'),
}
GLINT = {'kyudoCalledShot': {3: 'small', 4: 'big', 5: 'small'}}

def spec(state):
    c = S[state]; keys = c['keys']; n = len(keys)
    s = new_spec(state, n, c['intent'])
    s.pop('frontal', None); s['directions'] = ['E', 'W']; s['status'] = STAT
    near, far = [], []
    for i, k in enumerate(keys):
        e = c['elev'][i]; a, b, kind = K.NEAR[k]; fa, fb = K.FAR[k]
        # the bow arm carries the elevation; the drawing hand stays anchored at the jaw (it only follows the head a little)
        near.append(band(a - 0.25 * e, b - 0.25 * e, kind)); far.append(band(fa - e, fb - e, 'forward'))
    s['arms']['near'] = near; s['arms']['far'] = far
    if c['low']:
        names = [p['name'] for p in s['legs']['poses']]
        for p in LOW:
            if p['name'] not in names: s['legs']['poses'].append(p)
        names = [p['name'] for p in s['legs']['poses']]
        s['legs']['near'] = [names.index('kyudo-low-rear')] * n; s['legs']['far'] = [names.index('kyudo-low-lead')] * n
        s['bob']['dy'] = [2] * n; s['bob']['head'] = [2] * n; s['bob']['arms'] = [3] * n
    s['lean']['dx']['head'] = [max(0, v + c['lean']) if c['lean'] > 0 else v + c['lean'] for v in s['lean']['dx']['head']]
    s['clips'] = c['clips']; s['fps'] = 10
    r = c['release']
    s['events'] = {'rule': 'per-frame gameplay data in the E frame; release = the arrow leaves the string (projectile spawn at the bow hand)',
                   'E': [{'frame': i, 'type': ('release' if i == r else 'startup' if i < r else 'recovery'),
                          **({'projectile': 'arrow', 'count': c['arrows'], 'elevation': c['elev'][i], **({'aim': 'legs (flat, low flight from range)', 'impact': 'ankle (user 2026-10-28: on a hit the arrow strikes the target in the ankle)'} if state == 'kyudoAchillesShot' else {})} if i == r else {})} for i in range(n)]}
    s['kyudo'] = {'keys': keys, 'elev': c['elev'], 'arrows': c['arrows']}
    s.pop('weapons', None)
    json.dump(s, open(PT + state + '.json', 'w'), indent=1)
    print(state, n, 'frames')

def rot(o, p, e):
    """rotate point p about o by e degrees counter-clockwise on screen (up = -y)"""
    t = math.radians(e); dx, dy = p[0] - o[0], p[1] - o[1]
    return (o[0] + dx * math.cos(t) + dy * math.sin(t), o[1] - dx * math.sin(t) + dy * math.cos(t))

def layers(state):
    """yumi layers in the E row (W mirrors E), from bow_shot_layers with the bow canted by the elevation, the arrow
    along the line from the nock to the bow hand, and a second arrow nocked 2 px above the first for Double Nock"""
    stdir = PT + state; spec_ = json.load(open(stdir + '.json')); n = spec_['frames']
    arms, body = os.path.join(stdir, 'arms.png'), os.path.join(stdir, 'body.png')
    near, far = spec_['arms']['near'], spec_['arms']['far']; kk = spec_['kyudo']
    dirs = spec_['directions']; ER = dirs.index('E'); WR = dirs.index('W')
    top = Image.new('RGBA', (128 * n, 128 * len(dirs))); behind = Image.new('RGBA', (128 * n, 128 * len(dirs)))
    BACK = [None, 5, 8, 8, None, None, None, None]; O = B.O
    for c in range(n):
        k = kk['keys'][c]; e = kk['elev'][c]; cant = -math.radians(e)
        drawn, turned = BACK[k] is not None, k in (4, 5, 6)
        if k in (0, 7): g = fist(body, ER, c, dvec(far[c]['elbow']['angle']), xmin=34, ymin=20, ymax=42)
        else: g = fist(body, ER, c, dvec(far[c]['elbow']['angle']), xmin=36)
        g = (g[0] + O, g[1] + O)
        if turned:
            pts = B.bow_points(g, B.BRACE - 1.6, -1, cant=cant); W = B.wood_layer(pts, g)
            Wd, SA = B.compose(W, B.line(pts[0], pts[-1]), [])
        elif drawn:
            h = fist(arms, ER, c, dvec(near[c]['elbow']['angle'])); h = (h[0] + O, h[1] + O)
            # the arrow runs from the nock at the drawing hand through the bow hand; the bow stands square to it
            ux, uy = g[0] - h[0], g[1] - 1 - h[1]; L = math.hypot(ux, uy); ux, uy = ux / L, uy / L
            cant = -math.atan2(-uy, ux) if abs(e) > 0.5 else 0.0
            pts = B.bow_points(g, BACK[k], 1, cant=cant); W = B.wood_layer(pts, g)
            nocks = [(h[0] - uy * 0, h[1] - 1)] if kk['arrows'] == 1 else [(h[0], h[1] - 2), (h[0], h[1] + 1)]
            string = B.line(pts[-1], nocks[0]) + B.line(nocks[-1], pts[0]) + (B.line(nocks[0], nocks[-1]) if len(nocks) > 1 else [])
            Wd, SA = B.compose(W, string, [])
            for nk in nocks:
                tip = (nk[0] + ux * B.ARROW, nk[1] + uy * B.ARROW)
                _, A = B.compose({}, [], B.line(nk, tip), head=(tip, ux, uy), fletch=(nk[0], nk[1], ux, uy))
                SA.update(A)
        else:
            pts = B.bow_points(g, B.BRACE - 1.6, 1, cant=cant); W = B.wood_layer(pts, g)
            nocks = [(g[0] - B.BRACE, g[1] - 1)] if kk['arrows'] == 1 else [(g[0] - B.BRACE, g[1] - 2), (g[0] - B.BRACE, g[1] + 1)]
            Wd, SA = B.compose(W, B.line(pts[0], pts[-1]), [])
            for nk in nocks:
                tip = (nk[0] + B.ARROW - 6, nk[1])
                _, A = B.compose({}, [], B.line(nk, tip), head=(tip, 1, 0), fletch=(nk[0], nk[1], 1, 0)); SA.update(A)
        hm = B.hand_mask(body, ER, c, g, xmin=34)
        Wd, SA = B.cut(Wd, hm), B.cut(SA, hm)
        # Called Shot aim: a white glint on the arrowhead, black-outlined, pulsing small / big
        gl = GLINT.get(state, {}).get(c)
        if gl and drawn:
            tip = (h[0] + B.ARROW + 2, h[1] - 1)
            pat = ['.W.', 'WWW', '.W.'] if gl == 'small' else ['..W..', '..W..', 'WWWWW', '..W..', '..W..']
            px = {(round(tip[0]) - len(pat) // 2 + i, round(tip[1]) - len(pat) // 2 + j) for j, r in enumerate(pat) for i, ch in enumerate(r) if ch == 'W'}
            for (x, y) in px:
                for a, b in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                    if (x + a, y + b) not in px: SA[(x + a, y + b)] = B.K
            for q in px: SA[q] = (255, 255, 255, 255)
        B.put(top, Wd, c, ER); B.put(top, SA, c, ER)
        B.put(top, Wd, c, WR, True); B.put(top, SA, c, WR, True)
        if 'S' in dirs: sn_layers(spec_, stdir, kk, c, k, drawn, turned, top, behind)
    top.save(os.path.join(stdir, 'main-bow-top.png')); behind.save(os.path.join(stdir, 'main-bow-behind.png'))
    a = json.load(open(stdir + '/animation.json'))
    a.setdefault('weapons', {})
    a['weapons'] = {'frameSize': [128, 128], 'origin': [32, 32], 'item': 'bow', 'layers': {'top': 'main-bow-top.png', 'behind': 'main-bow-behind.png'}}
    open(stdir + '/animation.json', 'w').write(json.dumps(a, indent=2) + '\n')
    print(state, 'bow layers')

# ---- S/N (user 2026-10-28: Kyudo E/W approved, S/N next). The body and arms come from the approved bowShot frontal,
# resampled by each state's key frames; the elevation lengthens the foreshortened bow arm in S, so
# Arrow Rain aims high and Achilles Shot stays level from the low stance; Double Nock shows two arrowheads at the
# viewer; Called Shot glints on the arrowhead in S. Bow layers follow bow_shot_layers.main. E/W restored from HEAD.
SN_STAT = 'S/N v1 CANDIDATE 2026-10-28 (E/W approved by user 2026-10-28; W mirrors E)'
def sn(state):
    import subprocess
    rel = 'production/source/characters/anim/male/'
    spec_ = json.loads(subprocess.check_output(['git', '-C', PT + '../../../../..', 'show', 'HEAD:' + rel + state + '.json']))
    bow = json.load(open(PT + 'bowShot.json')); guard = json.load(open(PT + 'oneHandGuard.json'))
    kk = spec_['kyudo']; keys = kk['keys']; n = spec_['frames']
    def rs(o):
        if isinstance(o, list) and len(o) == bow['frames'] and not all(isinstance(v, int) and v > 30 for v in o): return [copy.deepcopy(o[k]) for k in keys]
        if isinstance(o, dict): return {a: rs(b) for a, b in o.items()}
        return o
    fr = rs(copy.deepcopy(bow['frontal'])); mb = max(spec_['bob']['dy'])
    for d in ('S', 'N'):
        v = fr['views'][d]
        v['bobRows'] = guard['frontal']['views'][d]['bobRows'][:max(mb, 1)]
        if d == 'S':
            # the bow arm points at the viewer, foreshortened (scale ~0.3); an elevated draw shows more of it rising
            # above the shoulder, so its scale grows with the elevation (Arrow Rain), a level one stays short
            L = v['armBand']['L']
            for i, e in enumerate(kk['elev']):
                if L['scale'][i] < 0.4 and e > 0: L['scale'][i] = round(L['scale'][i] + 0.6 * math.sin(math.radians(e)), 2)
    spec_['frontal'] = fr; spec_['directions'] = ['S', 'E', 'N', 'W']
    spec_['rootMotion'] = {**spec_['rootMotion'], 'S': [[0, 0]] * n, 'N': [[0, 0]] * n}
    sw = spec_['clothing']['sash']['sway']; sw['S'] = [1] * n; sw['N'] = [-1] * n
    spec_['events']['S'] = copy.deepcopy(spec_['events']['E']); spec_['events']['N'] = copy.deepcopy(spec_['events']['E'])
    spec_['status'] = SN_STAT
    json.dump(spec_, open(PT + state + '.json', 'w'), indent=1); print(state, 'S/N', n, 'frames')

def restore(state):
    """approved E/W pixels from HEAD into the E and W rows of the 4-row posed layers (bow layers are redrawn)"""
    import subprocess, io
    root = os.path.realpath(PT + '../../../../..'); d = PT + state + '/'
    for f in sorted(os.listdir(d)):
        if not f.endswith('.png') or f.startswith('main-'): continue
        rel = os.path.relpath(os.path.realpath(d + f), root)
        try: old = Image.open(io.BytesIO(subprocess.check_output(['git', '-C', root, 'show', 'HEAD:' + rel], stderr=subprocess.DEVNULL))).convert('RGBA')
        except subprocess.CalledProcessError: continue
        if old.height != 128: continue
        new = Image.open(d + f).convert('RGBA')
        for row, nrow in ((0, 1), (1, 3)):
            new.paste(Image.new('RGBA', (new.width, 64)), (0, nrow * 64)); new.paste(old.crop((0, row * 64, old.width, row * 64 + 64)), (0, nrow * 64))
        new.save(d + f)
    print(state, 'E/W restored from HEAD')

def sn_layers(spec_, stdir, kk, c, k, drawn, turned, top, behind):
    arms, body = os.path.join(stdir, 'arms.png'), os.path.join(stdir, 'body.png'); O = B.O
    SV, NV = spec_['frontal']['views']['S']['armBand'], spec_['frontal']['views']['N']['armBand']
    BACK = [None, 5, 8, 8, None, None, None, None]
    gs = fist(arms, 0, c, dvec(SV['L']['angle'][c]), side='R'); gs = (gs[0] + O, gs[1] + O)
    cant = 0.22
    pts = B.bow_points(gs, (BACK[k] or B.BRACE - 1.6) * (-1 if turned else 1), 1, cant=cant, yaw=0.45)
    tipU, tipL = pts[-1], pts[0]; W = B.wood_layer(pts, gs)
    if drawn:
        hs = fist(arms, 0, c, dvec(SV['R']['elbow'][c]['angle']), side='L'); hs = (hs[0] + O, hs[1] + O)
        dx, dy = gs[0] - hs[0], gs[1] - 1 - hs[1]; L = math.hypot(dx, dy); ux, uy = dx / L, dy / L
        Wd, SA = B.compose(W, B.line(tipU, hs) + B.line(hs, tipL), [])
        offs = [0] if kk['arrows'] == 1 else [-2, 1]
        for oy in offs:
            h2 = (hs[0], hs[1] + oy); tip = (h2[0] + ux * (L + 4), h2[1] + uy * (L + 4))
            _, A = B.compose({}, [], B.line(h2, tip), head=(tip, ux, uy)); SA.update(A)
        gl = GLINT.get(spec_['state'], {}).get(c)
        if gl:
            tip = (hs[0] + ux * (L + 4), hs[1] + uy * (L + 4) - 3)
            pat = ['.W.', 'WWW', '.W.'] if gl == 'small' else ['..W..', '..W..', 'WWWWW', '..W..', '..W..']
            px = {(round(tip[0]) - len(pat) // 2 + i, round(tip[1]) - len(pat) // 2 + j) for j, r in enumerate(pat) for i, ch in enumerate(r) if ch == 'W'}
            for (x, y) in px:
                for a, b in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                    if (x + a, y + b) not in px: SA[(x + a, y + b)] = B.K
            for q in px: SA[q] = (255, 255, 255, 255)
    else:
        Wd, SA = B.compose(W, B.line(tipL, tipU), [], head=((gs[0] - 1, gs[1] - 2), 0, -1) if not turned else None)
    hm = B.hand_mask(arms, 0, c, gs, xmin=32)
    B.put(top, B.cut(Wd, hm), c, 0); B.put(top, B.cut(SA, hm), c, 0)
    gn = (63 - 1 - (gs[0] - O) + O, gs[1])
    pts = B.bow_points(gn, (BACK[k] or B.BRACE - 1.6) * (-1 if turned else 1), 1, cant=-cant, yaw=0.45)
    tipU, tipL = pts[-1], pts[0]; W = B.wood_layer(pts, gn)
    if drawn:
        hn = fist(body, 2, c, dvec(NV['R']['elbow'][c]['angle']), xmin=36, ymax=26 + (spec_['frontal']['views']['N']['handDy']['R'][c] if False else 0)); hn = (hn[0] + O, hn[1] + O)
        Wd, SA = B.compose(W, B.line(tipU, hn) + B.line(hn, tipL), B.line(hn, gn))
    else:
        Wd, SA = B.compose(W, B.line(tipL, tipU), [])
    B.put(behind, Wd, c, 2); B.put(behind, SA, c, 2)

if __name__ == '__main__':
    if len(sys.argv) > 2 and sys.argv[1] == '--layers': layers(sys.argv[2])
    elif len(sys.argv) > 2 and sys.argv[1] == '--sn': sn(sys.argv[2])
    elif len(sys.argv) > 2 and sys.argv[1] == '--restore': restore(sys.argv[2])
    else:
        for st in (sys.argv[1:] or S): spec(st)
