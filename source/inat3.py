# photos iNaturalist choisies → webp + crédits ; f = 'inat:<id photo>'
import json,gzip,subprocess,io
from concurrent.futures import ThreadPoolExecutor
from PIL import Image
S='/tmp/w/src/an/';CH=json.load(open(S+'choix.json'));CA=json.load(open(S+'cand.json'));cr=json.load(open(S+'ph/credits.json'))
SKIP={'Musaraigne étrusque'};N={x['q']:x['n'] for x in json.load(open(S+'imgs.json'))}
J=[(q,*CA[f'{q}_{i}']) for q,i in CH.items() if i is not None and N[q] not in SKIP]
ob={j[2] for j in J};nm={}
for l in gzip.open('/tmp/obsr.gz','rt'):
    p=l.rstrip('\n').split('\t')
    if p[0] in ob: nm[p[0]]=(p[2] if len(p)>2 and p[2] else p[1])
def f(j):
    q,p,o,e,li,_=j
    b=subprocess.run(['curl','-sf','-m','60',f'https://inaturalist-open-data.s3.amazonaws.com/photos/{p}/medium.{e}'],capture_output=True).stdout
    im=Image.open(io.BytesIO(b)).convert('RGB');W,H=200,150;k=max(W/im.width,H/im.height);im=im.resize((max(W,round(im.width*k)),max(H,round(im.height*k))),Image.LANCZOS)
    l=(im.width-W)//2;y=int((im.height-H)*.4);im.crop((l,y,l+W,y+H)).save(f'{S}ph/{q}.webp','WEBP',quality=46,method=6)
    return q,dict(a=nm.get(o,'inconnu'),l={'CC-BY':'CC BY 4.0','CC-BY-SA':'CC BY-SA 4.0','CC0':'CC0','PD':'domaine public'}[li],f='inat:'+p)
with ThreadPoolExecutor(8) as t:
    for q,c in t.map(f,J): cr[q]=c
json.dump(cr,open(S+'ph/credits.json','w'),ensure_ascii=False);print(len(J),len(cr),sum(1 for q,c in cr.items() if c['a']=='inconnu'))
