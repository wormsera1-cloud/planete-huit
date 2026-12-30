import json,sys
sys.path.insert(0,'/tmp/w/build')
from vil_get import *
from vil_panel import *
C=json.load(open(D+'pages.json'))
V=' '.join('wd:'+C[c['en']]['qid'] for c in PANEL)
def q(name,body):
    f=D+name+'.json'
    if not os.path.exists(f):
        time.sleep(2)
        r=subprocess.run(['curl','-s','-m','120','-A',UA,'-H','Accept: application/sparql-results+json','https://query.wikidata.org/sparql','--data-urlencode','query='+body.replace('VV',V),'-o',f,'-w','%{http_code}'],capture_output=True,text=True)
        if r.stdout!='200': os.remove(f); raise SystemExit(name+' '+r.stdout)
    return [{k:v['value'] for k,v in b.items()} for b in json.load(open(f))['results']['bindings']]
base=q('wd_base','SELECT ?c ?fr ?sl ?coord ?inc ?prec WHERE{VALUES ?c{VV} ?c wikibase:sitelinks ?sl. OPTIONAL{?c rdfs:label ?fr FILTER(lang(?fr)="fr")} OPTIONAL{?c wdt:P625 ?coord} OPTIONAL{?c p:P571/psv:P571 [wikibase:timeValue ?inc;wikibase:timePrecision ?prec]}}')
pop=q('wd_pop','SELECT ?c ?v ?d ?rank WHERE{VALUES ?c{VV} ?c p:P1082 ?s. ?s ps:P1082 ?v; wikibase:rank ?rank. OPTIONAL{?s pq:P585 ?d}}')
alt=q('wd_alt','SELECT ?c ?v WHERE{VALUES ?c{VV} ?c p:P2044 ?s. ?s a wikibase:BestRank; psn:P2044/wikibase:quantityAmount ?v}')
area=q('wd_area','SELECT ?c ?v ?part WHERE{VALUES ?c{VV} ?c p:P2046 ?s. ?s a wikibase:BestRank; psn:P2046/wikibase:quantityAmount ?v. OPTIONAL{?s pq:P518 ?part}}')
