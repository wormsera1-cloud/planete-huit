import json,glob,re,unicodedata,collections
R='/tmp/w/src/fus/v2/raw/geo/'
def L(f): return [{k:v['value'] for k,v in b.items()} for b in json.loads(open(f).read(),strict=False)['results']['bindings']]
def G(k): return [r for f in sorted(glob.glob(R+k+'_*.json')) for r in L(f)]
def qid(u): return u.split('/')[-1]
def norm(s): return re.sub(r'[^a-z0-9]','',unicodedata.normalize('NFD',s.lower().replace('œ','oe').replace('æ','ae')))
