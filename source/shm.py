from PIL import Image
n=['geo','sp','jeux','qsp','fus','jour','grsp','setup','play'];I=[Image.open(f'/tmp/w/sh/n_{x}.png') for x in n];w,h=I[0].size;W=Image.new('RGB',((w+10)*5,(h+10)*2),'white')
for i,x in enumerate(I): W.paste(x,((i%5)*(w+10),(i//5)*(h+10)))
W.save('/tmp/w/sh/n_all.png')
