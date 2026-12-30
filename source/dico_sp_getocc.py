import sys,json
sys.path.insert(0,'/tmp/w/build')
from dico_sp_wd import *
sel=json.load(open(RAW+'f_sel2.json'))
batched(sel,1000,'SELECT ?p WHERE { VALUES ?p {@V} ?p wdt:P106 wd:Q937857 }','f_occ')
