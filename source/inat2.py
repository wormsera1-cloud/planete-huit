# 6 photos candidates par espèce (au plus une par auteur), planches de contrôle
import json,collections,subprocess,os,io,gzip,csv
from concurrent.futures import ThreadPoolExecutor
from PIL import Image,ImageDraw
S='/tmp/w/src/an/';T=json.load(open(S+'inat_tax.json'));C=S+'cand/';os.makedirs(C,exist_ok=True)
G=collections.defaultdict(list)
for l in open('/tmp/pho.tsv'):
    t,p,o,e,li,ob=l.rstrip().split('\t')
    if all(o!=x[1] for x in G[t]): G[t].append((p,o,e,li,ob))
nm={}
N={x['q']:x['n'] for x in json.load(open(S+'imgs.json'))}
J=[(T[t],i,*x) for t,l in G.items() for i,x in enumerate(l[:: max(1,len(l)//6)][:6])]
def f(j):
    q,i,p,o,e,li,ob=j;fn=f'{C}{q}_{i}.jpg'
    if not os.path.exists(fn): subprocess.run(['curl','-sf','-m','40','-o',fn,f'https://inaturalist-open-data.s3.amazonaws.com/photos/{p}/medium.{e}'])
with ThreadPoolExecutor(8) as t: list(t.map(f,J))
json.dump({f'{j[0]}_{j[1]}':j[2:] for j in J},open(S+'cand.json','w'))
qs=sorted({j[0] for j in J},key=lambda q:N[q]);print(len(qs),'espèces ; sans :',[N[q] for q in T.values() if q not in qs])
R=7;W=200;H=150
for k in range(0,len(qs),2*R):
    im=Image.new('RGB',(2*(6*W//2+60)+0,R*(H//1)),'white') if 0 else Image.new('RGB',(2*6*150,R*130),'white');d=ImageDraw.Draw(im)
    for m,q in enumerate(qs[k:k+2*R]):
        x0=(m//R)*900;y=(m%R)*130;d.text((x0+4,y+1),f'{k+m} {N[q]}',fill='black')
        for i in range(6):
            try: a=Image.open(f'{C}{q}_{i}.jpg').convert('RGB')
            except Exception: continue
            z=max(148/a.width,111/a.height);a=a.resize((int(a.width*z)+1,int(a.height*z)+1));l=(a.width-148)//2;u=int((a.height-111)*.4);im.paste(a.crop((l,u,l+148,u+111)),(x0+i*150,y+15))
    im.save(f'/tmp/w/sh/c{k//(2*R):02}.png')
json.dump(qs,open(S+'cand_ord.json','w'))
