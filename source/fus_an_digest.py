# résumé de travail par animal (intro, description, faits) -> wiki/digest.json
import json,re,sys
sys.path.insert(0,'/tmp/w/build')
exec(open('/tmp/w/build/fus_an_get.py').read().split('def animals')[0].split("W='")[0])
W='/tmp/w/src/an/wiki/'
I=json.load(open(W+'intros.json'));F=json.load(open(W+'full.json'))
def clean(t):
    t=re.sub(r'<!--.*?-->','',t,flags=re.S); t=re.sub(r'<ref[^>]*/>','',t); t=re.sub(r'<ref.*?</ref>','',t,flags=re.S)
    t=re.sub(r'\{\{(?:convert|cvt)\|([^|}]*)\|([^|}]*?)(?:\|(to|and|-|–)\|([^|}]*)\|([^|}]*))?[^}]*\}\}',lambda m:f'{m[1]}-{m[4]} {m[5]}' if m[3] else f'{m[1]} {m[2]}',t)
    for _ in range(5): t=re.sub(r'\{\{[^{}]*\}\}','',t)
    t=re.sub(r'\{\|.*?\|\}','',t,flags=re.S)
    t=re.sub(r'\[\[(?:File|Image):(?:[^\[\]]|\[\[[^\]]*\]\])*\]\]','',t)
    t=re.sub(r'\[\[(?:[^|\]]*\|)?([^\]]*)\]\]',r'\1',t); t=re.sub(r"'{2,}|<[^>]+>|&nbsp;",'',t)
    return re.sub(r'\(\s*[;,]?\s*\)','',t)
def sents(t): return [s.strip() for s in re.split(r'(?<=[.!?])\s+(?=[A-Z])',re.sub(r'\s+',' ',t)) if len(s)>25]
def cut(l,n):
    o=''
    for s in l:
        if len(o)+len(s)>n: 
            if not o: o=s[:n]
            break
        o+=s+' '
    return o.strip()
D={}
for q in I:
    intro=sents(re.sub(r'\((?:[^()]|\([^()]*\))*\)','',I[q]))
    body=clean(F[q]); parts=re.split(r'\n==+\s*(.*?)\s*==+\s*\n',body)
    desc=''
    for h,x in zip(parts[1::2],parts[2::2]):
        if re.search(r'descri|appearance|characteristic|identification|plumage|morpholog|anatomy',h,re.I) and len(x.strip())>100:
            desc=cut(sents(x),300);break
    rest=sents(' '.join(parts[2::2]))
    facts=[s for s in rest if len(s)<170 and re.search(r'\b(can|are able|is able|only|largest|smallest|fastest|longest|unique|up to)\b',s) and re.search(r'^(The|It|They|This|Its|Their|Adults?|Males?|Females?|[A-Z]\w+s )',s)]
    facts.sort(key=lambda s:-len(re.findall(r'only|unique|largest|fastest|longest|sleep|swim|jump|dive|years|smell|hear|tool',s)))
    D[q]=(cut(intro,520),desc,cut(facts,230))
json.dump(D,open(W+'digest.json','w'),ensure_ascii=False)
