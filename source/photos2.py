# télécharge les vignettes par tours successifs, en respectant la limite de débit (une requête à la fois)
import json,os,time,subprocess,hashlib,urllib.parse,io,re
from PIL import Image
S='/tmp/w/src/';fn=lambda u:urllib.parse.unquote(u.split('FilePath/')[-1]).replace(' ','_')
J=[(x,d,t) for f,d,t in(('an/imgs.json','an/ph',0),('villes_imgs.json','vil_ph',0),('spo_imgs.json','spo_ph',1)) for x in json.load(open(S+f)) if x.get('img')]
bad={}
for tour in range(400):
    T=[(x,d,t) for x,d,t in J if not os.path.exists(f"{S}{d}/{x['q']}.webp") and bad.get(x['q'],0)<4]
    if not T: break
    for x,d,t in T:
        n=fn(x['img']);h=hashlib.md5(n.encode()).hexdigest();e=urllib.parse.quote(n);w=(330,250)[tour%2]
        ext='.png' if n.lower().endswith('svg') else '.jpg' if n.lower().endswith(('tif','tiff')) else ''
        r=subprocess.run(['curl','-sL','-m','30','-A','planete-huit-build/1.0 (free educational game)','-D','/tmp/w/hd','-w','\n%{http_code}',f'https://upload.wikimedia.org/wikipedia/commons/thumb/{h[0]}/{h[:2]}/{e}/{w}px-{e}{ext}'],capture_output=True)
        b,c=r.stdout.rsplit(b'\n',1)
        if c==b'429':
            m=re.findall(r'retry-after: (\d+)',open('/tmp/w/hd').read().lower());time.sleep(min(8,max(1,int(m[-1]) if m else 1)));continue
        if c!=b'200': bad[x['q']]=bad.get(x['q'],0)+1;print(c,x['n'],flush=True);time.sleep(1);continue
        try: im=Image.open(io.BytesIO(b)).convert('RGB')
        except Exception: bad[x['q']]=9;print('illisible',x['n'],flush=True);continue
        W,H=(140,140) if t else (200,150);k=max(W/im.width,H/im.height);im=im.resize((max(W,round(im.width*k)),max(H,round(im.height*k))),Image.LANCZOS)
        l=(im.width-W)//2;y=int((im.height-H)*(.12 if t else .4));im.crop((l,y,l+W,y+H)).save(f"{S}{d}/{x['q']}.webp",'WEBP',quality=46,method=6);time.sleep(.8)
print('fini',flush=True)
