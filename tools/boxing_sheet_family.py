import sys, subprocess
sys.path.insert(0,'tools')
from PIL import Image, ImageDraw, ImageSequence
import os; M = __import__(os.environ.get('MOD', 'boxing_sheet'))
out, states = sys.argv[1], sys.argv[2:]
rows = []
for s in states:
    subprocess.run(['python3', 'tools/boxing_sheet.py', '--scene', 'production/source/characters/anim/male', s, '/tmp/bx/' + s, '--gap', '36', '--target', 'hitReact', str(M.CLIPS[s][1] + (1 if s in M.SMEAR else 0))], check=True, capture_output=True)
    g = Image.open('/tmp/bx/%s-candidate.gif' % s)
    fr = [f.convert('RGB').resize((g.width//2, g.height//2), Image.NEAREST) for f in ImageSequence.Iterator(g)]
    rows.append((s, fr, g.info.get('duration', 83)))
n = max(len(f) for _, f, _ in rows) + 4
C = 3; cw = max(f[0].width for _, f, _ in rows); ch = max(f[0].height for _, f, _ in rows) + 12
R = (len(rows) + C - 1) // C
frames = []
for i in range(n):
    c = Image.new('RGB', (cw * C, ch * R), (200, 204, 214)); d = ImageDraw.Draw(c)
    for k, (s, fr, _) in enumerate(rows):
        x, y = (k % C) * cw, (k // C) * ch
        d.text((x + 4, y), s.replace('box', '').replace('mt', ''), fill=(20, 20, 20)); c.paste(fr[min(i, len(fr) - 1)], (x, y + 12))
    frames.append(c)
frames[0].save(out, save_all=True, append_images=frames[1:], duration=rows[0][2], loop=0)
print(out, len(frames), c.size)
