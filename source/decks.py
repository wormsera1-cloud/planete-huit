# réunit les paquets de données (animaux, sport, villes) au format du jeu ; exec dans build.py
def decks(countries):
    A='/tmp/w/src/'; REGC={c[0]:c[2] for c in countries}; NAT={c[0]:c[1] for c in countries}; L=[]
    ZA={'Europe':'E','Afrique':'F','Asie':'A','Amériques':'M','Océanie':'O'}
    PAL=[('#7a45d6','#4b2596'),('#c23a4b','#7d1a33'),('#0f8a5f','#07543b'),('#1769d2','#0c3f8c'),('#a06a00','#5f3d00')]
    W=lambda s,p,un,le,ce,sa,fem=0,reg=None,t=None:dict(s=s,p=p,un=un,le=le,ce=ce,sa=sa,fem=fem,reg=reg,t=t)
    an=json.load(open(A+'an/decks.json'))
    FI=json.load(open(A+'an/fiches.json'))
    for d in an:
        for i in d['items']: i[3]['f']=FI[i[0]]
        d['u']='an'; d['w']=W('animal','animaux','Un animal','l’animal','cet animal','son') if d['id']!='oi' else W('oiseau','oiseaux','Un oiseau','l’oiseau','cet oiseau','son')
        if d['id']=='mam': d['w'].update(s='mammifère',p='mammifères',un='Un mammifère',le='le mammifère',ce='ce mammifère')
        d['reg']=['Monde','Europe','Afrique','Asie','Amériques','Océanie'];d['rz']=['','E','F','A','M','O'];d['tab']={'mam':'Mammifères','oi':'Oiseaux','mix':'Animaux'}[d['id']]
        L.append(d)
    J=W('joueur','joueurs','Un joueur','le joueur','ce joueur','sa')
    for id,n,e,ver,w,tab in[('foot','Football','⚽',21,J,'Joueurs'),('ten','Tennis','🎾',22,J,'Joueurs'),('bas','Basket','🏀',23,J,'Joueurs'),('f1','Formule 1','🏎️',24,W('pilote','pilotes','Un pilote','le pilote','ce pilote','sa'),'Pilotes'),('vil','Villes','🏙️',2,W('ville','villes','Une ville','la ville','cette ville','sa',1),'Villes')]:
        s=json.load(open(f'{A}{id}/deck.json')); I=sorted(s['items'],key=lambda o:-(o['v'].get('celebrite') or o['v'].get('celeb') or 0)); vil=id=='vil'
        cats=s['cats']; pre=s['pre']
        if vil:
            cats=[c for c in cats if c['id']!='agglo']
            for o in I:
                if o['nom']=='Jakarta': o['v'].pop('soleil',None)
                if o['nom']=='Lisbonne': o['v']['alt']=None
            SW={'vil3':'pop alt densite surface metro metrokm celeb paris','vil4':'paris equat alt soleil pluie froid rchaud celeb'}
            for p in pre: p['k']=SW.get(p['id'],p['k'])
        if id=='bas':
            for o in I:
                if o['nom']=='Patrick Ewing': o['v']['titres']=0
        ids=[c['id'] for c in cats]; out=[]
        for c in cats:
            c={k:v for k,v in c.items() if v not in(None,'',0)}
            if c['id'] in('naissance','jeune','ancien') and id!='vil': c['yr']=1; c.pop('u',None)
            if id=='bas' and c['id']=='naissance': c.update(n='Les plus jeunes',t='Année de naissance')
            c['v']=[o['v'].get(c['id']) for o in I]; out.append(c)
        for i,p in enumerate(pre):
            assert len(p['k'].split())==8 and all(k in ids for k in p['k'].split()),(id,p)
            p['c']=PAL[i%5]; p['id']=id+p['id']
        items=[[o['q'],o['nom'],ZA.get(REGC.get(o['z']),'') if vil else ('A' if o.get('actif') else 'L'),{k:v for k,v in dict(e=e,k=o['k'],i=o.get('info'),z=o['z'],an=o.get('an'),p=o.get('p')).items() if v is not None}] for o in I]
        L.append(dict(id=id,u='geo' if vil else 'sp',n=n,e=e,ver=ver,tab=tab,w=w,items=items,cats=out,pre=pre,reg=['Monde','Europe','Afrique','Asie','Amériques','Océanie'] if vil else ['Tous','En activité','Légendes'],rz=['','E','F','A','M','O'] if vil else ['','A','L']))
    return L
def packs(OUT):
    """photos : p-an.js, p-sp.js, p-vi.js ; chaque entrée = [webp base64, auteur, licence, fichier]"""
    import urllib.parse
    F=[]
    for n,d,imgs in(('an','an/ph','an/imgs.json'),('sp','spo_ph','spo_imgs.json'),('vi','vil_ph','villes_imgs.json')):
        D='/tmp/w/src/'+d; C=json.load(open(D+'/credits.json')) if os.path.exists(D+'/credits.json') else {}; P={}
        for x in json.load(open('/tmp/w/src/'+imgs)):
            f=f"{D}/{x['q']}.webp"
            if os.path.exists(f) and x['q'] in C: c=C[x['q']];P[x['q']]=[base64.b64encode(open(f,'rb').read()).decode(),c['a'],c['l'],c['f']]
        t='Object.assign(window.PH=window.PH||{},'+json.dumps(P,ensure_ascii=False,separators=(',',':'))+');window.PHOK&&PHOK();'
        h=hashlib.sha1(t.encode()).hexdigest()[:8]; fn=f'p-{n}.{h}.js'; F.append(fn)
        for o in OUT: open(o+fn,'w').write(t)
        print('photos',n,len(P),len(t)//1024,'Ko')
    return F
