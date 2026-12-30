#!/usr/bin/env python3
# Telechargements pour vil.py (relancable : ce qui existe n'est pas repris)
import json,os,re,subprocess,sys,time,urllib.parse
D='/tmp/w/src/vil/'; UA='planete-huit-build/1.0'
def curl(url,data=None):
    for i in range(5):
        cmd=['curl','-s','-m','120','-A',UA,'-w','\n%{http_code}',url]
        for k,v in (data or {}).items(): cmd+=['--data-urlencode',k+'='+v]
        out=subprocess.run(cmd,capture_output=True,text=True).stdout
        body,code=out.rsplit('\n',1)
        if code=='200': return body
        print('HTTP',code,url[:80],file=sys.stderr); time.sleep(10*(i+1))
    raise SystemExit('echec '+url)
def api(**p):
    time.sleep(3.1); p.update(format='json',formatversion='2',maxlag='5')
    return json.loads(curl('https://en.wikipedia.org/w/api.php',p))
def pages(titles,cache):
    """{titre demande: {title,qid,text}}"""
    f=D+cache; C=json.load(open(f)) if os.path.exists(f) else {}
    todo=[t for t in titles if t not in C]
    while todo:
        b=todo[:20]; acc={}; maps={}; cont={}
        while True:
            r=api(action='query',titles='|'.join(b),redirects='1',prop='revisions|pageprops',rvprop='content',rvslots='main',ppprop='wikibase_item',**cont)
            q=r['query']
            for k in ('normalized','redirects'):
                for m in q.get(k,[]): maps[m['from']]=m['to']
            for p in q['pages']:
                a=acc.setdefault(p['title'],{'title':p['title']})
                if 'pageprops' in p: a['qid']=p['pageprops']['wikibase_item']
                if 'revisions' in p: a['text']=p['revisions'][0]['slots']['main']['content']
            if 'continue' not in r: break
            cont=r['continue']
        for t in b:
            x=t
            for _ in range(3): x=maps.get(x,x)
            C[t]=acc.get(x,{'title':x})
        todo=todo[20:]; json.dump(C,open(f,'w')); print(cache,len(todo),file=sys.stderr)
    return C
