# assemble les bases de traits -> tab.json : une ligne par espèce connue
import pyreadr,glob,json,re,math,csv,collections
import pandas as pd
A='/tmp/w/src/an/'
rd=lambda f:list(pyreadr.read_r(A+f+'.rda').values())[0]
R={}
for f in glob.glob(A+'b/*.tsv'):
    for l in open(f).read().split('\n')[1:]:
        if l: x,n,s=l.split('\t'); R[x]=dict(q=x.strip('<>').split('/')[-1],n=n.strip('"'),s=int(s.split('^')[0].strip('"')))
st=lambda v:re.sub(r'"@\w+$','',v).strip('"')
for f in glob.glob(A+'c/a*.tsv'):
    for l in open(f).read().split('\n')[1:]:
        if l:
            x,fr,lb,iu,im=l.split('\t'); R[x].update(fr=st(fr),l=st(lb),iu=iu.strip('<>').split('/')[-1],img=im.strip('<>'))
for f in glob.glob(A+'c/n*.tsv'):
    for l in open(f).read().split('\n')[1:]:
        if l: x,c=l.split('\t'); R[x].setdefault('cn',[]).append(st(c))
U={'Q174728':1,'Q11573':100,'Q174789':.1,'Q218593':2.54,'Q3710':30.48}
W=collections.defaultdict(list)
for f in glob.glob(A+'c/m*.tsv'):
    for l in open(f).read().split('\n')[1:]:
        if l:
            x,p,a,u,pt=l.split('\t'); u=u.strip('<>').split('/')[-1]
            if p.endswith('P2050>') and u in U: W[x].append(float(a)*U[u])
T={}
key=lambda d:d.Genus.astype(str)+' '+d.Species.astype(str)
def num(v):
    try: v=float(v)
    except: return None
    return None if math.isnan(v) or v<=-900 or v==0 else v
def tab(f):
    d=rd(f); d['k']=key(d); return d.drop_duplicates('k').set_index('k')
am=tab('amniota');pa=tab('pantheria');ag=tab('an_age');em=tab('elton_mammals');eb=tab('elton_birds');eu=tab('eubirds')
sl={}
ms={r['name'].lower():r for r in csv.DictReader(open(A+'msleep.csv'))}
SYN={'Panthera uncia':['Uncia uncia'],'Canis familiaris':['Canis lupus familiaris']}
out=[]
def get(d,k,c):
    for kk in [k]+SYN.get(k,[]):
        if kk in d.index: 
            v=num(d.at[kk,c]); 
            if v is not None: return v
for x,r in R.items():
    if 'fr' not in r or r['n'] not in am.index: continue
    k=r['n'];cl=am.at[k,'Class']; o=dict(q=r['q'],n=k,s=r['s'],cl=cl,fr=r['fr'],l=r['l'],cn=r.get('cn',[])[:6],iu=r['iu'],img=r['img'],ord=am.at[k,'Order'],fam=am.at[k,'Family'])
    A_=lambda c:get(am,k,c); P=lambda c:get(pa,k,c); G=lambda c:get(ag,k,c)
    o['poids']=A_('adult_body_mass_g') or P('AdultBodyMass_g') or G('Adult.weight..g.') or get(em,k,'BodyMass.Value') or get(eb,k,'BodyMass.Value')
    o['vie']=G('Maximum.longevity..yrs.') or A_('maximum_longevity_y') or A_('longevity_y') or (P('MaxLongevity_m') or 0)/12 or None
    o['long']=(P('AdultHeadBodyLen_mm') or 0)/10 or A_('adult_svl_cm')
    o['gest']=P('GestationLen_d') or A_('gestation_d') or (G('Gestation.Incubation..days.') if cl=='Mammalia' else None)
    o['incub']=A_('incubation_d') or (G('Gestation.Incubation..days.') if cl=='Aves' else None) or get(eu,k,'Incubation.period')
    o['portee']=A_('litter_or_clutch_size_n') or P('LitterSize') or G('Litter.Clutch.size')
    o['nais']=P('NeonateBodyMass_g') or A_('birth_or_hatching_weight_g') or G('Birth.weight..g.')
    o['oeuf']=A_('egg_mass_g') or get(eu,k,'Egg_MASS')
    o['matu']=(lambda l:sum(l)/len(l) if l else None)([v for v in(P('SexualMaturityAge_d'),A_('female_maturity_d'),G('Female.maturity..days.')) if v])
    o['sevr']=P('WeaningAge_d') or A_('weaning_d') or G('Weaning..days.')
    o['envol']=A_('fledging_age_d') or get(eu,k,'Fledging.period')
    o['aire']=P('GR_Area_km2');o['groupe']=P('SocialGrpSize') or P('PopulationGrpSize');o['terr']=P('HomeRange_km2');o['dens']=P('PopulationDensity_n.km2')
    o['lat']=P('GR_MidRangeLat_dd')
    o['ppan']=(P('LittersPerYear') or A_('litters_or_clutches_per_y') or G('Litters.Clutches.per.year'))
    e=em if cl=='Mammalia' else eb
    if k in e.index: 
        z=e.loc[k]; f=lambda *c:sum(float(z[q]) for q in c if num(z[q]) or z[q]==0)
        o['dviande']=f('Diet.Vend','Diet.Vect','Diet.Vfish','Diet.Vunk','Diet.Scav');o['dins']=f('Diet.Inv');o['dfruit']=f('Diet.Fruit','Diet.Nect');o['dplante']=f('Diet.PlantO','Diet.Seed')
    if W.get(x): o['env']=sum(W[x])/len(W[x])
    if k in eu.index: o['lenb']=num(eu.at[k,'LengthU_MEAN'])
    out.append({a:b for a,b in o.items() if b not in(None,[])})
out.sort(key=lambda o:-o['s'])
json.dump(out,open(A+'tab.json','w'),ensure_ascii=False)
if __name__=='__main__':
    for cl in('Mammalia','Aves','Reptilia'):
        l=[o for o in out if o['cl']==cl]; print(cl,len(l))
        t=l[:200]; print({c:sum(1 for o in t if c in o) for c in 'poids vie long gest incub portee nais oeuf matu sevr envol aire groupe terr dens ppan env lenb dviande'.split()})
    print(collections.Counter(o['iu'] for o in out))
