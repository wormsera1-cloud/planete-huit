# photos.py imgs.json dossier : vignettes Wikimedia Commons + crédits (reprend où il s'est arrêté)
import json,sys,os,time,subprocess,urllib.parse,re,html,io
from PIL import Image
L=json.load(open(sys.argv[1]));O=sys.argv[2];os.makedirs(O,exist_ok=True);CF=O+'/credits.json'
C=json.load(open(CF)) if os.path.exists(CF) else {}
def curl(u,out=None):
    for i in range(9):
        r=subprocess.run(['curl','-sL','-m','40','-D','/tmp/w/hd'+str(os.getpid()),'-A','planete-huit-build/1.0 (free educational game)','-w','\n%{http_code}',u],capture_output=True)
        b,c=r.stdout.rsplit(b'\n',1)
        if c==b'200': return b
        h=open('/tmp/w/hd'+str(os.getpid())).read().lower();ra=re.findall(r'retry-after: (\d+)',h);time.sleep(min(90,int(ra[-1])+1) if c==b'429' and ra else 3)
    return None
fn=lambda u:urllib.parse.unquote(u.split('FilePath/')[-1]).replace('_',' ')
import hashlib
def thumb(n):
    n=n.replace(' ','_');h=hashlib.md5(n.encode()).hexdigest();e=urllib.parse.quote(n)
    return f'https://upload.wikimedia.org/wikipedia/commons/thumb/{h[0]}/{h[:2]}/{e}/330px-{e}'+('.png' if n.lower().endswith('svg') else '.jpg' if n.lower().endswith(('tif','tiff')) else '')
MODE=sys.argv[-1]
todo=[] if MODE=='img' else [x for x in L if x.get('img') and x['q'] not in C]
for i in range(0,len(todo),40):
    b=todo[i:i+40]
    r=json.loads(curl('https://commons.wikimedia.org/w/api.php?action=query&format=json&prop=imageinfo&iiprop=url|extmetadata&iiurlwidth=330&iiextmetadatafilter=Artist|LicenseShortName&titles='+urllib.parse.quote('|'.join('File:'+fn(x['img']) for x in b))) or b'{}')
    P={p['title'][5:]:p['imageinfo'][0] for p in r.get('query',{}).get('pages',{}).values() if 'imageinfo' in p}
    nz={n['from'][5:]:n['to'][5:] for n in r.get('query',{}).get('normalized',[])}
    for x in b:
        n=fn(x['img']);p=P.get(nz.get(n,n))
        if p:
            m=p.get('extmetadata',{});a=html.unescape(re.sub('<[^>]+>',' ',m.get('Artist',{}).get('value','')));C[x['q']]=dict(u=p.get('thumburl') or p['url'],a=re.sub(r'\s+',' ',a).strip()[:60],l=m.get('LicenseShortName',{}).get('value',''),f=n)
        else: print('pas trouvé',x['n'],n)
    json.dump(C,open(CF,'w'),ensure_ascii=False);time.sleep(1)
W,H=200,150;top='portrait' in sys.argv
for x in ([] if MODE=='cred' else L):
    f=f"{O}/{x['q']}.webp"
    if os.path.exists(f) or not x.get('img'): continue
    b=curl(thumb(fn(x['img'])))
    try: im=Image.open(io.BytesIO(b)).convert('RGB')
    except Exception as e: print('image illisible',x['n']);continue
    if top: W,H=140,140
    k=max(W/im.width,H/im.height);im=im.resize((max(W,round(im.width*k)),max(H,round(im.height*k))),Image.LANCZOS)
    l=(im.width-W)//2;t=int((im.height-H)*(.12 if top else .4));im.crop((l,t,l+W,t+H)).save(f,'WEBP',quality=46,method=6);time.sleep(1)
print('fini',len([1 for x in L if os.path.exists(f"{O}/{x['q']}.webp")]),'/',len(L))
