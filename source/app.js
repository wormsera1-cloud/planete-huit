{
const $=s=>document.querySelector(s), app=$('#app');
const esc=s=>String(s).replace(/[&<>"']/g,c=>'&#'+c.charCodeAt(0)+';');
/* un paquet = une série d'éléments (pays, villes, animaux, joueurs) et ses classements ; CO et CA désignent toujours le paquet en cours */
let CO=DATA.countries,CA=DATA.cats,BY,PRE,REG,GRP,D;
const X=i=>CO[i][3];
const LAND=DATA.rest+CO.map(c=>c[3].m).join('');
const iso=z=>String.fromCodePoint(...[...z].map(c=>127397+c.charCodeAt()));
const PAYS=Object.fromEntries(DATA.countries.map(c=>[c[0],c[1]]));
/* photos : fichiers à part, chargés après le jeu */
window.PH=window.PH||{};const BU={};
function pic(q){if(BU[q])return BU[q];const p=PH[q];if(!p)return'';const b=atob(p[0]),a=new Uint8Array(b.length);for(let i=0;i<b.length;i++)a[i]=b.charCodeAt(i);return BU[q]=URL.createObjectURL(new Blob([a],{type:'image/webp'}))}
const hasPic=i=>D.id!=='pays'&&!!PH[CO[i][0]];
const small=i=>D.id==='pays'?iso(CO[i][0]):D.u==='sp'&&X(i).z?iso(X(i).z):X(i).e;
/* l'image d'un élément : drapeau, photo, ou emoji si la photo manque */
const flag=i=>hasPic(i)?`<img class="ph" src="${pic(CO[i][0])}" alt="" loading="lazy">`:small(i);
const bigPic=i=>hasPic(i)?`<img class="bph" src="${pic(CO[i][0])}" alt="">`:`<div class="bigflag">${small(i)}</div>`;
const sub=i=>D.id==='pays'?X(i).c:D.id==='vil'?X(i).i:D.u==='sp'?[PAYS[X(i).z],X(i).i].filter(Boolean).join(', '):(X(i).f?.fam||X(i).la);
const CAP=100;

/* ---------- classements : rang de chaque élément dans chaque catégorie ---------- */
function rank(d){if(d.ranked)return;d.ranked=true;for(const c of d.cats){
  const l=c.v.map((v,i)=>[v,i]).filter(x=>x[0]!=null&&!(c.z&&x[0]<=0)).sort((a,b)=>c.asc?a[0]-b[0]:b[0]-a[0]);
  c.r=Array(d.items.length).fill(null);c.list=l.map(x=>x[1]);
  l.forEach(([v,i],k)=>{c.r[i]=k&&l[k-1][0]===v?c.r[l[k-1][1]]:k+1});
}}
const pts=(cat,ct)=>Math.min(CAP,CA[cat].r[ct]??CAP);
const rkTxt=(cat,ct)=>{const r=CA[cat].r[ct];return r==null||r>CAP?'100+':r};
const rkCls=p=>p<=10?'r1':p<=25?'r2':p<=50?'r3':p<CAP?'r4':'r5';
const fmt=(c,v)=>{
  if(v==null)return c.z?'Aucune donnée ou zéro':'Pas de donnée';
  if(c.lab)return c.lab[v];if(c.yr)return String(v);if(c.u==='kg'&&Math.abs(v)<1)return fmt({u:'g'},v*1000);if(c.u==='g'&&v>=10000)return fmt({u:'kg'},v/1000);
  const a=Math.abs(v), n=a>=1e6?new Intl.NumberFormat('fr-FR',{notation:'compact',compactDisplay:'long',maximumFractionDigits:a>=1e9||a<1e8?2:0}).format(v):v.toLocaleString('fr-FR',{maximumFractionDigits:a>=1000?0:a>=100?1:2});
  return n+(c.u?(a>=1e6&&!/[$³²]/.test(c.u[0])?(/^[aeiouhéîœ]/i.test(c.u)?' d’':' de '):' ')+c.u:'');
};

/* ---------- préréglages ---------- */
const PRE0=[
 {id:'classique',n:'Classique',e:'🎯',c:['#7a45d6','#4b2596'],k:'population football petit criminalite tourisme pib gaz cafe'},
 {id:'monde',n:'Tour du monde',e:'🌍',c:['#0f8a5f','#07543b'],k:'superficie sommet cotes foret unesco voisins langues tourisme'},
 {id:'gourmand',n:'Gourmand',e:'🍷',c:['#c23a4b','#7d1a33'],k:'cafe cacao vin fromage miel huileolive avocats bananes'},
 {id:'fruits',n:'Primeur',e:'🍓',c:['#d13b2e','#8a1f22'],k:'bananes pommes oranges ananas mangues fraises pasteques tomates'},
 {id:'ferme',n:'À la ferme',e:'🐄',c:['#4e8a1f','#2c5710'],k:'vaches moutons poulets porcs ble mais patates tomates'},
 {id:'sport',n:'Sport',e:'🏅',c:['#1769d2','#0c3f8c'],k:'football football_f medailles or_hiver rugby basket tennis taille'},
 {id:'argent',n:'Argent',e:'💰',c:['#a06a00','#5f3d00'],k:'pib pibhab milliardaires exportations reserves inflation investissements chomage'},
 {id:'mines',n:'Matières premières',e:'⛏️',c:['#5b6472','#343b47'],k:'or argent cuivre acier petrole gaz charbon phosphate'},
 {id:'energie',n:'Énergie',e:'⚡',c:['#d2570e','#83300a'],k:'petrole gaz charbon solaire eolien hydro nucleaire co2hab'},
 {id:'societe',n:'Vie quotidienne',e:'🏙️',c:['#0b7f92','#064b5a'],k:'esperance fecondite age alcool tabac internet medecins bonheur'},
 {id:'extremes',n:'Extrêmes',e:'🌡️',c:['#2b56c9','#173585'],k:'chaud froid sec pluie sommet petit densite vide'},
];
const RND=['#8a35c9','#521a86'], OWN=['#c22f7b','#7a1650'];
const KNOWN=new Set('FR ES IT DE GB IE PT BE NL CH AT SE NO DK FI IS PL CZ GR HU RO UA RU TR HR RS BG US CA MX CU BR AR CL PE CO VE UY BO EC JM CR PA CN JP KR KP IN PK BD LK NP TH VN ID MY SG PH KH AU NZ FJ SA AE QA IL IR IQ SY LB JO AF KZ MN EG MA DZ TN LY SN ML CI GH NG CM CD KE ET TZ MG ZA ZW NA LU MC'.split(' '));
const STY=['Classique','Inversé','Tout d’un coup'],STX=()=>[D.w.un+' arrive, choisissez sa catégorie.','Une catégorie arrive, choisissez '+D.w.le+'.','Les 8 '+D.w.p+' sont visibles, rangez-'+(D.w.fem?'les':'les')+' librement puis validez.'];
const REG0=['Monde','Europe','Afrique','Asie','Amériques','Océanie'];
const DK=[{id:'pays',u:'geo',n:'Pays',e:'🌍',ver:DATA.ver,tab:'Pays',items:DATA.countries,cats:DATA.cats,pre:PRE0,reg:REG0,rz:['',...REG0.slice(1)],w:{s:'pays',p:'pays',un:'Un pays',le:'le pays',ce:'ce pays',sa:'sa',fem:0}},...(window.DECKS||[])];
const UN=[{id:'geo',n:'Géographie',e:'🌍',c:['#6d3fc4','#40207f'],st:['🏔️','🏝️'],d:['pays','vil'],t:'8 pays, 8 classements, le plus petit total gagne'},{id:'an',n:'Animaux',e:'🦁',c:['#0f8a5f','#07543b'],st:['🦁','🦜'],d:['mix','mam','oi'],t:'8 animaux, 8 classements, le plus petit total gagne'},{id:'sp',n:'Sport',e:'⚽',c:['#1769d2','#0c3f8c'],st:['⚽','🎾'],d:['foot','ten','bas'],t:'8 champions, 8 classements, le plus petit total gagne'}];
const deckOf=id=>DK.find(d=>d.id===id)||DK[0];
const un=()=>UN.find(u=>u.id===D.u);
function setDeck(id){const d=deckOf(id);if(D===d)return;D=d;rank(d);CO=d.items;CA=d.cats;BY=Object.fromEntries(CA.map((c,i)=>[c.id,i]));REG=d.reg;GRP=[...new Set(CA.map(c=>c.g))];
  PRE=d.pre.map(p=>({...p,k:p.k.split(' ').filter(x=>x in BY)})).filter(p=>p.k.length===8);if(typeof M!=='undefined'&&M){M.deck=d.id;M.opt.reg=0}}
const known=i=>D.id==='pays'?KNOWN.has(CO[i][0]):!!X(i).k;
const inReg=(i,r)=>!r||(D.id==='pays'||D.u==='sp'?CO[i][2]===D.rz[r]:CO[i][2].includes(D.rz[r]));
const cap1=t=>t[0].toUpperCase()+t.slice(1);

/* ---------- mémoire du téléphone ---------- */
const KEY='planete8';
let M={deck:'pays',jh:{},jg:null,jq:null,jf:null,eq:null,fus:{},fd:{},fb:{},fav:{},best:{},qb:{},day:{},hist:[],own:[],names:['Joueur 1','Joueur 2'],opt:{style:0,qlen:0,qtype:0,lvl:1,reg:0,mode:0,joker:true,tip:true,hide:false},game:null};
try{const s=JSON.parse(localStorage.getItem(KEY));if(s)M={...M,...s,opt:{...M.opt,...s.opt}}}catch{}
{const d=M.deck==='f1'?'foot':M.deck,r=M.opt.reg;setDeck(d);M.opt.reg=r}
const save=()=>{try{localStorage.setItem(KEY,JSON.stringify(M))}catch{}};

/* ---------- tirage ---------- */
const rng=a=>()=>{a|=0;a=a+0x6D2B79F5|0;let t=Math.imul(a^a>>>15,1|a);t=t+Math.imul(t^t>>>7,61|t)^t;return((t^t>>>14)>>>0)/4294967296};
const shuf=(a,r)=>{a=[...a];for(let i=a.length-1;i>0;i--){const j=r()*(i+1)|0;[a[i],a[j]]=[a[j],a[i]]}return a};
/* affectation parfaite : programmation dynamique sur les 256 sous-ensembles de catégories */
function optimal(cats,ct){
  const N=1<<8,d=new Float64Array(N).fill(1e9),from=new Int8Array(N);d[0]=0;
  for(let m=0;m<N;m++){let i=0,x=m;while(x){i+=x&1;x>>=1} if(i>7)continue;
    for(let j=0;j<8;j++)if(!(m>>j&1)){const s=d[m]+pts(cats[j],ct[i]);if(s<d[m|1<<j]){d[m|1<<j]=s;from[m|1<<j]=j}}}
  const a=[];let m=N-1;for(let i=7;i>=0;i--){a[i]=from[m];m^=1<<a[i]}
  return{score:d[N-1],at:a};
}
function deal(cats,seed,lvl,reg){
  const r=rng(seed);
  let pool=CO.map((_,i)=>i).filter(i=>inReg(i,reg)&&(lvl||known(i)));if(pool.length<12)pool=CO.map((_,i)=>i).filter(i=>inReg(i,reg));if(pool.length<12)pool=CO.map((_,i)=>i);
  /* on évite les pays sans donnée dans les catégories qui ne sont pas des productions */
  const ok=pool.filter(i=>cats.every(c=>CA[c].z||CA[c].v[i]!=null));
  if(ok.length>=12)pool=ok;
  let best=null,bs=1e9;
  for(let k=0;k<40;k++){const s=shuf(pool,r).slice(0,9),o=optimal(cats,s).score;if(o<bs){bs=o;best=s}if(o<=(lvl?230:170))return s}
  return best;
}
const fk=i=>(D.id==='pays'?'':D.id+'/')+CA[i].id;
const fv=i=>M.fav[fk(i)]||0;
/* tirage pondéré : une favorite sort plus souvent, une exclue jamais ; neutre pour la grille du jour */
const drawOrder=(r,neutral)=>neutral?shuf(CA.map((_,i)=>i),r):CA.map((_,i)=>[fv(i)<0?-1:Math.pow(r(),fv(i)>0?1/6:1),i]).sort((a,b)=>b[0]-a[0]).filter((x,k,l)=>x[0]>=0||l.filter(y=>y[0]>=0).length<12).map(x=>x[1]);
function randomCats(keep=[],r=Math.random,neutral=false){
  const out=[...keep],used=new Set(keep.map(i=>CA[i].f||CA[i].id)),n={};keep.forEach(i=>n[CA[i].g]=(n[CA[i].g]||0)+1);
  const fill=max=>{for(const i of drawOrder(r,neutral)){if(out.length>7)return;const c=CA[i],f=c.f||c.id;if(used.has(f)||(n[c.g]||0)>=max)continue;out.push(i);used.add(f);n[c.g]=(n[c.g]||0)+1}};
  fill(2);fill(9);return out.slice(0,8);
}
const b36=(n,l)=>n.toString(36).padStart(l,'0');
const code=g=>(b36(D.ver,2)+b36(g.style*12+g.lvl*6+g.reg,1)+g.cats.map(c=>b36(c,2)).join('')+b36(g.seed,5)).toUpperCase();
function decode(t){t=t.toLowerCase().replace(/[^a-z0-9]/g,'');if(t.length!==24)return'Ce code est incomplet.';
  const dk=DK.find(d=>d.ver===parseInt(t.slice(0,2),36));if(!dk)return'Ce code vient d’une autre version du jeu.';setDeck(dk.id);
  const o=parseInt(t[2],36),cats=[];for(let i=0;i<8;i++)cats.push(parseInt(t.substr(3+i*2,2),36));
  if(o>35||cats.some(c=>!(c<CA.length))||new Set(cats).size<8)return'Ce code n’est pas valide.';
  return{cats,style:o/12|0,lvl:(o%12)/6|0,reg:o%6,seed:parseInt(t.slice(19),36)}}

/* ---------- partie ---------- */
let V={s:'home'},timer=0,busy=false,SM=false;/* SM : on choisit un jeu pour le salon, tout se lance chez tout le monde */
const theme=c=>{app.style.setProperty('--c',c[0]);app.style.setProperty('--c2',c[1]);document.body.style.background=c[1];document.querySelector('meta[name=theme-color]').content=c[0]};
function start(cats,src,o={}){
  if(SM&&!o.sal)return sask(mkG(cats,src,o));
  const g={ver:D.ver,deck:D.id,cats,src,col:src.c,seed:o.seed??Math.random()*36**5|0,style:o.style??M.opt.style,lvl:o.lvl??M.opt.lvl,reg:o.reg??M.opt.reg,joker:!o.day&&M.opt.joker,tip:o.day?!o.hide&&o.tip!==false:M.opt.tip&&!M.opt.hide,hide:o.day?!!o.hide:M.opt.hide,
    names:M.opt.mode&&!o.day?M.names.slice():['Équipe'],cur:0,runs:[]};
  const s=deal(cats,g.seed,g.lvl,g.reg);
  const sq=shuf([0,1,2,3,4,5,6,7],rng(g.seed+7));if(o.day)g.day=o.day;if(o.sal)g.sal=o.sal;
  g.runs=g.names.map(()=>({ct:s.slice(0,8),spare:s[8],pos:0,at:Array(8).fill(null),sq,jk:false}));
  M.game=g;if(g.sal)M.sg=g;else if(g.day)M.jg=g;save();
  go(g.names.length>1?{s:'pass'}:{s:'play',spin:true});
}
const run=()=>M.game.runs[M.game.cur];
const total=(g,r)=>r.at.reduce((s,j,i)=>j==null?s:s+pts(g.cats[j],r.ct[i]),0);
/* classique : x = catégorie choisie pour le pays en cours ; inverse : x = pays choisi pour la catégorie en cours */
function place(x){
  const g=M.game,r=run(),inv=g.style===1;if(busy||r.pos>7||(inv?r.at[x]!=null:r.at.includes(x)))return;
  const i=inv?x:r.pos,j=inv?r.sq[r.pos]:x,sc=(a,b)=>pts(g.cats[b],r.ct[a]),p=sc(i,j),all=[0,1,2,3,4,5,6,7];
  const free=inv?all.filter(k=>r.at[k]==null):all.filter(k=>!r.at.includes(k));
  const val=k=>inv?sc(k,j):sc(i,k),b=free.reduce((a,k)=>val(k)<val(a)?k:a,x);
  r.at[i]=j;r.pos++;save();
  busy=true;draw({pop:x,prev:inv?j:r.ct[i]});
  if(!g.hide){
    if(p<=5)toast(p===1?(D.u==='geo'?'Numéro 1 mondial !':'Numéro 1 !'):'Excellent, rang '+p+' !','',2600);
    else if(g.tip&&val(b)<p)toast('Meilleur choix : '+(inv?CO[r.ct[b]][1]:CA[g.cats[b]].n),'Rang '+(inv?rkTxt(g.cats[j],r.ct[b]):rkTxt(g.cats[b],r.ct[i])),3200);
    else if(g.tip)toast('C’était le meilleur choix possible','',2600);
  }
  setTimeout(()=>{busy=false;if(V.s!=='play'||M.game!==g)return;
    if(r.pos<8){const s=$('.sheet');go({s:'play',spin:true});if(s)app.append(s);return}
    if(g.cur<g.names.length-1){g.cur++;save();return go({s:'pass'})}
    finish()},r.pos<8?1000:2200);
}
/* tout d'un coup : on associe librement, on corrige, puis on valide */
function tapC(i){const r=run();if(V.cat!=null){assign(i,V.cat);return}
  if(r.at[i]!=null&&V.sel===i){r.at[i]=null;V.sel=null}else V.sel=V.sel===i?null:i;save();draw()}
function tapS(j){const r=run(),i=r.at.indexOf(j);if(V.sel!=null)return assign(V.sel,j);if(i>=0){V.sel=i;return draw()}V.cat=V.cat===j?null:j;draw()}
function assign(i,j){const r=run(),old=r.at.indexOf(j),had=r.at[i];if(old>=0&&old!==i)r.at[old]=had;r.at[i]=j;V.sel=V.cat=null;r.pos=0;save();draw({pop:j})}
function validate(){const g=M.game,r=run();if(r.at.some(x=>x==null))return;r.pos=8;save();if(g.cur<g.names.length-1){g.cur++;save();return go({s:'pass'})}finish()}
const sKey=(id,st)=>(D.id==='pays'||id.startsWith(D.id)?'':D.id+'/')+id+(st?':'+st:'');
function finish(){
  const g=M.game;
  g.end=g.runs.map(r=>({t:total(g,r),o:optimal(g.cats,r.ct)}));
  const k=sKey(g.src.id,g.style),t=Math.min(...g.end.map(e=>e.t));
  const o1=g.end[0].o.score;if(g.sal)return sdone(Math.max(0,Math.round(1000*(800-t)/(800-o1))));
  if(g.day){const o=o1,r=g.runs[0];jdone(Math.max(0,Math.round(1000*(800-t)/(800-o))),r.at.map((j,i)=>SQ[rkCls(pts(g.cats[j],r.ct[i]))]).join(''))}
  g.rec=!['code','perso','jour'].includes(g.src.id)&&(M.best[k]==null||t<M.best[k]);if(g.rec)M.best[k]=t;
  M.hist.unshift({d:Date.now(),n:(D.id==='pays'?'':D.n+' · ')+g.src.n+(g.style?' · '+STY[g.style]:''),e:g.src.e,t,o:g.end[g.end.findIndex(e=>e.t===t)].o.score});M.hist.length=Math.min(M.hist.length,50);
  save();go({s:'end',p:g.end.findIndex(e=>e.t===t),perf:false});
}

/* ---------- affichage ---------- */
const P={back:'M15 5l-7 7 7 7',close:'M6 6l12 12M18 6L6 18',dice:'M5 5h14v14H5zM9 9h.01M15 15h.01M12 12h.01M15 9h.01M9 15h.01',list:'M5 19v-6M12 19V5M19 19v-9',gear:'M4 7h9M17 7h3M4 17h3M11 17h9M13 7a2 2 0 104 0 2 2 0 10-4 0M7 17a2 2 0 104 0 2 2 0 10-4 0',redo:'M4 12a8 8 0 108-8 8 8 0 00-6 3M5 3v4h4',copy:'M9 9h10v10H9zM15 5H5v10',help:'M9 9a3 3 0 115 2c-1 1-2 1.300-2 3M12 18h.01'};
const ic=(n,a,l)=>`<button class="ic" data-a="${a}" aria-label="${l}"><svg viewBox="0 0 24 24"><path d="${P[n]}"/></svg></button>`;
const top=(t,back='home',x='')=>`<div class="top">${ic('back',back,'Retour')}<h2>${t}</h2>${x}</div>${SM?`<div class="sst">⚡ Salon ${M.sl.c} : vous jouez tous ensemble</div>`:''}`;
const seg=(k,o,cur)=>`<div class="seg">${o.map((t,i)=>`<button data-a="opt" data-k="${k}" data-v="${i}" aria-pressed="${+cur===i}">${t}</button>`).join('')}</div>`;
const go=v=>{V=v;draw()};
function toast(a,b,ms=2000){$('.toast')?.remove();clearTimeout(timer);app.insertAdjacentHTML('beforeend',`<div class="toast" role="status">${esc(a)}${b?`<small>${esc(b)}</small>`:''}</div>`);timer=setTimeout(()=>$('.toast')?.remove(),ms)}
function sheet(t,h){$('.sheet')?.remove();app.insertAdjacentHTML('beforeend',`<div class="sheet" data-a="shut"><div role="dialog" aria-label="${esc(t)}"><div class="hd"><h3>${t}</h3>${ic('close','shut','Fermer')}</div>${h}</div></div>`)}
const qm=()=>SM?'':`<div class="set"><b>Qui joue ?</b>${seg('mode',['Tous ensemble','Chacun son tour'],M.opt.mode)}</div>`,qlens=()=>SM?['10','20']:['10','20','Sans faute'],qlc=()=>SM&&M.opt.qlen>1?0:M.opt.qlen;
const optsHTML=()=>{const q=V.s==='jeux',m=M.opt.more;return`${q?`<div class="set"><b>Réponse</b>${seg('qtype',['4 choix','À écrire'],M.opt.qtype)}</div>
 <div class="set"><b>Longueur</b>${seg('qlen',qlens(),qlc())}<small>${qlc()===2?'La partie s’arrête à la première erreur.':'Nombre de questions'+(M.opt.mode&&!SM?' par joueur.':'.')}</small></div>`:`<div class="set"><b>Façon de jouer</b>${seg('style',STY,M.opt.style)}<small>${STX()[M.opt.style]}</small></div>`}
 ${SM?'':`<div class="set"><b>Qui joue ?</b>${seg('mode',['Tous ensemble','Chacun son tour'],M.opt.mode)}
 ${M.opt.mode?`<small>Tout le monde reçoit la même partie, et les scores se comparent à la fin.</small>${M.names.map((n,i)=>`<div class="row"><input class="in" id="nm${i}" data-n="${i}" value="${esc(n)}" maxlength="14" aria-label="Nom du joueur ${i+1}">${M.names.length>2?`<button class="ic lite" data-a="delp" data-i="${i}" aria-label="Retirer"><svg viewBox="0 0 24 24"><path d="${P.close}"/></svg></button>`:''}</div>`).join('')}${M.names.length<8?'<button class="big lite" data-a="addp">Ajouter un joueur</button>':''}`:'<small>Un seul téléphone, vous décidez ensemble.</small>'}</div>`}
 <div class="set"><b>${cap1(D.w.p)}</b>${seg('lvl',D.w.fem?['Connues','Toutes']:['Connus','Tous'],M.opt.lvl)}</div>
 <button class="more" data-a="opt" data-k="more" data-v="${m?0:1}" aria-expanded="${!!m}">${m?'Moins d’options':'Plus d’options'}</button>
 ${m?`<div class="set"><b>${D.u==='sp'?'Époque':'Région'}</b><div class="cats" style="grid-template-columns:repeat(3,1fr)">${REG.map((r,i)=>`<button class="big lite" style="${M.opt.reg==i?'background:var(--c);color:#fff':''}" data-a="opt" data-k="reg" data-v="${i}" aria-pressed="${M.opt.reg==i}">${r}</button>`).join('')}</div>${q?'':`<small>${D.u==='geo'?'Les rangs restent toujours mondiaux.':'Les rangs comptent toujours tous les '+D.w.p+' du jeu, soit '+CO.length+'.'}</small>`}</div>
 ${q?'':`${SM?'':`<div class="set"><b>Joker « changer de ${D.w.s} »</b>${seg('joker',['Sans','1 par partie'],M.opt.joker)}</div>`}
 <div class="set"><b>Meilleur choix affiché après chaque coup</b>${seg('tip',['Non','Oui'],M.opt.tip)}</div>
 <div class="set"><b>Mode suspense</b>${seg('hide',['Non','Oui'],M.opt.hide)}<small>Les rangs restent cachés jusqu’à la fin.</small></div>`}`:''}`};
const optLine=()=>[V.s==='jeux'?['4 choix','À écrire'][M.opt.qtype]:STY[M.opt.style],V.s==='jeux'?['10 questions','20 questions','sans faute'][qlc()]:'',SM?'':M.opt.mode?M.names.length+' joueurs':'tous ensemble',M.opt.lvl?'':D.w.p+(D.w.fem?' connues':' connus'),M.opt.reg?REG[M.opt.reg]:'',M.opt.hide&&V.s!=='jeux'?'suspense':''].filter(Boolean).join(' · ');
const setBtn=()=>`<button class="setl" data-a="opts"><svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.400" stroke-linecap="round"><path d="${P.gear}"/></svg><span>${optLine()}</span><b>Régler</b></button>`;
/* les réglages les plus utiles, directement dans la page */
const quick=()=>{const q=V.s==='jeux',o=M.opt,x=[o.lvl?'':D.w.p+(D.w.fem?' connues':' connus'),o.reg?REG[o.reg]:'',!q&&o.hide?'suspense':'',!SM&&!q&&!o.joker?'sans joker':''].filter(Boolean).join(', ');
  return`<div class="card quick">${q?`<div class="set"><b>Réponse</b>${seg('qtype',['4 choix','À écrire'],o.qtype)}</div><div class="set"><b>Questions</b>${seg('qlen',qlens(),qlc())}</div>`:`<div class="set"><b>Façon de jouer</b>${seg('style',STY,o.style)}<small>${STX()[o.style]}</small></div>`}
  ${qm()}
  <button class="qmore" data-a="opts"><span>${o.mode&&!SM?esc(M.names.join(', ')):x||'Niveau, '+(D.u==='sp'?'époque':'région')+(q?'':SM?', suspense':', joker, suspense')}</span><b>${o.mode&&!SM?'Joueurs et réglages':'Tous les réglages'}</b></button></div>`};
/* choix de l'univers, puis du paquet s'il y en a plusieurs : le même partout */
const pickU=()=>`${un().d.length>1?`<div class="chips dk">${un().d.map(id=>{const d=deckOf(id);return`<button data-a="deck" data-d="${id}" aria-pressed="${d===D}">${d.e} ${d.n}</button>`}).join('')}</div>`:''}`;

const HERO=`<svg viewBox="0 0 390 212" preserveAspectRatio="xMidYMid slice" aria-hidden="true"><defs><linearGradient id="sk" x2="0" y2="1"><stop stop-color="#2a1160"/><stop offset="1" stop-color="#8a4ae0"/></linearGradient><linearGradient id="se" x2="1" y2="1"><stop stop-color="#4fc3ff"/><stop offset="1" stop-color="#1560c8"/></linearGradient><clipPath id="gl"><circle cx="292" cy="112" r="84"/></clipPath></defs>
<path fill="url(#sk)" d="M0 0h390v212H0z"/><g fill="#fff"><circle cx="40" cy="60" r="1.800"/><circle cx="96" cy="70" r="1.200"/><circle cx="150" cy="44" r="2"/><circle cx="188" cy="92" r="1.300"/><circle cx="22" cy="104" r="1.200"/><circle cx="368" cy="34" r="1.800"/><circle cx="214" cy="30" r="1.200"/></g>
<circle cx="292" cy="112" r="96" fill="#fff" opacity=".1"/><circle cx="292" cy="112" r="84" fill="url(#se)"/>
<g clip-path="url(#gl)"><g fill="#5fd06b"><path d="M214 62c20-22 44-30 62-26 10 3 4 13-4 16-9 4-5 12-14 16-8 4-6 12-14 14-9 2-10 12-3 18 5 5-4 8-10 3-10-9-22-22-17-41z"/><path d="M248 118c14-6 32 0 38 13 5 12-7 18-9 31-2 12-10 26-17 24-8-3-5-18-9-30-3-12-16-30-3-38z"/><path d="M312 60c12-10 34-12 46-4 14 10 30 34 24 46-7 10-18-1-26 6-7 6 3 19-4 32-6 11-17 18-22 8-5-11 1-20-7-29-8-8-21-6-24-18-3-14 6-13 9-21 2-7-3-14 4-20z"/></g><path d="M292 22a90 90 0 0184 90 90 90 0 01-130 80 96 96 0 00110-80 96 96 0 00-64-90z" fill="#0a1f5c" opacity=".28"/></g>
<ellipse cx="292" cy="116" rx="116" ry="25" fill="none" stroke="#ffc53d" stroke-width="7" transform="rotate(-16 292 116)" stroke-dasharray="330 160" stroke-dashoffset="-6" stroke-linecap="round"/>
<text x="226" y="58" font-size="38" transform="rotate(-12 226 58)">@1</text><text x="342" y="196" font-size="34">@2</text><g transform="translate(196 146) rotate(-12)"><rect width="38" height="38" rx="12" fill="#ffc53d"/><text x="19" y="29" text-anchor="middle" font-size="29" font-weight="800" fill="#4b2596" font-family="'Baloo 2 Variable',sans-serif">8</text></g></svg>`;

const favLine=()=>{const a=CA.filter((_,i)=>fv(i)>0).length,b=CA.filter((_,i)=>fv(i)<0).length;return a+b?[a?a+(a>1?' favorites':' favorite'):'',b?b+(b>1?' exclues':' exclue'):''].filter(Boolean).join(', '):'Choisir ce qui sort au tirage'};
const VIEW={
home(){theme(['#6d3fc4','#40207f']);const g=M.game&&!M.game.end&&!M.game.day,t=today(),m=UN.filter(u=>M.fd[u.id+t]!=null).length;
  const G=(a,c,e,n,t,k,x='')=>`<button class="gcard" ${x} data-a="${a}" style="background:${c}"><i>${e}</i><span><b>${n}</b>${t}${k?`<em>${k}</em>`:''}</span></button>`;
  return`<div class="scr"><div class="hero">${HERO.replace('@1','🦁').replace('@2','⚽')}<h1>Planète<br>huit</h1><p>À quoi on joue ?</p></div>
  <div class="hgm">${(()=>{const I=jinfo(jour(t)),h=M.jh[t];return`<button class="gcard jcard" data-a="jour"><i>📅</i><span><b>Jeu du jour</b>${I.n}, ${I.s.toLowerCase()}<em>${h?'Fait : '+fnum(h.p)+' sur 1 000':'À jouer aujourd’hui'}</em></span></button>`})()}
  ${UN.map((u,i)=>G('gu',`linear-gradient(135deg,${u.c[0]},${u.c[1]})`,u.e,u.n,['Pays et villes du monde','Mammifères et oiseaux','Foot, tennis et basket'][i],g&&deckOf(M.game.deck).u===u.id?'Partie en cours':'',`data-u="${u.id}"`)).join('')}
  ${G('fus','linear-gradient(135deg,#24439c,#0b0a2e)','🚀','La fusée','Trouve la bonne réponse la plus rare',m?m+(m>1?' défis du jour faits':' défi du jour fait')+' sur 3':'')}
  ${DB?G('cha','linear-gradient(135deg,#12a99e,#064a5a)','⚡','Challenge','Tous ensemble, chacun son téléphone',M.sl?'Salon '+M.sl.c:''):''}
  ${G('uc','linear-gradient(135deg,#d0384f,#4a0d2a)','🕵️','Undercover','Entre amis, trouvez l’imposteur',M.ug&&M.ug.ph!=='end'?'Partie en cours':'')}</div>
</div>`},
gr(){theme(un().c);const g=!SM&&M.game&&!M.game.end&&!M.game.day&&deckOf(M.game.deck).u===D.u?M.game:null;
  const T=(a,c,e,n,t)=>`<button class="tile" data-a="${a}"><i style="background:${c}">${e}</i><b>${n}</b><small>${t}</small></button>`;
  return`<div class="scr">${top(un().e+' '+un().n,'home',ic('help','rules','Règles'))}${pickU()}
  ${g?`<button class="big" style="flex:none" data-a="resume">Reprendre la partie (${Math.min(8,run().pos+1)}/8)</button>`:''}
  <button class="hot" data-a="rnd"><i>🎲</i><span><b>Partie au hasard</b>8 catégories tirées au sort</span></button>
  <div class="tiles">${T('grilles','#1769d2','🗂️','Grilles à thème',PRE.length+' prêtes à jouer')}${T('pick','#c22f7b','🎛️','Je compose',CA.length+' catégories')}${T('jeux','#d2570e','⚡','Quiz éclair','10 questions rapides')}${SM?T('sfu','#24439c','🚀','La fusée','La réponse la plus rare'):T('pays','#0f8a5f','📖','Fiches',CO.length+' '+D.w.p)}</div>
  ${quick()}
  ${SM?'':`<div class="tri">${[['ranks','📊','Classements'],['mycats','❤️','Favoris'],['hist','🕘','Historique']].map(([a,e,n])=>`<button class="t3 dim" data-a="${a}"><i>${e}</i>${n}</button>`).join('')}</div>`}</div>`},
grilles(){theme(un().c);const O=M.own.some(o=>(o.d||'pays')===D.id);return`<div class="scr">${top('Grilles à thème','gr')}
  ${O?`<div class="lbl">Mes grilles</div><div class="modes">${M.own.map((o,i)=>(o.d||'pays')!==D.id?'':modeRow({id:'own'+o.t,n:o.n,e:'⭐',c:OWN,k:o.k},`data-a="own" data-i="${i}"`)).join('')}</div><div class="lbl">Prêtes à jouer</div>`:''}
  <div class="modes ${PRE.length<7?'few':''}" style="--n:${PRE.length}">${PRE.map((p,i)=>modeRow(p,`data-a="pre" data-i="${i}"`)).join('')}</div><button class="big sec" style="flex:none" data-a="code">J’ai le code d’un ami</button></div>`},
setup(){theme(V.src.c);return`<div class="scr">${top(esc(V.src.n),['alea','code'].includes(V.src.id)?'gr':V.src.id==='perso'?'gr':'grilles',V.src.id==='alea'?ic('dice','reroll','Tout retirer au sort'):'')}
  <p class="lightnote">${V.src.id==='alea'?'Touche une catégorie pour la remplacer, ou le dé pour tout changer.':'Voici les 8 classements de cette grille.'}</p>
  <div class="cats fill">${V.cats.map((c,i)=>`<div class="sl"><button class="cat" data-a="${V.src.id==='alea'?'swap':'tell'}" data-i="${i}" data-c="${c}"><u>${CA[c].e}</u><span>${esc(CA[c].n)}<small>${esc(CA[c].t)}</small></span></button>${ib(c)}</div>`).join('')}</div>
  ${setBtn()}</div>
  <div class="foot">${V.src.own!=null?'<button class="big sec" style="flex:0 1 130px" data-a="delown">Supprimer</button>':V.src.id==='alea'?'<button class="big sec" style="flex:0 1 130px" data-a="keep">Garder</button>':''}<button class="big" data-a="start">${SM?'Lancer pour tous':'Jouer'}</button></div>`},
pick(){theme(OWN);const q=norm(V.q||'');const l=CA.map((c,i)=>i).filter(i=>(q?norm(CA[i].n+' '+CA[i].t).includes(q):V.g==null||(V.g==='❤️'?fv(i)>0:CA[i].g===V.g)));
  return`<div class="scr" id="ps">${top('Je compose','gr',ic('dice','fill','Compléter au hasard'))}
  <input class="in" id="q" type="search" placeholder="Chercher : fromage, volcans, JO…" value="${esc(V.q||'')}" autocomplete="off">
  <div class="chips"><button data-a="grp" aria-pressed="${V.g==null}">Tout</button>${CA.some((_,i)=>fv(i)>0)?`<button data-a="grp" data-g="❤️" aria-pressed="${V.g==='❤️'}">❤️ Favorites</button>`:''}${GRP.map(g=>`<button data-a="grp" data-g="${esc(g)}" aria-pressed="${V.g===g}">${esc(g)}</button>`).join('')}</div>
  <div class="cats">${l.map(i=>`<div class="sl"><button class="cat" data-a="tog" data-c="${i}" aria-pressed="${V.cats.includes(i)}"><u>${CA[i].e}</u><span>${esc(CA[i].n)}<small>${esc(CA[i].t)}</small></span><i class="tick">✓</i></button>${ib(i)}</div>`).join('')||'<p class="lightnote">Aucune catégorie ne correspond.</p>'}</div></div>
  <div class="foot" style="flex-direction:column"><div class="row"><div class="pick">${Array.from({length:8},(_,i)=>`<span class="${V.cats[i]!=null?'on':''}">${V.cats[i]!=null?CA[V.cats[i]].e:''}</span>`).join('')}</div></div>
  <div class="row"><button class="big sec" style="flex:0 1 130px" data-a="keep" ${V.cats.length<8?'disabled':''}>Garder</button><button class="big" data-a="start" ${V.cats.length<8?'disabled':''}>${V.cats.length<8?V.cats.length+' sur 8':SM?'Lancer pour tous':'Jouer'}</button></div></div>`},
pass(){const g=M.game;theme(g.col);return`<div class="pass"><p>Passe le téléphone à</p><h2>${esc(g.names[g.cur])}</h2><p>Même grille pour tout le monde.<br>Personne d’autre ne regarde !</p><button class="big" style="flex:none;width:220px" data-a="resume">C’est parti</button><button class="big sec" style="flex:none;width:220px" data-a="gr">Plus tard</button></div>`},
play(x){const g=M.game,r=run(),st=g.style;theme(g.col);const n=st===2?r.at.filter(j=>j!=null).length:r.pos,cur=st===1?(x.prev??r.sq[Math.min(r.pos,7)]):null,ct=st?null:x.prev??r.ct[Math.min(r.pos,7)],hid=g.hide||st===2;
  const rk=(c,t)=>g.hide?'<b class="rk r0">?</b>':`<b class="rk ${rkCls(pts(c,t))}">${rkTxt(c,t)}</b>`;
  const order=st===1?r.sq.slice(0,r.pos).map(j=>r.at.indexOf(j)):r.at.map((_,i)=>i).slice(0,r.pos);
  const head=`<div class="hud">${ic('back',g.sal?'squit':g.day?'jour':'gr','Quitter')}<div class="tot"><b>${hid?(st===2?n+'/8':'?'):n?total(g,r):'0'}</b><small>${g.names.length>1?esc(g.names[g.cur])+' · ':''}${st===2?'placés':(st?'catégorie ':D.w.s+' ')+Math.min(8,r.pos+(x.prev!=null?0:1))+' sur 8'}</small>${st===2?'':`<div class="dots">${Array.from({length:8},(_,k)=>`<i class="${k<r.pos?(g.hide?'r0':rkCls(pts(g.cats[r.at[order[k]]],r.ct[order[k]]))):k===r.pos?'now':''}"></i>`).join('')}</div>`}</div>${g.day?'<div style="width:44px"></div>':ic('redo','again','Recommencer')}</div>`;
  const slot=(c,j)=>{const i=r.at.indexOf(j);if(st===2)return`<div class="sl"><button class="slot ${i>=0?'done':''} ${V.cat===j||(V.sel!=null&&V.sel===i)?'sel':''} ${x.pop===j?'pop':''}" data-a="slot" data-j="${j}"><u>${CA[c].e}</u><span>${esc(CA[c].n)}</span>${i>=0?`<i class="f">${flag(r.ct[i])}</i>`:''}</button>${ib(c)}</div>`;
    return i<0?`<div class="sl"><button class="slot" data-a="put" data-j="${j}"><u>${CA[c].e}</u><span>${esc(CA[c].n)}</span></button>${ib(c)}</div>`:`<div class="sl"><div class="slot done ${x.pop===j?'pop':''}"><u>${CA[c].e}</u><span>${esc(CA[c].n)}</span><i class="f">${flag(r.ct[i])}</i>${rk(c,r.ct[i])}</div>${ib(c)}</div>`};
  if(st===1)return`<div class="play">${head}<div class="board"><div class="ctry"><div class="flag" id="fl">${CA[g.cats[cur]].e}</div><b id="nm">${esc(CA[g.cats[cur]].n)}</b><small class="note">${esc(CA[g.cats[cur]].t)}</small><div class="ibc">${ib(g.cats[cur])}</div></div>
   <div class="slots">${r.ct.map((t,i)=>r.at[i]==null?`<button class="slot" data-a="put" data-j="${i}"><u>${flag(t)}</u><span>${esc(CO[t][1])}</span></button>`:`<div class="slot done ${x.pop===i?'pop':''}"><u>${flag(t)}</u><span>${esc(CO[t][1])}</span><i class="f">${CA[g.cats[r.at[i]]].e}</i>${rk(g.cats[r.at[i]],t)}</div>`).join('')}</div></div></div>`;
  if(st===2)return`<div class="play">${head}<div class="board"><div class="chipsc">${r.ct.map((t,i)=>`<button data-a="chip" data-i="${i}" class="${r.at[i]!=null?'used':''} ${V.sel===i?'sel':''}"><i class="f">${flag(t)}</i><b>${esc(CO[t][1])}</b></button>`).join('')}</div>
   <div class="slots">${g.cats.map(slot).join('')}</div>${n<8?`<p class="note" style="text-align:center">${V.sel!=null?'Touchez la catégorie pour '+esc(CO[r.ct[V.sel]][1]):V.cat!=null?'Touchez '+D.w.le+' pour '+esc(CA[g.cats[V.cat]].n):'Touchez '+D.w.un.toLowerCase()+', puis sa catégorie'}</p>`:'<button class="big" style="flex:none" data-a="valid">Valider</button>'}</div></div>`;
  return`<div class="play">${head}
  <div class="board"><div class="ctry"><div class="flag" id="fl">${flag(ct)}</div><b id="nm">${esc(CO[ct][1])}</b>${g.joker&&!r.jk&&r.pos<8&&x.prev==null?'<button class="joker" data-a="joker">Joker</button>':''}</div>
  <div class="slots">${g.cats.map(slot).join('')}</div></div></div>`},
end(){const g=M.game,r=g.runs[V.p],e=g.end[V.p];theme(g.col);const n=r.ct.filter((t,i)=>pts(g.cats[r.at[i]],t)===pts(g.cats[e.o.at[i]],t)).length,d=e.t-e.o.score;
  const w=g.names.map((n,i)=>[n,g.end[i].t,i]).sort((a,b)=>a[1]-b[1]);
  return`<div class="scr">${top(esc(g.src.n),g.sal?'sres':g.day?'jour':'gr',g.day?'':ic('copy','share','Copier le code de la grille'))}
  ${w.length>1?`<div class="verdict">${w[0][1]===w[1][1]?'Égalité en tête !':esc(w[0][0])+' gagne !'}</div><div class="card res" style="padding-block:4px">${w.map((x,k)=>`<button data-a="who" data-p="${x[2]}" style="${x[2]===V.p?'color:var(--c)':''}"><b class="n" style="text-align:left">${w.findIndex(y=>y[1]===x[1])+1}</b><span>${esc(x[0])}</span><b style="font-size:22px">${x[1]}</b></button>`).join('')}</div>`:''}
  <div class="score"><div>${w.length>1?esc(g.names[V.p]):'Votre score'}<b>${e.t}</b></div><div>Optimal<b>${e.o.score}</b></div></div>
  <p class="verdict">${d===0?'Partie parfaite, impossible de faire mieux !':d<=40?'Tout près de la perfection : '+d+' points d’écart':d+' points au-dessus de l’optimal'}${g.rec?'<br>Nouveau record sur cette grille !':''}</p>
  <div class="card"><div class="seg"><button data-a="perf" data-v="0" aria-pressed="${!V.perf}">Coups joués</button><button data-a="perf" data-v="1" aria-pressed="${!!V.perf}">Partie parfaite</button></div>
  <div class="res">${r.ct.map((ct,i)=>{const a=g.cats[r.at[i]],b=g.cats[e.o.at[i]],s=V.perf?b:a,same=a===b||(!V.perf&&pts(a,ct)===pts(b,ct)&&pts(a,ct)<CAP);return`<button data-a="detail" data-c="${s}" data-t="${ct}"><i class="f">${flag(ct)}</i><span>${esc(CO[ct][1])}<small>${CA[s].e} ${esc(CA[s].n)}</small>${same?'<small class="ok">Choix optimal</small>':V.perf?`<small>Joué : ${esc(CA[a].n)}, ${rkTxt(a,ct)}</small>`:`<small>Optimal : ${esc(CA[b].n)}, ${rkTxt(b,ct)}</small>`}</span><b class="rk ${rkCls(pts(s,ct))}">${rkTxt(s,ct)}</b></button>`}).join('')}</div>
  <p class="note">${n} choix sur 8 valent ceux de la partie parfaite. Touche une ligne pour voir le chiffre exact.</p></div>
  <div class="card"><b class="sub" style="margin:0">Tu veux revoir ces catégories ?</b><p class="note">❤️ plus souvent au tirage, 🚫 plus jamais.</p><div class="res" id="fl8">${favRows(g.cats)}</div></div></div>
  ${g.day?`<div class="foot"><button class="big" data-a="${g.sal?'sres':'jour'}">${g.sal?'Retour aux résultats':'Mon score du jour'}</button></div>`:'<div class="foot"><button class="big sec" data-a="same">Même grille</button><button class="big" data-a="next">Rejouer</button></div>'}`},
ranks(){theme(['#0b7f92','#064b5a']);const q=norm(V.q||''),l=CA.map((c,i)=>i).filter(i=>q?norm(CA[i].n+' '+CA[i].t).includes(q):V.g==null||CA[i].g===V.g);
  const cs=q?CO.map((c,i)=>i).filter(i=>norm(CO[i][1]).includes(q)).slice(0,6):[];
  return`<div class="scr" id="ps">${top('Classements','gr')}${pickU()}<input class="in" id="q" type="search" placeholder="${D.w.un} ou une catégorie" value="${esc(V.q||'')}" autocomplete="off">
  <div class="chips"><button data-a="grp" aria-pressed="${V.g==null}">Tout</button>${GRP.map(g=>`<button data-a="grp" data-g="${esc(g)}" aria-pressed="${V.g===g}">${esc(g)}</button>`).join('')}</div>
  <div class="cats">${cs.map(i=>`<button class="cat" data-a="country" data-t="${i}"><u>${flag(i)}</u><span>${esc(CO[i][1])}<small>Voir tous ses rangs</small></span></button>`).join('')}${l.map(i=>`<div class="sl"><button class="cat" data-a="info" data-c="${i}"><u>${CA[i].e}</u><span>${esc(CA[i].n)}<small>N°1 : ${esc(CA[i].list.filter(t=>CA[i].r[t]===1).slice(0,3).map(t=>CO[t][1]).join(', '))}</small></span></button>${CA[i].src?`<a class="ib" href="${esc(CA[i].src)}" target="_blank" rel="noopener" aria-label="Source : ${esc(CA[i].s)}"><s>↗</s></a>`:''}</div>`).join('')}<p class="lightnote">↗ ouvre la source sur Internet.</p></div></div>`},
hist(){theme(['#a06a00','#5f3d00']);const h=M.hist;return`<div class="scr">${top('Historique','gr')}${h.length?`<div class="score"><div>Parties<b>${h.length}</b></div><div>Meilleur score<b>${Math.min(...h.map(x=>x.t))}</b></div></div><div class="card res" style="padding-block:4px">${h.map(x=>`<div class="li"><i class="f">${x.e}</i><span>${esc(x.n)}<small>${new Date(x.d).toLocaleDateString('fr-FR',{day:'numeric',month:'long'})} · optimal ${x.o}</small></span><b style="font-size:22px">${x.t}</b></div>`).join('')}</div>`:'<p class="lightnote">Aucune partie terminée pour le moment. Les 50 dernières s’afficheront ici.</p>'}</div>`}
};
Object.assign(VIEW,{
jeux(){theme(['#d2570e','#83300a']);return`<div class="scr">${top('Quiz éclair','gr')}${pickU()}
  <div class="games" style="--n:${Object.values(Q).filter(q=>!q.d||q.d()).length}">${Object.entries(Q).filter(([k,q])=>!q.d||q.d()).map(([k,q])=>`<button class="game" style="background:${q.c}" data-a="quiz" data-k="${k}"><i>${q.art}</i><span><b>${q.n}</b>${q.t}</span>${M.qb[qk(k)]?`<em>Record ${M.qb[qk(k)]}</em>`:''}</button>`).join('')}</div>${quick()}</div>`},
quiz(){const q=Q[V.k],c=V.cur;theme([q.c,q.c2]);const N=V.names.length,p=V.n%N,done=V.ans!=null,len=[10,20,0][V.len]*N;
  return`<div class="play"><div class="hud">${ic('back','jeux','Quitter')}<div class="tot"><b>${V.ok[p]}</b><small>${N>1?esc(V.names[p])+' · ':''}question ${V.n+1}${len?' sur '+len:''}</small></div><div style="width:44px"></div></div>
  <div class="board quiz"><div class="ask">${q.ask(c)}</div><p class="qn">${q.q(c)}</p>
  ${V.k==='duel'?`<div class="duel">${c.o.map(t=>`<button data-a="ans" data-t="${t}" class="${done?(t===c.t?'good':V.ans===t?'bad':''):''}"><i class="f">${flag(t)}</i><b>${esc(CO[t][1])}</b>${done?`<span>${CA[c.cat].r[t]}e${D.u==='geo'?' mondial':''}<br>${esc(fmt(CA[c.cat],CA[c.cat].v[t]))}</span>`:''}</button>`).join('')}</div>`
  :V.type&&!done?`<div class="set"><input class="in" id="ty" autocomplete="off" autocorrect="off" spellcheck="false" placeholder="${V.k==='cap'?'Capitale':V.k==='nat'?'Pays':cap1(D.w.s)}" aria-label="Votre réponse"><div class="cats" id="sg"></div><button class="big lite" data-a="ans" data-t="-1">Je ne sais pas</button></div>`
  :`<div class="cats">${(V.type?[c.t]:c.o).map(t=>`<button class="ansb ${done?(t===c.t?'good':V.ans===t?'bad':''):''}" data-a="ans" data-t="${t}">${esc(q.lab(t))}</button>`).join('')}</div>`}
  ${done?`<div class="row"><button class="big lite" data-a="country" data-t="${c.t}">Voir la fiche</button><button class="big" data-a="qnext">Continuer</button></div>`:''}</div></div>`},
qend(){const q=Q[V.k];theme([q.c,q.c2]);const w=V.names.map((n,i)=>[n,V.ok[i]]).sort((a,b)=>b[1]-a[1]),tot=V.ok.reduce((a,b)=>a+b,0);
  return`<div class="scr">${top(q.n,'jeux')}<div class="score" style="grid-template-columns:1fr"><div>${w.length>1?(w[0][1]===w[1][1]?'Égalité en tête':esc(w[0][0])+' gagne'):'Bonnes réponses'}<b>${w[0][1]}${V.len<2?' / '+[10,20][V.len]:''}</b></div></div>
  ${V.rec?'<p class="verdict">Nouveau record !</p>':''}
  ${w.length>1?`<div class="card res" style="padding-block:4px">${w.map(x=>`<div class="li"><span>${esc(x[0])}</span><b style="font-size:22px">${x[1]}</b></div>`).join('')}</div>`:''}
  ${V.miss.length?`<div class="lbl">À revoir</div><div class="cats">${V.miss.map(t=>`<button class="cat" data-a="country" data-t="${t}"><u>${flag(t)}</u><span>${esc(CO[t][1])}<small>${esc(sub(t))}</small></span></button>`).join('')}</div>`:tot?'<p class="verdict">Aucune erreur !</p>':''}</div>
  <div class="foot">${V.miss.length&&V.k!=='duel'?'<button class="big sec" data-a="qredo">Revoir mes erreurs</button>':''}<button class="big" data-a="quiz" data-k="${V.k}">Rejouer</button></div>`},
pays(){theme(['#0f8a5f','#07543b']);const q=norm(V.q||''),l=CO.map((c,i)=>i).filter(i=>q?norm(CO[i][1]+' '+sub(i)+' '+(X(i).la||'')).includes(q):V.g==null||inReg(i,REG.indexOf(V.g))).sort((a,b)=>CO[a][1].localeCompare(CO[b][1],'fr'));
  return`<div class="scr" id="ps">${top('Fiches','gr',ic('dice','lucky','Au hasard'))}${pickU()}<input class="in" id="q" type="search" placeholder="${D.id==='pays'?'Pays ou capitale':'Chercher parmi '+CO.length+' '+D.w.p}" value="${esc(V.q||'')}" autocomplete="off">
  <div class="chips"><button data-a="grp" aria-pressed="${V.g==null}">Tous</button>${REG.slice(1).map(g=>`<button data-a="grp" data-g="${g}" aria-pressed="${V.g===g}">${g}</button>`).join('')}</div>
  <div class="cats">${l.map(i=>`<button class="cat" data-a="country" data-t="${i}"><u>${flag(i)}</u><span>${esc(CO[i][1])}<small>${esc(sub(i))}</small></span>${X(i).s?`<svg class="mini" viewBox="0 0 200 200" aria-hidden="true"><path d="${X(i).s}"/></svg>`:''}</button>`).join('')||'<p class="lightnote">Rien trouvé.</p>'}</div></div>`}
});
const modeRow=(p,a)=>`<button class="mode" ${a}><i style="background:${p.c[0]}">${p.e}</i><span><b>${esc(p.n)}</b>${PRE.length<7?`<small class="ems">${p.k.map(k=>CA[BY[k]]?.e).filter(Boolean).join(' ')}</small>`:''}<small>${esc(p.k.map(k=>CA[BY[k]]?.n).filter(Boolean).join(', '))}</small></span>${M.best[sKey(p.id,M.opt.style)]!=null?`<em>${M.best[sKey(p.id,M.opt.style)]}<br><small>record</small></em>`:''}</button>`;
const norm=s=>s.normalize('NFD').replace(/[\u0300-\u036f]/g,'').toLowerCase().trim();
function draw(x={}){
  const y=$('#ps')?.scrollTop,f=document.activeElement?.id==='q'?$('#q').selectionStart:null,k=V.s;
  if(M.game&&['play','end','pass'].includes(k))setDeck(M.game.deck);
  const ts=$('.toast');app.innerHTML=VIEW[k](x);if(ts&&(k==='play'||k==='end'||app.dataset.s===k)){ts.style.animation='none';app.append(ts)}
  if(y&&app.dataset.s===k&&$('#ps'))$('#ps').scrollTop=y;app.dataset.s=k;
  {const k=$('.dk'),b=k?.querySelector('[aria-pressed=true]');if(b&&b.offsetLeft+b.offsetWidth>k.clientWidth)k.scrollLeft=b.offsetLeft-60}
  if(f!=null&&$('#q')){$('#q').focus();$('#q').setSelectionRange(f,f)}
  if(V.spin){V.spin=false;spin()}
}
function spin(){
  if(matchMedia('(prefers-reduced-motion:reduce)').matches||!$('#fl'))return;const inv=M.game.style===1;
  const fl=$('#fl'),nm=$('#nm'),end=[fl.innerHTML,nm.textContent];let n=0;busy=true;nm.textContent='…';
  const t=setInterval(()=>{if(!fl.isConnected){clearInterval(t);busy=false;return}
    if(++n>8){clearInterval(t);fl.innerHTML=end[0];nm.textContent=end[1];busy=false}else fl.innerHTML=inv?CA[Math.random()*CA.length|0].e:flag(Math.random()*CO.length|0)},60);
}
/* ---------- favoris, exclusions, explications ---------- */
const favBtns=c=>`<button class="hb ${fv(c)>0?'on':''}" data-a="fav" data-c="${c}" data-v="1" aria-pressed="${fv(c)>0}" aria-label="Favorite : ${esc(CA[c].n)}">❤️</button><button class="hb no ${fv(c)<0?'on':''}" data-a="fav" data-c="${c}" data-v="-1" aria-pressed="${fv(c)<0}" aria-label="Exclure : ${esc(CA[c].n)}">🚫</button>`;
const favRows=l=>l.map(c=>`<div class="li" data-fr="${c}"><i class="f">${CA[c].e}</i><span>${esc(CA[c].n)}<small>${fv(c)>0?'Favorite, tirée plus souvent':fv(c)<0?'Exclue du tirage au sort':esc(CA[c].t)}</small></span>${favBtns(c)}</div>`).join('');
const favBig=c=>`<div class="two" data-fb="${c}"><button class="big lite ${fv(c)>0?'fon':''}" data-a="fav" data-c="${c}" data-v="1" aria-pressed="${fv(c)>0}">❤️ ${fv(c)>0?'Favorite':'Plus souvent'}</button><button class="big lite ${fv(c)<0?'fno':''}" data-a="fav" data-c="${c}" data-v="-1" aria-pressed="${fv(c)<0}">🚫 ${fv(c)<0?'Exclue':'Plus jamais'}</button></div>`;
const KTok=k=>D.id==='pays'&&k.k;
const KT={T:['Total','Un total pour tout le pays, qui avantage souvent les grands.'],H:['Par habitant','Un chiffre par personne ou par km² : la taille du pays ne compte pas.'],P:['Proportion','Une part en % : la taille du pays ne compte pas.'],M:['Mesure','Une mesure directe : la taille du pays ne compte pas.'],I:['Note','Un score ou un indice.']};
/* pendant la partie : on explique, sans montrer le classement */
function tell(c){const k=CA[c];sheet(k.e+' '+esc(k.n),`<p style="font-weight:600">${esc(k.x)}</p>${KTok(k)?`<p class="kt"><b>${KT[k.k][0]}</b>${KT[k.k][1]}</p>`:''}${k.note?`<p class="note">${esc(k.note)}</p>`:''}<p class="note" style="margin:0 0 12px">${k.u?'Unité : '+esc(k.u)+'. ':''}Source : ${esc(k.s)}, ${esc(k.y)}.</p>${favBig(c)}`)}
const ib=c=>`<button class="ib" data-a="tell" data-c="${c}" aria-label="Que mesure ${esc(CA[c].n)} ?"><s>i</s></button>`;
function myCats(){const f=CA.map((_,i)=>i).filter(i=>fv(i)>0),n=CA.map((_,i)=>i).filter(i=>fv(i)<0);sheet('Favoris et exclusions',`<p class="note">Les favorites sortent plus souvent dans les tirages au sort, les exclues jamais. Pour en ajouter : le bouton « i » d’une catégorie, ou le bilan de fin de partie.</p>${f.length?`<b class="sub">Favorites</b><div class="res">${favRows(f)}</div>`:''}${n.length?`<b class="sub">Exclues</b><div class="res">${favRows(n)}</div>`:''}`)}
function info(c,mark){const k=CA[c];sheet(k.e+' '+esc(k.n),`<p style="font-weight:600">${esc(k.x)}</p><p class="note" style="margin:6px 0 10px">${KTok(k)?KT[k.k][0]+'. ':''}Source : ${esc(k.s)}, ${esc(k.y)}.${k.note?' '+esc(k.note):''}</p>${k.src?`<div class="srcs"><a href="${esc(k.src)}" target="_blank" rel="noopener">Ouvrir la source ↗</a>${k.src2?`<a href="${esc(k.src2)}" target="_blank" rel="noopener">Comparer sur Wikipédia ↗</a>`:''}</div>`:''}${favBig(c)}<div class="res">${k.list.map(i=>`<div class="li" ${i===mark?'style="background:var(--soft)" id="mk"':''}><b class="n" style="text-align:left">${k.r[i]}</b><i class="f">${flag(i)}</i><span>${esc(CO[i][1])}</span><span class="v">${esc(fmt(k,k.v[i]))}</span></div>`).join('')}</div>`);$('#mk')?.scrollIntoView({block:'center'})}
const shape=(t,c='')=>`<svg class="shape ${c}" viewBox="-4 -4 208 208" role="img" aria-label="Forme du pays"><path d="${X(t).s}"/></svg>`;
function map(t,big){const[x,y]=X(t).p,w=big?760:900,h=w*.62,cx=Math.max(0,Math.min(2060-w,x-w/2)),cy=Math.max(10,Math.min(870-h,y-h/2));
  return`<svg class="map" viewBox="${cx} ${cy} ${w} ${h}" role="img" aria-label="Position sur la carte"><path class="l" d="${LAND}"/><path class="h" d="${X(t).m}"/><circle cx="${x}" cy="${y}" r="${w*.035}"/></svg>`}
function country(t){if(D.id!=='pays')return fiche(t);const c=X(t),B=id=>CA[BY[id]],v=id=>B(id)?.v[t]!=null?fmt(B(id),B(id).v[t]):null;
  const rk=CA.map((_,i)=>i).filter(i=>CA[i].r[t]!=null).sort((a,b)=>CA[a].r[t]-CA[b].r[t]),one=rk.filter(i=>CA[i].r[t]===1);
  const f=[['Capitale',c.c],['Population',v('population')],['Superficie',v('superficie')],['Langues officielles',c.l],['Monnaie',c.u],['Point culminant',c.k&&v('sommet')?c.k+', '+v('sommet'):v('sommet')],['Espérance de vie',v('esperance')],['PIB par habitant',v('pibhab')]].filter(x=>x[1]);
  sheet(flag(t)+' '+esc(CO[t][1]),`<div class="fig">${c.s?shape(t):''}${map(t)}</div>
  ${one.length?`<p class="fact">Numéro 1 mondial : ${esc(one.slice(0,4).map(i=>CA[i].n).join(', '))}</p>`:rk.length?`<p class="fact">Son meilleur rang : ${CA[rk[0]].r[t]}e, ${esc(CA[rk[0]].n)}</p>`:''}
  <dl>${f.map(x=>`<dt>${x[0]}</dt><dd>${esc(x[1])}</dd>`).join('')}</dl>
  ${c.n.length?`<b class="sub">Pays voisins</b><div class="nb">${c.n.map(i=>`<button data-a="country" data-t="${i}">${flag(i)} ${esc(CO[i][1])}</button>`).join('')}</div>`:'<p class="note">Aucune frontière terrestre.</p>'}
  <b class="sub">Ses rangs mondiaux</b><div class="res">${rk.map(i=>`<button data-a="info" data-c="${i}" data-t="${t}"><i class="f">${CA[i].e}</i><span>${esc(CA[i].n)}<small>${esc(fmt(CA[i],CA[i].v[t]))}</small></span><b class="rk ${rkCls(CA[i].r[t])}">${CA[i].r[t]}</b></button>`).join('')}</div>`)}
/* fiche d'un animal, d'un sportif ou d'une ville */
const ZN={E:'Europe',F:'Afrique',A:'Asie',M:'Amériques',O:'Océanie et mers du Sud'};
function fiche(t){const x=X(t),q=CO[t][0],p=PH[q],f=x.f||{},V_=id=>{const c=CA[BY[id]];return c&&c.v[t]!=null?fmt(c,c.v[t]):null};
  const rk=CA.map((_,i)=>i).filter(i=>CA[i].r[t]!=null).sort((a,b)=>CA[a].r[t]-CA[b].r[t]),one=rk.filter(i=>CA[i].r[t]===1);
  const L=D.u==='an'?[['Famille',f.fam],['Vit',f.vit||[...CO[t][2]].map(z=>ZN[z]).join(', ')],['Mange',f.mange],['Poids',V_('poids')],['Longueur',V_('long')],['Envergure',V_('envergure')],['Longévité record',V_('vie')],['Gestation',V_('gestation')],['Couvaison',V_('couvaison')],['Petits par portée',V_('portee')],['Vitesse de pointe',V_('vitesse')],['Situation',V_('menace')],['Nom latin',x.la]]
   :D.u==='sp'?[['Pays',PAYS[x.z]?iso(x.z)+' '+PAYS[x.z]:null],['Profil',x.i],['Né en',x.an],['Carrière',CO[t][2]==='A'?'En activité':'Retraité']]
   :[['Pays',iso(x.z)+' '+x.i],['Population',V_('pop')],['Altitude',V_('alt')],['Température moyenne',V_('chaud')],['Distance de Paris',V_('paris')]];
  sheet(small(t)+' '+esc(CO[t][1]),`${p?`<figure class="fg"><img src="${pic(q)}" alt="${esc(CO[t][1])}"><figcaption>Photo : <a href="${p[3].startsWith('inat:')?'https://www.inaturalist.org/photos/'+p[3].slice(5):'https://commons.wikimedia.org/wiki/File:'+encodeURIComponent(p[3])}" target="_blank" rel="noopener">${esc(p[1]||'Wikimedia Commons')}, ${esc(p[2])}${p[3].startsWith('inat:')?', iNaturalist':''}</a></figcaption></figure>`:''}
  ${f.rec?`<p class="rec"><b>Pour le reconnaître</b>${esc(f.rec)}</p>`:''}${f.fait?`<p class="fact">${esc(f.fait)}</p>`:one.length?`<p class="fact">Numéro 1 : ${esc(one.slice(0,3).map(i=>CA[i].n).join(', '))}</p>`:''}
  <dl>${L.filter(x=>x[1]).map(x=>`<dt>${x[0]}</dt><dd>${esc(x[1])}</dd>`).join('')}</dl>
  <b class="sub">Ses rangs sur ${CO.length} ${D.w.p}</b><div class="res">${rk.map(i=>`<button data-a="info" data-c="${i}" data-t="${t}"><i class="f">${CA[i].e}</i><span>${esc(CA[i].n)}<small>${esc(fmt(CA[i],CA[i].v[t]))}</small></span><b class="rk ${rkCls(CA[i].r[t])}">${CA[i].r[t]}</b></button>`).join('')}</div>`)}
/* ---------- jeux rapides ---------- */
const G0=()=>D.id==='pays',GP=()=>CO.filter((_,i)=>hasPic(i)).length>=20;
const Q={
 photo:{d:GP,get n(){return'Qui est-ce ?'},get t(){return'Reconnaître '+D.w.le+' sur la photo'},c:'#0f8a5f',c2:'#07543b',art:'📸',ask:c=>bigPic(c.t),q:()=>'Quel est '+D.w.ce+' ?',lab:t=>CO[t][1],ok:i=>hasPic(i)},
 nat:{d:()=>D.u==='sp'||D.id==='vil',get n(){return D.id==='vil'?'Dans quel pays ?':'Nationalités'},get t(){return D.id==='vil'?'Situer la ville':'Quel est son pays ?'},c:'#c22f7b',c2:'#7a1650',art:'🛂',ask:c=>bigPic2(c.t),q:()=>D.id==='vil'?'Dans quel pays est-elle ?':'Quel est son pays ?',lab:t=>iso(X(t).z)+' '+PAYS[X(t).z],ok:i=>PAYS[X(i).z],diff:i=>X(i).z},
 fam:{d:()=>D.u==='an'&&CO.some(x=>x[3].f),n:'Le bon portrait',t:'Trouver l’animal d’après sa description',c:'#a06a00',c2:'#5f3d00',art:'🔎',ask:c=>`<p class="desc">${esc(X(c.t).f.rec)}</p><p class="note">${esc(X(c.t).f.vit)}</p>`,q:()=>'Quel est '+D.w.ce+' ?',lab:t=>CO[t][1],ok:i=>X(i).f?.rec&&!norm(X(i).f.rec).includes(norm(CO[i][1]).split(' ')[0])},
 flag:{d:G0,n:'Drapeaux',t:'À qui est ce drapeau ?',c:'#1769d2',c2:'#0c3f8c',art:'🏁',ask:c=>`<div class="bigflag">${flag(c.t)}</div>`,q:()=>'Quel est ce pays ?',lab:t=>CO[t][1]},
 cap:{d:G0,n:'Capitales',t:'Quelle est la capitale ?',c:'#c22f7b',c2:'#7a1650',art:'🏛️',ask:c=>`<div class="bigflag s">${flag(c.t)}</div><h3>${esc(CO[c.t][1])}</h3>`,q:()=>'Quelle est sa capitale ?',lab:t=>X(t).c,ok:i=>!X(i).q},
 shape:{d:G0,n:'Formes',t:'Reconnaître la silhouette',c:'#0f8a5f',c2:'#07543b',art:`<svg viewBox="0 0 200 200" width="42" height="42"><path fill="#fff" d="${DATA.countries.find(c=>c[0]==='IT')[3].s}"/></svg>`,ask:c=>shape(c.t),q:()=>'Quel pays a cette forme ?',lab:t=>CO[t][1],ok:i=>X(i).s&&!X(i).t},
 map:{d:G0,n:'Carte',t:'Quel pays est en couleur ?',c:'#0b7f92',c2:'#064b5a',art:'🗺️',ask:c=>map(c.t,1),q:()=>'Quel pays est en couleur ?',lab:t=>CO[t][1]},
 duel:{n:'Duel de rangs',t:'Lequel est devant ?',c:'#7a45d6',c2:'#4b2596',art:'⚔️',ask:c=>`<div class="bigflag s">${CA[c.cat].e}</div><h3>${esc(CA[c.cat].n)}</h3><p class="note">${esc(CA[c.cat].t)}</p>`,q:()=>'Lequel est le mieux classé ?',lab:t=>CO[t][1]}
};
const qk=k=>(D.id==='pays'?'':D.id+'/')+k;
const bigPic2=t=>`${hasPic(t)?bigPic(t):`<div class="bigflag s">${X(t).e}</div>`}<h3>${esc(CO[t][1])}</h3>`;
const qpool=k=>CO.map((_,i)=>i).filter(i=>(M.opt.lvl||known(i))&&inReg(i,M.opt.reg)&&(!Q[k].ok||Q[k].ok(i)));
function question(){
  if(V.k==='duel'){for(let n=0;n<500;n++){const cat=Math.random()*CA.length|0;if(fv(cat)<0&&n<300)continue;const l=shuf(V.pool.filter(i=>CA[cat].r[i]!=null),Math.random).slice(0,2);if(l.length<2)continue;const[a,b]=l,d=CA[cat].r[a]-CA[cat].r[b];if(Math.abs(d)<8)continue;V.cur={cat,o:l,t:d<0?a:b};return}}
  if(!V.list.length)V.list=shuf(V.pool,Math.random);
  const df=Q[V.k].diff,sim=D.u==='an'?i=>X(i).f?.fam||X(i).c:D.u==='sp'?i=>df?0:X(i).z:i=>CO[i][2];
  const t=V.list.pop(),near=shuf(V.full.filter(i=>i!==t&&sim(i)===sim(t)),Math.random).slice(0,D.u==='geo'?9:2),far=shuf(V.full.filter(i=>i!==t&&!near.includes(i)),Math.random);
  const o=[t];for(const i of near.concat(far)){if(o.length>3)break;if(!df||o.every(j=>df(j)!==df(i)))o.push(i)}
  V.cur={t,o:shuf(o,Math.random)};
}
function quiz(k,only){if(SM)return sask(mkQ(k,+(M.opt.qtype&&k!=='duel'&&k!=='nat'),qlc()?20:10,M.opt.lvl,M.opt.reg));const full=qpool(k),pool=only||full;
  V={s:'quiz',k,pool,full:full.length>3?full:CO.map((_,i)=>i).filter(i=>!Q[k].ok||Q[k].ok(i)),list:shuf(pool,Math.random),n:0,names:only?['']:M.opt.mode?M.names.slice():[''],len:only?0:M.opt.qlen,only,type:M.opt.qtype&&k!=='duel'&&k!=='nat',miss:[],ans:null};
  V.ok=V.names.map(()=>0);question();draw();$('#ty')?.focus()}
function answer(t){if(V.ans!=null)return;const g=t===V.cur.t;V.ans=t;if(g)V.ok[V.n%V.names.length]++;else if(!V.miss.includes(V.cur.t))V.miss.push(V.cur.t);
  const n=V.n;draw();toast(g?'Bravo !':'Raté',g?'':'Réponse : '+Q[V.k].lab(V.cur.t));if(g&&V.k!=='duel')setTimeout(()=>{if(V.s==='quiz'&&V.n===n&&V.ans!=null&&!$('.sheet'))qnext()},1000)}
function qnext(){const len=V.only?V.only.length:[10,20,0][V.len]*V.names.length;
  if(len?V.n+1>=len:V.ans!==V.cur.t){V.s='qend';const b=Math.max(...V.ok);V.rec=!V.only&&b>(M.qb[qk(V.k)]||0);if(V.rec){M.qb[qk(V.k)]=b;save()}return draw()}
  V.n++;V.ans=null;question();draw();$('#ty')?.focus()}
const qok=k=>CO.map((_,i)=>i).filter(i=>!Q[k].ok||Q[k].ok(i));
function suggest(v,k=V.k,full=V.full){const q=norm(v),A=V.s==='jq'?'jans':'ans',l=q.length<2?[]:full.filter(i=>norm(Q[k].lab(i)).split(/[ '’-]/).some(w=>w.startsWith(q))||norm(Q[k].lab(i)).startsWith(q)).slice(0,4);
  $('#sg').innerHTML=l.map(i=>`<button class="ansb" data-a="${A}" data-t="${i}">${esc(Q[k].lab(i))}</button>`).join('')}
async function copy(t){try{await navigator.clipboard.writeText(t);toast('Code copié',t)}catch{sheet('Code de la grille',`<p class="note">Appuie longuement pour copier.</p><input class="in" readonly value="${t}">`)}}
const srcOwn=i=>({id:'own'+M.own[i].t,n:M.own[i].n,e:'⭐',c:OWN,own:i});
const strip=p=>({id:p.id,n:p.n,e:p.e,c:p.c});

const dnum=d=>d.getFullYear()*10000+(d.getMonth()+1)*100+d.getDate();
const SITE='https://wormsera1-cloud.github.io/planete-huit/';
async function send(t){if(navigator.share)try{return await navigator.share({text:t})}catch(e){if(e.name==='AbortError')return}
  try{await navigator.clipboard.writeText(t);toast('Résultat copié','Colle-le dans ta conversation')}catch{sheet('Partager',`<p class="note">Appuie longuement pour copier.</p><textarea class="in" rows="5" readonly>${esc(t)}</textarea>`)}}
const SQ={r1:'🟩',r2:'🟦',r3:'🟨',r4:'🟧',r5:'🟥'};
const today=()=>{const d=new Date();return d.getFullYear()*10000+(d.getMonth()+1)*100+d.getDate()};
const ACT={
jeux(){go({s:'jeux'})},pays(){go({s:'pays'})},quiz(d){quiz(d.k)},qredo(){quiz(V.k,V.miss.slice())},ans(d){answer(+d.t)},qnext(){qnext()},
uni(d){const u=UN.find(x=>x.id===d.u);if(D.u!==u.id){setDeck(M.last?.[u.id]||u.d[0]);save();draw()}},deck(d){setDeck(d.d);(M.last=M.last||{})[D.u]=D.id;save();V={s:V.s};draw()},
tell(d){tell(+d.c)},mycats(){myCats()},
fav(d){const c=+d.c,id=fk(c),v=+d.v;if(M.fav[id]===v)delete M.fav[id];else M.fav[id]=v;save();
  document.querySelectorAll(`[data-fr="${c}"]`).forEach(e=>e.outerHTML=favRows([c]));document.querySelectorAll(`[data-fb="${c}"]`).forEach(e=>e.outerHTML=favBig(c));
  toast(M.fav[id]>0?'Tirée plus souvent':M.fav[id]<0?'Ne sera plus tirée au sort':'Catégorie remise à la normale',CA[c].n);
  if(V.s==='setup'&&V.src.id==='alea'&&M.fav[id]<0&&V.cats.includes(c)){const s=$('.sheet');ACT.swap({i:V.cats.indexOf(c)});if(s)app.append(s)}},
lucky(){country(Math.random()*CO.length|0)},chip(d){tapC(+d.i)},slot(d){tapS(+d.j)},valid(){validate()},
home(){if(SM)return ACT.sal();go({s:'home'})},gr(){go({s:'gr'})},gu(d){const u=UN.find(x=>x.id===d.u);if(D.u!==u.id){setDeck(M.last?.[u.id]||u.d[0]);save()}go({s:'gr'})},grilles(){go({s:'grilles'})},resume(){go({s:'play',spin:true})},
rnd(){go({s:'setup',src:{id:'alea',n:'Aléatoire',e:'🎲',c:RND},cats:randomCats()})},
reroll(){V.cats=randomCats();draw()},
swap(d){const i=+d.i,k=V.cats.filter((_,j)=>j!==i),old=V.cats[i];let n;for(let t=0;t<20&&(n==null||n===old);t++)n=randomCats(k)[7];V.cats[i]=n;draw()},
pre(d){const p=PRE[d.i];go({s:'setup',src:strip(p),cats:p.k.map(k=>BY[k])})},
own(d){const o=M.own[d.i];const c=o.k.map(k=>BY[k]).filter(x=>x!=null);go({s:'setup',src:srcOwn(d.i),cats:c.length<8?randomCats(c):c})},
delown(){M.own.splice(V.src.own,1);save();go({s:'grilles'});toast('Grille supprimée')},
pick(){if(SM&&sKeep?.d===D.id){V=sKeep.v;return draw()}go({s:'pick',cats:[],src:{id:'perso',n:'Mes catégories',e:'🎛️',c:OWN}})},
tog(d){const c=+d.c,i=V.cats.indexOf(c);if(i>=0)V.cats.splice(i,1);else if(V.cats.length<8)V.cats.push(c);else return toast('Déjà 8 catégories','Retires-en une d’abord');draw()},
fill(){V.cats=V.cats.length>7?randomCats():randomCats(V.cats);draw()},
grp(d){V.g=d.g;V.q='';const p=$('.chips').scrollLeft;draw();$('.chips').scrollLeft=p;$('#ps').scrollTop=0},
keep(){sheet('Garder cette grille',`<div class="set"><input class="in" id="gn" maxlength="22" placeholder="Nom de la grille" aria-label="Nom de la grille"><button class="big" data-a="keepok">Enregistrer</button></div>`);$('#gn').focus()},
keepok(){const n=$('#gn').value.trim()||'Ma grille '+(M.own.length+1);M.own.unshift({n,d:D.id,t:Date.now(),k:V.cats.map(c=>CA[c].id)});save();$('.sheet').remove();V.src=srcOwn(0);V.s='setup';draw();toast('Grille enregistrée','Elle est dans Grilles à thème')},
start(){start(V.cats.slice(),strip(V.src))},
put(d){place(+d.j)},
joker(){if(busy)return;const r=run();[r.ct[r.pos],r.jk]=[r.spare,true];save();go({s:'play',spin:true})},
again(){if(M.game.day)return;sheet('Recommencer ?',`<div class="set"><button class="big" data-a="next">${D.w.fem?'Nouvelles':'Nouveaux'} ${D.w.p}</button><button class="big lite" data-a="same">Reprendre la même grille du début</button></div>`)},
same(){const g=M.game;if(g.day)return;start(g.cats,g.src,g)},
next(){const g=M.game;start(g.src.id==='alea'?randomCats():g.cats,g.src.id==='jour'?{...g.src,id:'code',n:'Grille libre'}:g.src,{style:g.style,lvl:g.lvl,reg:g.reg})},
who(d){V.p=+d.p;draw()},perf(d){V.perf=+d.v;const y=$('.scr').scrollTop;draw();$('.scr').scrollTop=y},
detail(d){info(+d.c,+d.t)},info(d){info(+d.c,d.t!=null?+d.t:null)},country(d){country(+d.t)},
share(){copy(code(M.game))},
shut(){$('.sheet')?.remove()},
opts(){sheet('Réglages',`<div id="os">${optsHTML()}</div>`)},
opt(d){M.opt[d.k]=+d.v;save();if($('#os'))$('#os').innerHTML=optsHTML();else{const y=$('.scr').scrollTop;draw();$('.scr').scrollTop=y}},
addp(){M.names.push('Joueur '+(M.names.length+1));save();$('#os').innerHTML=optsHTML()},
delp(d){M.names.splice(d.i,1);save();$('#os').innerHTML=optsHTML()},
ranks(){go({s:'ranks'})},hist(){go({s:'hist'})},
code(){sheet('Jouer la grille d’un ami',`<div class="set"><small>Le code donne les mêmes pays dans le même ordre. On le copie depuis l’écran de fin.</small><input class="in" id="cd" autocapitalize="characters" autocomplete="off" placeholder="Code de 24 caractères" aria-label="Code"><button class="big" data-a="codeok">Jouer</button></div>`)},
codeok(){const g=decode($('#cd').value);if(typeof g==='string')return toast(g);start(g.cats,{id:'code',n:'Grille partagée',e:'🔗',c:RND},g)},
rules(){sheet('Règles',`<div class="set"><p>Huit pays, animaux ou sportifs arrivent un par un. Pour chacun, choisissez la catégorie où il est le mieux classé. Chaque catégorie ne sert qu’une fois.</p><p>Le rang devient vos points : 1er = 1 point, 30e = 30 points. Au-delà du 100e, ou s’il n’est pas classé, c’est 100 points.</p><p>Trois façons de jouer : classique, inversé (les catégories arrivent, vous choisissez à qui les donner) et tout d’un coup (les 8 sont visibles et vous les rangez librement).</p><p>La fusée est un autre jeu : une question, et il faut trouver la bonne réponse la plus rare pour monter le plus haut.</p><p>Le plus petit total gagne. À la fin, la partie parfaite montre le meilleur total possible avec ces huit-là.</p></div>`)}
};
//@FUSEE
//@JOUR
//@UNDER
//@CHALL
app.addEventListener('click',e=>{const b=e.target.closest('[data-a]');if(!b||b.disabled)return;
  if(b.classList.contains('sheet')&&e.target!==b)return;
  if(b.dataset.a==='shut'&&$('#os')){$('.sheet').remove();if(['gr','setup','jeux'].includes(V.s))draw();return}
  ACT[b.dataset.a](b.dataset)});
app.addEventListener('keydown',e=>{if(['ty','jy'].includes(e.target.id)&&e.key==='Enter')$('#sg .ansb')?.click();if(e.target.id==='fi'&&e.key==='Enter')$('#fg .ansb')?.click()});
app.addEventListener('input',e=>{const t=e.target;if(t.id==='ty')return suggest(t.value);if(t.id==='jy')return suggest(t.value,JQ().k,qok(JQ().k));if(t.id==='fi')return fsug(t.value);if(t.id==='q'){V.q=t.value;draw()}else if(t.dataset.n!=null){M.names[t.dataset.n]=t.value.trim()||'Joueur '+(+t.dataset.n+1);save()}});
/* parties de fusée commencées avec d'autres listes : leurs numéros de question ne correspondent plus */
for(const u in M.fus)if(M.fus[u]?.day!==today()||M.fus[u].v!==fver(u))delete M.fus[u];if(M.jf&&M.jf.v!==fver(jour(M.jf.day)[1]))M.jf=null;
/* la Formule 1 a été retirée le 31/12/2026 : une grille du jour jouée dessus ne compte pas, le nouveau jeu reste à faire */
for(const d in M.jh)if(/^.-f1-/.test(M.jh[d].j)){delete M.jh[d];if(M.eq?.ok[d]){delete M.eq.ok[d];M.tel=alea(12,'abcdefghijklmnopqrstuvwxyz0123456789')}}if(M.jg?.deck==='f1')M.jg=null;
delete M.dgs;jclean();if(M.jg&&M.jg.ver!==deckOf(M.jg.deck).ver)M.jg=null;if(M.game?.day)M.game=M.game.sal?null:M.jg;
if(M.game&&(!M.game.src||M.game.ver&&M.game.ver!==deckOf(M.game.deck).ver||M.game.cats.some(c=>!deckOf(M.game.deck).cats[c])||M.game.runs.some(r=>r.ct.some(t=>!deckOf(M.game.deck).items[t]))||M.game.style==null))M.game=null;
sync();
window.PHOK=()=>{if(['pays','jeux','ranks'].includes(V.s)&&!$('.sheet')&&document.activeElement?.tagName!=='INPUT')draw()};
draw();
const loadPacks=()=>{for(const f of PACKS){const s=document.createElement('script');s.src=f;document.body.append(s)}};
if('serviceWorker'in navigator&&document.querySelector('link[rel=manifest]')){const sw=navigator.serviceWorker,had=sw.controller;sw.ready.then(r=>r.active.postMessage('photos'));
  sw.register('sw.js',{updateViaCache:'none'}).then(r=>document.addEventListener('visibilitychange',()=>{if(!document.hidden)r.update().catch(()=>{})})).catch(()=>{});
  /* une nouvelle version est arrivée : on l'affiche tout de suite si on est à l'accueil, sinon à la prochaine ouverture */
  sw.addEventListener('controllerchange',()=>{if(!had)return;if(V.s==='home'&&!$('.sheet'))location.reload();else toast('Mise à jour prête','Elle s’affichera à la prochaine ouverture')})}
loadPacks();
}
