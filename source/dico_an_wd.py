import subprocess,time,os,json
R='/tmp/w/src/fus/v2/raw/an/'
def q(sp,out,tries=3):
    if os.path.exists(R+out) and os.path.getsize(R+out)>0: return json.load(open(R+out))
    for i in range(tries):
        r=subprocess.run(['curl','-s','-D',R+'h.txt','-m','75','https://query.wikidata.org/sparql','-H','Accept: application/sparql-results+json','-A','planete-huit-build/1.0 (free educational game)','--data-urlencode','query='+sp,'-o',R+'tmp.json','-w','%{http_code}'],capture_output=True,text=True)
        time.sleep(3)
        if r.stdout=='200':
            try:
                b=json.load(open(R+'tmp.json'))['results']['bindings']
                res=[{k:v['value'].replace('http://www.wikidata.org/entity/','') for k,v in x.items()} for x in b]
                json.dump(res,open(R+out,'w'),ensure_ascii=False); return res
            except Exception as e: print(out,'json incomplet')
        else:
            print(out,r.stdout)
            if r.stdout=='429':
                h=[l for l in open(R+'h.txt') if l.lower().startswith('retry-after')]
                time.sleep(int(h[0].split(':')[1]) if h else 60)
            else: time.sleep(8)
    return None
