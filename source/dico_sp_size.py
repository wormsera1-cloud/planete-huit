import json,collections
d=json.load(open('/tmp/w/src/fus/v2/raw/sp/sp.travail.json'))
s=collections.Counter();a=collections.Counter()
for x in d['dict']:
    s[x['c']]+=len(json.dumps(x,ensure_ascii=False,separators=(',',':')).encode())+1
    if 'al' in x: a[x['c']]+=len(json.dumps(x['al'],ensure_ascii=False,separators=(',',':')).encode())+6
print('entrées',dict(s));print('alias',dict(a))
print('listes',len(json.dumps(d['q'],separators=(',',':'),ensure_ascii=False).encode()))
import random;random.seed(2)
print(random.sample([x for x in d['dict'] if x['c']=='footballeur' and 'al' in x],25))
