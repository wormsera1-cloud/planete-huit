exec(open('/tmp/w/build/dico_sp_test.py').read().split("exec(open('/tmp/w/build/dico_sp_cas.py')")[0])
import glob
R='/tmp/w/src/fus/v2/raw/sp/'
sel=json.load(open(R+'f_sel2.json'))
lab=collections.defaultdict(set)
for f in glob.glob(R+'f_att_*.json'):
    for r in json.load(open(f)):
        if r['k'] in('fr','en','mul'): lab[norm(r['v'])].add(r['p'])
mem=collections.defaultdict(set)
for f in glob.glob(R+'sq_*.json'):
    if f.endswith(('qid.json','ids.json')): continue
    for r in json.load(open(f)): mem[r['p']].add(f.split('sq_')[1][:-5])
for w in sys.argv[1].split(','):
    r=find('footballeur',w)
    print(w,'=>',[(D[i]['n'],D[i]['p'],[q['t'].split('joué ')[1][:22] for q in Q if i in q['a'] and 'qui a joué ' in q['t']]) for i in r][:4], [(q,sel.get(q),sorted(mem[q])) for q in lab.get(norm(w),())][:3] if not r else '')
