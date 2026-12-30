import json,glob,re
def strip(s): return re.sub('<[^>]+>','',s or '')
def load():
    D=json.load(open('/tmp/w/build/data/fus_DATA.json'))
    iso=[c[0] for c in D['countries']]; out={}
    for f in glob.glob('/tmp/w/src/factbook.json-master/*/*.json'):
        try: d=json.load(open(f))
        except Exception: continue
        t=d.get('Communications',{}).get('Internet country code',{}).get('text','')
        m=re.match(r'\.([a-z]{2})\b',t)
        if not m: continue
        k=m.group(1).upper().replace('UK','GB')
        if k in iso and k not in out and f.split('/')[-1] not in ('gz.json','we.json'): out[k]=d
    return out
