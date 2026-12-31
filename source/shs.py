import sys
from PIL import Image
o=sys.argv[1];I=[Image.open(f'/tmp/w/sh/s{x}.png') for x in sys.argv[2:]];w,h=I[0].size;W=Image.new('RGB',((w+10)*len(I),h),'white')
for i,x in enumerate(I): W.paste(x,(i*(w+10),0))
W.save(o)
