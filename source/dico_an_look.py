import json,sys,unicodedata
d=json.load(open('/tmp/w/src/fus/v2/an.json'));D,Q=d['dict'],d['q']
def norm(s): return ' '.join(''.join(c for c in unicodedata.normalize('NFD',s.lower().replace('œ','oe')) if not unicodedata.combining(c)).replace('-',' ').replace("'",' ').replace('’',' ').split())
for w in sys.argv[1].split(';'):
    r=[i for i,x in enumerate(D) if norm(w) in [norm(n) for n in [x['n']]+x.get('al',[])]]
    if not r: print(w,': ABSENT');continue
    for i in r:
        x=D[i]; print(w,'->',x['n'],x['c'],x['p'],'|',len([q for q in Q if i in q['a']]),'|',', '.join(q['t'].replace('Un animal ','An ').replace('Un mammifère ','Mam ').replace('Un oiseau ','Ois ')[:30] for q in Q if i in q['a'] and 'lettre' not in q['t']) if len(sys.argv)>2 else '')
