import json,sys
exec(open('/tmp/w/build/fus_an_get.py').read().split('def get')[0].replace('import json,subprocess,time,os,re,sys','import json,sys'))
exec('def animals'+open('/tmp/w/build/fus_an_get.py').read().split('def animals')[1].split('A=animals()')[0])
A=animals();D=json.load(open(W+'digest.json'))
T={o['n']:o for o in json.load(open('/tmp/w/src/an/tab.json'))}
o=sorted(A.values(),key=lambda a:(a['c'],T.get(a['la'],{}).get('ord','~'),T.get(a['la'],{}).get('fam','~'),a['n']))
json.dump([a['q'] for a in o],open(W+'order.json','w'))
i,j=int(sys.argv[1]),int(sys.argv[2])
for a in o[i:j]:
    t=T.get(a['la'],{});d=D[a['q']]
    reg=' '.join(f'{k}{int(t[c])}' for k,c in(('V','dviande'),('I','dins'),('F','dfruit'),('P','dplante')) if t.get(c))
    print(f"## {a['q']} {a['n']} [{a['z']}] {reg}\n{d[0]}" + (f"\nD: {d[1]}" if d[1] else '') + (f"\nF: {d[2]}" if d[2] else ''))
