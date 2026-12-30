# défi fusée : corrige les listes, trie les réponses de la plus connue à la plus rare, écrit f-<hash>.js (exec dans build.py)
CONNUS={**dict.fromkeys(['Mouflon','Hippocampe','Limace','Escargot','Puce','Pou','Cigale','Éponge','Oursin','Langouste','Coquillage','Palourde','Puceron','Mouche tsé-tsé'],130),**dict.fromkeys(['Dodo','Dingo','Ouistiti','Phasme','Taon','Aoûtat','Bulot','Couteau','Coque','Rascasse','Poisson-chat','Bernard-l’ermite','Civette','Cloporte','Mille-pattes','Pluvier','Éphémère','Ormeau','Pétoncle'],90)}
def fusee():
    out={}
    for u in('geo','an','sp'):
        f2=f'/tmp/w/src/fus/v2/{u}.json';v2=os.path.exists(f2);d=json.load(open(f2 if v2 else f'/tmp/w/src/fus/{u}.json'));D=d['dict'];Qs=d['q'];ix={(x['n'],x['c']):i for i,x in enumerate(D)}
        drop=()
        if u=='sp':   # Formule 1 retirée à la demande d'Arthur
            no=('pilote','écurie de F1');keep=[i for i,x in enumerate(D) if x['c'] not in no];mp={i:k for k,i in enumerate(keep)}
            Qs=[z for z in Qs if z['c'] not in no and 'F1' not in z['t'] and 'Formule 1' not in z['t']]
            for z in Qs: z['a']=[mp[i] for i in z['a'] if i in mp]
            D=[D[i] for i in keep];ix={(x['n'],x['c']):i for i,x in enumerate(D)}
        if u=='geo' and not v2:
            pays={x['n'] for x in D if x['c']=='pays'}
            for x in D:
                if x['n']=='Pays-Bas' and x['c']=='pays': x['p']=345
                if x['c']!='pays' and x['n'] in pays: x['p']=min(x['p'],215)   # villes et fleuves homonymes d'un pays
            q=lambda t:next(z for z in Qs if z['t'].startswith(t))
            def rm(t,*n): z=q(t);z['a']=[i for i in z['a'] if D[i]['n'] not in n]
            def add(t,*k): z=q(t);z['a']+=[ix[i] for i in k if ix[i] not in z['a']]
            RV=['Marne','Dordogne','Lot','Tarn','Isère','Somme','Charente','Adour','Allier','Oise','Cher','Vienne','Durance','Ardèche','Doubs','Aisne','Yonne','Sarthe','Indre','Drôme','Vilaine','Hérault','Aude','Var','Orne','Creuse','Loir','Aube','Mayenne','Ain']
            for k,n in enumerate(RV): ix[n,'fleuve']=len(D);D.append(dict(n=n,p=60-k,c='fleuve'))
            ix['Weser','fleuve']=len(D);D.append(dict(n='Weser',p=70,c='fleuve'));ix['Neckar','fleuve']=len(D);D.append(dict(n='Neckar',p=62,c='fleuve'))
            F=[(n,'fleuve') for n in RV]
            add("Un fleuve ou une rivière d'Europe",*F,('Weser','fleuve'),('Neckar','fleuve'));add('Un fleuve ou une rivière qui coule en France',*F);add('Un fleuve ou une rivière qui coule en Allemagne',('Weser','fleuve'),('Neckar','fleuve'))
            add('Un fleuve qui se jette dans la Méd',*[(n,'fleuve') for n in('Aude','Hérault','Var')])
            rm("Un pays dont aucun point",'Palestine');add('Un pays dont le plus haut sommet dépasse 6',('Argentine','pays'));rm("Une montagne ou un volcan d'Afrique",'Teide','Mont Sinaï');rm('Une ville qui a un métro','Astana','Hiroshima')
            drop=('Un pays dont le drapeau porte une croix',)
        if u=='an' and not v2: drop=('Un animal qui vit dans le désert','Un animal qui vit en montagne','Un félin à la robe','Un animal à longue trompe','Un animal rayé','Un animal qui peut vivre plus de 70','Un mammifère qui peut vivre 40','Un oiseau qui pond en général','Un oiseau qui ne pond en général','Un reptile qui a souvent plus de 20','Un oiseau qu’on trouve à Madagascar','Un animal qu’on trouve à Madagascar','Un oiseau qui peut vivre 30','Un mammifère surtout actif la nuit')
        if u=='an' and v2:
            for x in D:
                if x['n'] in CONNUS: x['p']=max(x['p'] or 0,CONNUS[x['n']])
                if (x['p'] or 0)<14: x['p']=60 if ' ' not in x['n'] else 30   # noms courants reliés à une page peu traduite
            Qs=[z for z in Qs if 'nom composé' not in z['t'] and 'trait d’union' not in z['t'] and not(z['t'].startswith(('Un poisson dont','Un reptile dont')) and 'lettre' in z['t'])]
        if u=='sp' and v2:
            for x in D:
                if x['n']=='Madjer' and x['c']=='footballeur': x['n']='João Victor Saraiva'   # homonyme (beach soccer) de Rabah Madjer
        for t in drop: assert any(z['t'].startswith(t) for z in Qs),t
        Qs=[z for z in Qs if not z['t'].startswith(tuple(drop) or '\0')]
        for z in Qs: assert len(set(z['a']))==len(z['a'])>=6,z['t']; z['a'].sort(key=lambda i:-(D[i]['p'] or 0))
        cl=sorted({x['c'] for x in D})
        out[u]=dict(c=cl,n=[[x['n'],cl.index(x['c'])]+([x['al']] if x.get('al') else []) for x in D],q=[[z['t'],z['c'],z['d'],z['a']] for z in Qs])
        print('fusée',u,len(D),'noms',len(Qs),'questions')
    return 'window.FUS='+json.dumps(out,ensure_ascii=False,separators=(',',':'))+';'
