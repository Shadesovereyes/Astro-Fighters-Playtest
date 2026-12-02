import sys
from PIL import Image, ImageDraw
src, out = sys.argv[1], sys.argv[2]
im = Image.open(src).convert('RGBA'); n = im.width // 384; BG = (58, 74, 52, 255)
CWW, H, TOP = 160, 104, 32
def cell(r, f):
    c = im.crop((f * 384, r * 192, (f + 1) * 384, (r + 1) * 192)).resize((128, 64), Image.NEAREST)
    px = c.load()
    for y in range(64):
        for x in range(128):
            if px[x, y] == BG: px[x, y] = (0, 0, 0, 0)
    return c
def ground(d, col, col2):
    d.rectangle((0, TOP + 62, CWW, H), fill=col); d.line((0, TOP + 62, CWW, TOP + 62), fill=col2)
def tree(d, x0):
    w = 14
    d.rectangle((x0 - 1, 0, x0 + w, TOP + 63), fill=(20, 12, 8))
    for x in range(x0, x0 + w):
        t = (x - x0) / (w - 1)
        c = tuple(int(a + (b - a) * t) for a, b in zip((70, 44, 28), (128, 88, 54)))   # lit from the east
        d.line((x, 0, x, TOP + 62), fill=c)
    for y, dx, l in ((6, 3, 9), (19, 7, 6), (33, 2, 8), (47, 8, 7), (60, 4, 10), (74, 9, 6), (86, 3, 5)):
        d.line((x0 + dx, y, x0 + dx, y + l), fill=(48, 30, 18))
    d.polygon([(x0 - 4, TOP + 63), (x0, TOP + 56), (x0 + 2, TOP + 63)], fill=(70, 44, 28), outline=(20, 12, 8))
    d.polygon([(x0 + w - 2, TOP + 63), (x0 + w, TOP + 55), (x0 + w + 5, TOP + 63)], fill=(110, 76, 46), outline=(20, 12, 8))
def ring(d, x0, east):
    pw = 6; s = 1 if east else -1
    for k, hy in enumerate((14, 25, 36)):
        y = TOP + 62 - hy
        xa = x0 + (pw if east else 0)
        d.line((xa, y, xa + s * 40, y - 14), fill=(20, 8, 8), width=3)
        d.line((xa, y, xa + s * 40, y - 14), fill=(196, 40, 40), width=1)
    d.rectangle((x0, TOP + 62 - 44, x0 + pw, TOP + 66), fill=(150, 156, 166), outline=(30, 30, 36))
    d.line((x0 + (pw - 1 if east else 1), TOP + 19, x0 + (pw - 1 if east else 1), TOP + 65), fill=(206, 212, 222))
    for hy in (14, 25, 36):
        y = TOP + 62 - hy; d.rectangle((x0 - 1, y - 3, x0 + pw + 1, y + 3), fill=(40, 70, 170), outline=(14, 20, 50))
    for k, hy in enumerate((14, 25, 36)):
        y = TOP + 62 - hy
        xa = x0 if east else x0 + pw
        d.line((xa, y, xa - s * 0, y), fill=(196, 40, 40))
SCN = [('Tree beside him (boundary east)', 0, 'tree'), ('Tree beside him (boundary west)', 2, 'tree'),
       ('Ringside, against the ropes (east)', 0, 'ring'), ('Ringside, against the ropes (west)', 2, 'ring')]
frames = []
for f in range(n):
    canvas = Image.new('RGBA', (CWW * 2 + 6, (H + 10) * 2 + 4), (30, 34, 30, 255))
    for i, (lab, r, kind) in enumerate(SCN):
        p = Image.new('RGBA', (CWW, H), (120, 150, 190, 255) if kind == 'tree' else (40, 40, 48, 255)); d = ImageDraw.Draw(p)
        east = r == 0; bx = 16 + (84 if east else 10 - 14)
        if kind == 'tree':
            ground(d, (86, 112, 60), (60, 84, 40)); tree(d, bx if east else bx - 1)
        else:
            ground(d, (214, 206, 186), (150, 140, 120)); ring(d, bx + (2 if east else 6), east)
        p.alpha_composite(cell(r, f), (16, TOP))
        canvas.alpha_composite(p, ((i % 2) * (CWW + 6), (i // 2) * (H + 14) + 12))
        ImageDraw.Draw(canvas).text(((i % 2) * (CWW + 6) + 2, (i // 2) * (H + 14)), lab, fill=(240, 240, 240))
    frames.append(canvas.resize((canvas.width * 3, canvas.height * 3), Image.NEAREST))
durs = [200 if k in (3, 4) else 100 for k in range(n)]; durs[-1] = 600
frames[0].save(out + '.gif', save_all=True, append_images=frames[1:], duration=durs, loop=0, disposal=2)
sheet = Image.new('RGBA', (frames[0].width // 3 * 7, frames[0].height // 3 * 2))
for k in range(min(n, 14)):
    sheet.paste(frames[k].resize((frames[0].width // 3, frames[0].height // 3), Image.NEAREST), ((k % 7) * frames[0].width // 3, (k // 7) * frames[0].height // 3))
sheet.resize((sheet.width * 2, sheet.height * 2), Image.NEAREST).save(out + '-sheet.png')
