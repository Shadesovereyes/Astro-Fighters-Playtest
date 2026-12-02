import sys
from PIL import Image
src, out, cell = sys.argv[1], sys.argv[2], int(sys.argv[3]); ks=[int(k) for k in sys.argv[4].split(',')]
im=Image.open(src); W=cell*4
tiles=[im.crop((k*(W+5),0,k*(W+5)+W,256)).resize((W*2,512),Image.NEAREST) for k in ks]
c=Image.new('RGB',(sum(t.width+6 for t in tiles),512),'white'); x=0
for t in tiles: c.paste(t,(x,0)); x+=t.width+6
c.save(out)
