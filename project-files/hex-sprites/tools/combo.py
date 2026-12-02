"""Stack several move strips (rows 0,1,2 = A/R E, P/C E, A/R W) into one labelled GIF + PNG sheet."""
import sys, json
from PIL import Image, ImageDraw
out, ms_hold = sys.argv[1], json.loads(sys.argv[2])   # ms_hold: {name: [impact frames]}
names = sys.argv[3:]
CW, F, S = 128, 64, 3
strips = {n: Image.open(n + '-strip.png') for n in names}
nf = {n: strips[n].width // (CW * S) for n in names}
N = max(nf.values()); rows = [0, 1, 2]
LAB = 10
H = len(names) * (len(rows) * F + LAB)
frames, durs = [], []
for k in range(N):
    fr = Image.new('RGBA', (CW * 1, H), (58, 74, 52, 255)); d = ImageDraw.Draw(fr); y = 0
    for n in names:
        d.text((2, y), n, fill=(255, 255, 255, 255)); y += LAB
        kk = min(k, nf[n] - 1)
        for r in rows:
            c = strips[n].crop((kk * CW * S, r * F * S, (kk + 1) * CW * S, (r + 1) * F * S)).resize((CW, F), Image.NEAREST)
            fr.alpha_composite(c, (0, y)); y += F
    frames.append(fr.resize((fr.width * 3, fr.height * 3), Image.NEAREST))
    durs.append(200 if any(k in ms_hold.get(n, []) for n in names) else 100)
durs[-1] = 600
frames[0].save(out + '.gif', save_all=True, append_images=frames[1:], duration=durs, loop=0, disposal=2)
sheet = Image.new('RGBA', (CW * N, H), (58, 74, 52, 255))
for k in range(N): sheet.paste(frames[k].resize((CW, H), Image.NEAREST), (k * CW, 0))
sheet.resize((sheet.width * 2, sheet.height * 2), Image.NEAREST).save(out + '-sheet.png')
print(N, H)
