# aide Wikidata : POST, 3 s entre requêtes, retry-after, cache par fichier
import json,os,time,urllib.request,urllib.parse,urllib.error
RAW='/tmp/w/src/fus/v2/raw/sp/'
UA='planete-huit-build/1.0 (free educational game)'
_last=[0]
def sparql(sp,name,tries=5):
    f=RAW+name+'.json'
    if os.path.exists(f): return json.load(open(f))
    for i in range(tries):
        time.sleep(max(0,_last[0]+3-time.time()))
        try:
            r=urllib.request.urlopen(urllib.request.Request('https://query.wikidata.org/sparql',data=urllib.parse.urlencode({'query':sp,'format':'json'}).encode(),headers={'User-Agent':UA}),timeout=90).read()
            _last[0]=time.time()
            d=[{k:v['value'].rsplit('/',1)[-1] if v['type']=='uri' else v['value'] for k,v in b.items()} for b in json.loads(r)['results']['bindings']]
            json.dump(d,open(f,'w'),ensure_ascii=False);return d
        except urllib.error.HTTPError as e:
            _last[0]=time.time();w=int(e.headers.get('retry-after') or 10*(i+1));print(name,e.code,'attente',w,flush=True);time.sleep(w)
        except Exception as e:
            _last[0]=time.time();print(name,e,flush=True);time.sleep(10*(i+1))
    raise RuntimeError('échec '+name)
def batched(ids,size,tpl,name):
    out=[];ids=sorted(ids,key=lambda q:int(q[1:]))
    import hashlib
    for i in range(0,len(ids),size):
        b=ids[i:i+size];v=' '.join('wd:'+x for x in b)
        h=hashlib.md5(v.encode()).hexdigest()[:8]
        try: out+=sparql(tpl.replace('@V',v),f'{name}_{h}',tries=3)
        except RuntimeError:
            if len(b)<20: raise
            out+=batched(b,size//2,tpl,name)
        if (i//size)%10==0: print(name,i,len(ids),flush=True)
    return out
