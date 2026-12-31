/* ---------- Challenge : un salon, un code, la même partie en même temps sur chaque téléphone ---------- */
const SVER='@@SVER',CHC=['#0a8f86','#053f4d'],LET='ABCDEFGHJKLMNPQRSTUVWXYZ';
let S=null,sOff=false,sTm=0,sRun=0,sWake=null;
const smin=()=>M.tel=M.tel||alea(12,'abcdefghijklmnopqrstuvwxyz0123456789'),sin=()=>['sal','sres','sgo'].includes(V.s),
 sact=()=>!!M.sl&&(sin()||SL&&['play','end','jq','fq','fly','fend'].includes(V.s));
/* une partie reçue d'un autre téléphone n'est acceptée que si elle est connue ici */
const sok=p=>{const g=p?.g;if(!Array.isArray(g)||!Number.isInteger(p.s))return false;if(g[0]==='f')return UN.some(u=>u.id===g[1]);return DK.some(d=>d.id===g[1])&&(g[0]==='g'?[0,1,2].includes(g[2]):g[0]==='q'&&g[2]!=='photo'&&Object.hasOwn(Q,g[2]))};
const sfait=g=>g.runs?g.runs[0].at.filter(x=>x!=null).length:g.a.length,snb=p=>p.g[0]==='g'?8:p.g[0]==='q'?10:FQ,
 spt=g=>g.fin??(g.runs?0:g.k?jqt(g):Math.round(ftot(g)/FQ)),sdet=g=>g.runs?g.runs[0].at:g.a.map(a=>[a.k??a.t??a.i??null,a.p]);
const sjeu=p=>{const I=jinfo(p.g);return I.n+', '+I.s.toLowerCase()};
async function spush(){const g=M.sg;if(!g||g.snt||!M.sl||g.sal!==M.sl.m)return;const k=sfait(g),f=g.fin!=null;if(!f&&k===g.pk)return;
  await api('salon_score',{c:M.sl.c,t:M.tel,m:g.sal,k,s:spt(g),f,d:f?sdet(g):null});g.pk=k;if(f)g.snt=1;save()}
async function spoll(){clearTimeout(sTm);if(!sact()||document.hidden||sRun)return;sRun=1;const c=M.sl.c;
  try{await spush();const t0=Date.now(),e=await api('salon_etat',{c,t:M.tel}),rt=(Date.now()-t0)/2;sOff=false;
    if(M.sl?.c===c){if(!e){M.sl=S=null;SL=false;save();if(V.s!=='home')go({s:'cha'});toast('Ce salon est fermé')}else{S=e;srecv(e,rt)}}}
  catch{if(M.sl?.c===c){sOff=true;sdraw()}}
  sRun=0;clearTimeout(sTm);if(sact())sTm=setTimeout(spoll,sin()?2000:3500)}
function srecv(e,rt){const l=M.sl;if(e.m>l.m){const first=!l.m,all=e.r.length&&e.r.every(r=>r.f);
    if(first&&(e.dans<-150||all)||!sok(e.p)){l.m=e.m;l.p=sok(e.p)?e.p:null;M.sg=null;save();return sdraw()}
    clearInterval(fclock.t);clearInterval(jclock.t);l.m=e.m;l.p=e.p;l.T=Date.now()+e.dans*1000-rt;M.sg=null;SL=false;busy=false;save();
    if(e.p.v!==SVER){go({s:'sal'});return toast('Versions différentes','Fermez et rouvrez l’appli sur chaque téléphone',5000)}
    go({s:'sgo'});return stick()}
  sdraw()}
/* redessine sans gêner : ni pendant un choix, ni par-dessus une fenêtre */
function sdraw(){if(!['sal','sres'].includes(V.s)||$('.sheet'))return;const y=$('.scr').scrollTop;draw();$('.scr').scrollTop=y}
function stick(){clearInterval(stick.t);const f=()=>{if(V.s!=='sgo')return clearInterval(stick.t);const n=Math.ceil((M.sl.T-Date.now())/1000);if(n<1){clearInterval(stick.t);return splay()}const b=$('#sn');if(b&&b.textContent!==String(n)){b.textContent=n;b.classList.remove('pop');void b.offsetWidth;b.classList.add('pop')}};f();stick.t=setInterval(f,100)}
const sfus=(u,s)=>{const L=FU(u).q,r=rng(s+5),o=[];for(const[d,k]of[[1,2],[2,3],[3,2]])o.push(...shuf(L.map((_,i)=>i).filter(i=>L[i][2]===d),r).slice(0,k));return o};
function splay(){const p=M.sl.p,[k,d,x]=p.g,m=M.sl.m,n=M.sg?.sal!==m;SL=true;setDeck(k==='f'?UN.find(u=>u.id===d).d[0]:d);
  if(k==='g'){if(n)start(randomCats([],rng(p.s),true),{id:'salon',n:'Challenge',e:'⚡',c:un().c},{seed:p.s,style:x,lvl:p.l?1:0,reg:0,day:1,sal:m});else{M.game=M.sg;go({s:'play',spin:x<2})}}
  else if(k==='q'){if(n)M.sg={sal:m,k:x,q:jquest(x,rng(p.s)),a:[],t0:0};save();jnext()}
  else{if(n)M.sg={sal:m,jour:1,q:sfus(d,p.s),a:[]};save();const g=M.sg;if(g.n0===g.a.length&&g.t0){go({s:'fq',free:g});fclock()}else{V={s:'fus',free:g};fnext()}}
  spoll()}
function sdone(p){const g=M.sg;g.fin=p;SL=false;save();go({s:'sres'});spoll()}
async function slaunch(g){const p={g,s:Math.random()*36**5|0,l:M.sl.l??0,v:SVER};if(slaunch.b)return;slaunch.b=1;const b=$('.foot .big:last-child');if(b)b.disabled=true;
  try{await api('salon_lancer',{c:M.sl.c,t:M.tel,m:S.m+1,p});sRun=0;await spoll()}catch{toast('Salon injoignable','Vérifie ta connexion et réessaie');if(b)b.disabled=false}slaunch.b=0}
/* avant de relancer : prévenir si quelqu'un joue encore */
const sgoing=()=>S.m?S.j.filter(j=>j.ici&&!j.moi&&!S.r.find(r=>r.i===j.i&&r.f)&&S.r.some(r=>r.i===j.i)):[];
function sask(g){const L=sgoing();if(!L.length)return slaunch(g);sask.g=g;sheet('La partie n’est pas finie',`<div class="set"><p>${L.map(j=>esc(j.n)).join(', ')} ${L.length>1?'jouent':'joue'} encore. Lancer la suite arrête la partie en cours.</p><button class="big" data-a="shut">Attendre</button><button class="big lite" data-a="sforce">Lancer quand même</button></div>`)}
const sava=i=>`<i class="bul" style="background:${uava(i-1)}">${esc((S.j.find(j=>j.i===i)?.n||'?').slice(0,1).toUpperCase())}</i>`;
const ssq=(r,g)=>{if(!Array.isArray(r.d))return'';const k=M.sl.p.g[0];return r.d.map((x,i)=>k==='g'?(g?SQ[rkCls(pts(g.cats[+x]??g.cats[0],g.runs[0].ct[i]))]:''):k==='q'?(x[1]>85?'🟩':x[1]?'🟨':'🟥'):fsq(+x[1])).join('')};
Object.assign(VIEW,{
cha(){theme(CHC);return`<div class="scr">${top('⚡ Challenge')}<div class="card jc"><i>📱📱📱</i><b>Tous en même temps</b><p>Chacun sur son téléphone, la même partie au même moment. À la fin, vous comparez vos réponses.</p></div>
  <div class="card"><div class="set"><b>Ton pseudo</b><input class="in" id="sp" maxlength="14" placeholder="Ton pseudo" aria-label="Ton pseudo" autocomplete="off" value="${esc(M.ps||'')}"></div></div>
  <button class="big" style="flex:none" data-a="snew">Créer un salon</button>
  <div class="card"><div class="set"><b>Un ami a déjà créé le salon ?</b><input class="in scode" id="sc" maxlength="4" placeholder="CODE" aria-label="Code du salon" autocapitalize="characters" autocomplete="off" autocorrect="off" spellcheck="false"><button class="big lite" data-a="sjoin">Rejoindre</button></div></div>
  <p class="lightnote" style="text-align:center">Il faut du réseau sur chaque téléphone. Le salon se ferme tout seul au bout de deux jours.</p></div>`},
sal(){theme(CHC);const l=M.sl;if(!l)return VIEW.cha();setDeck(l.d||'pays');const u=un(),g=l.g||['g',D.id,0],J=S?.j||[],n=J.filter(j=>j.ici).length,cur=l.p?.v===SVER&&(M.sg?.sal===l.m?M.sg.fin==null:!!S&&!(S.r.length&&S.r.every(r=>r.f)));
  const T=(k,e,n,t,c)=>`<button class="tile" data-a="spick" data-g='${JSON.stringify(k)}' aria-pressed="${JSON.stringify(k)===JSON.stringify(g)}"><i style="background:${c}">${e}</i><b>${n}</b><small>${t}</small></button>`;
  return`<div class="scr">${top('⚡ Challenge')}
  <div class="card scd"><div><small>Code du salon</small><b>${l.c}</b></div><button class="big lite" data-a="sinv">Inviter</button></div>
  <div class="card"><div class="set"><b>${J.length>1?J.length+' joueurs':'En attente des autres'}</b><div class="spl">${J.map(j=>`<div class="${j.ici?'':'off'}">${sava(j.i)}<span>${esc(j.n)}${j.moi?' (toi)':''}<small>${j.v!==SVER&&!j.moi?'version différente':!j.ici?'absent':fnum(j.tot)+' points'}</small></span></div>`).join('')||'<p class="note">Connexion au salon…</p>'}</div>${J.length<2?'<small>Sur les autres téléphones : Challenge, puis le code.</small>':''}${J.some(j=>j.v!==SVER&&j.ici)?'<small>Fermez et rouvrez l’appli sur chaque téléphone pour avoir tous la même version.</small>':''}${sOff?'<small>Salon injoignable pour l’instant, je réessaie.</small>':''}</div></div>
  ${cur?`<button class="big" style="flex:none" data-a="sres1">${M.sg?'Reprendre ma partie':'Rejoindre la partie en cours'}</button>`:l.m&&l.p?'<button class="big sec" style="flex:none" data-a="sres">Résultats de la dernière partie</button>':''}
  <div class="lbl">On joue à quoi ?</div><button class="hot" data-a="shas"><i>🎲</i><span><b>Surprise</b>Un jeu tiré au sort, lancé tout de suite</span></button>
  <div class="chips dk">${DK.map(d=>({id:d.id,e:d.e,n:d.n})).sort((a,b)=>UN.findIndex(u=>u.d.includes(a.id))-UN.findIndex(u=>u.d.includes(b.id))).map(d=>`<button data-a="sdk" data-d="${d.id}" aria-pressed="${d.id===D.id}">${d.e} ${d.n}</button>`).join('')}</div>
  <div class="tiles" style="max-height:none">${T(['g',D.id,0],'🎯','Les huit','Classique',u.c[0])}${T(['g',D.id,2],'🧩','Les huit','Tout d’un coup',u.c[0])}${Object.entries(Q).filter(([k,q])=>k!=='photo'&&(!q.d||q.d())).map(([k,q])=>T(['q',D.id,k],q.art,q.n,'10 questions',q.c)).join('')}${T(['f',u.id],'🚀','La fusée',u.n,FC[0])}</div>
  ${g[0]==='g'?`<div class="card quick"><div class="set"><b>${cap1(D.w.p)}</b><div class="seg">${(D.w.fem?['Connues','Toutes']:['Connus','Tous']).map((t,i)=>`<button data-a="slvl" data-v="${i}" aria-pressed="${(l.l??0)===i}">${t}</button>`).join('')}</div></div></div>`:''}
  <button class="more" style="color:#fff;margin:0" data-a="sout">Quitter le salon</button></div>
  <div class="foot"><button class="big" data-a="slaunch" ${S?.j?'':'disabled'}>Lancer pour tout le monde${n>1?' ('+n+')':''}</button></div>`},
sgo(){theme(CHC);const p=M.sl.p,I=jinfo(p.g);return`<div class="pass"><p>${I.e} ${esc(I.n)}, ${esc(I.s.toLowerCase())}</p><h2 id="sn" class="sn"></h2><p>${I.t}.</p><p>${(S?.j||[]).filter(j=>j.ici).map(j=>esc(j.n)).join(', ')}</p></div>`},
sres(){theme(CHC);const l=M.sl;if(!l?.p||!S)return VIEW.sal();const p=l.p,g=M.sg?.sal===l.m?M.sg:null,I=jinfo(p.g),N=snb(p),R=S.j.map(j=>({...j,r:S.r.find(r=>r.i===j.i)})).filter(j=>j.r||j.ici).map(j=>j.moi&&g?.fin!=null&&!j.r?.f?{...j,r:{i:j.i,k:N,s:g.fin,f:true,d:sdet(g)}}:j).sort((a,b)=>(b.r?.f?1:0)-(a.r?.f?1:0)||(b.r?.f?b.r.s-a.r.s:(b.r?.k||0)-(a.r?.k||0))||a.i-b.i),F=R.filter(j=>j.r?.f),W=R.filter(j=>!j.r?.f&&j.ici),pos=j=>F.findIndex(x=>x.r.s===j.r.s),all=F.length&&!W.length,win=F.filter(j=>j.r.s===F[0].r.s);
  if(p.g[0]!=='f')setDeck(p.g[1]);
  const T=S.j.slice().sort((a,b)=>b.tot-a.tot);
  return`<div class="scr">${top('Résultats','sal')}<p class="lightnote" style="text-align:center">${I.e} ${esc(I.n)}, ${esc(I.s.toLowerCase())}</p>
  <p class="verdict">${!F.length?'La partie est en cours':!all?(W.length>1?W.length+' joueurs terminent encore…':esc(W[0].n)+' termine encore…'):F.length<2?'Partie terminée':win.length>1?'Égalité entre '+win.map(j=>esc(j.n)).join(' et ')+' !':esc(win[0].n)+' gagne la partie !'}</p>
  <div class="card res" style="padding-block:4px">${R.map(j=>`<div class="li"><b class="n" style="text-align:left;font-size:20px">${j.r?.f?['🥇','🥈','🥉'][pos(j)]||pos(j)+1:'…'}</b><span style="${j.moi?'color:var(--c)':''}">${esc(j.n)}${j.moi?' (toi)':''}<small>${j.r?.f?ssq(j.r,g?.runs?g:null):!j.ici?'parti':j.r?'en cours, '+j.r.k+' sur '+N:'pas encore commencé'}</small></span><b style="font-size:20px">${j.r?.f?fnum(j.r.s):''}</b></div>`).join('')}</div>
  ${sOff?'<p class="lightnote" style="text-align:center">Salon injoignable pour l’instant, je réessaie.</p>':''}
  ${g?.fin!=null?`<div class="lbl">Qui a répondu quoi ?</div><div class="card res scmp" style="padding-block:4px">${scmp(p,g,F)}</div>${p.g[0]==='q'?'':`<button class="big sec" style="flex:none" data-a="smine">${p.g[0]==='g'?'Revoir ma grille et la partie parfaite':'Revoir mes réponses'}</button>`}`:''}
  <div class="lbl">Score du salon</div><div class="card res" style="padding-block:4px">${T.map(j=>`<div class="li"><b class="n" style="text-align:left">${T.findIndex(x=>x.tot===j.tot)+1}</b><span>${esc(j.n)}</span><b style="font-size:20px">${fnum(j.tot)}</b></div>`).join('')}</div></div>
  <div class="foot"><button class="big sec" data-a="sal">Autre jeu</button><button class="big" data-a="sagain">Rejouer</button></div>`}
});
/* la comparaison, question par question */
function scmp(p,g,F){const L=F.filter(j=>Array.isArray(j.r.d)),nm=j=>`<em style="color:${uava(j.i-1)}">${esc(j.n)}</em>`;
  if(p.g[0]==='g'){const ct=g.runs[0].ct;return ct.map((t,i)=>{const X=L.map(j=>[j,g.cats[+j.r.d[i]]]).filter(x=>x[1]!=null).sort((a,b)=>pts(a[1],t)-pts(b[1],t));return`<div class="li"><i class="f">${flag(t)}</i><span>${esc(CO[t][1])}${X.map(([j,c])=>`<small>${nm(j)} ${CA[c].e} ${esc(CA[c].n)} <b class="rk ${rkCls(pts(c,t))}">${rkTxt(c,t)}</b></small>`).join('')}</span></div>`}).join('')}
  if(p.g[0]==='q')return g.q.map((c,i)=>{const ok=L.filter(j=>+j.r.d[i]?.[0]===c.t),ko=L.filter(j=>!ok.includes(j));return`<div class="li"><i class="f">${p.g[2]==='duel'?CA[c.cat].e:flag(c.t)}</i><span>${p.g[2]==='duel'?esc(CA[c.cat].n)+' : ':''}${esc(CO[c.t][1])}${Q[g.k].lab(c.t)!==CO[c.t][1]?' : '+esc(Q[g.k].lab(c.t)):''}<small>${ok.length?'✅ '+ok.map(nm).join(', '):''}${ok.length&&ko.length?'<br>':''}${ko.map(j=>'❌ '+nm(j)+(CO[+j.r.d[i]?.[0]]?' : '+esc(Q[g.k].lab(+j.r.d[i][0])):'')).join('<br>')}</small></span></div>`}).join('');
  const Z=FU(p.g[1]);return g.q.map((q,i)=>`<div class="li"><span>${esc(Z.q[q][0])}${L.slice().sort((a,b)=>b.r.d[i]?.[1]-a.r.d[i]?.[1]).map(j=>{const[x,s]=j.r.d[i]||[];return`<small>${nm(j)} ${x==null||!Z.n[x]?'pas de réponse':esc(Z.n[x][0])} <b class="rk ${s>=800?'r1':s>=500?'r2':s>=250?'r3':s?'r4':'r5'}">${fnum(+s||0)}</b></small>`}).join('')}</span></div>`).join('')}
const soops=x=>x?.code==='22023'?toast('Ce salon est complet'):x?.code==='PGRST202'?toast('Bientôt disponible','La base de données attend encore son réglage'):toast('Salon injoignable','Vérifie ta connexion et réessaie');
const senter=async(f,c,p)=>{const r=await api(f,{c,t:smin(),n:p,v:SVER});if(!r)return false;M.ps=p;M.sl={c,m:0,p:null,d:D.id,l:0};M.sg=null;S=null;save();go({s:'sal'});try{sWake=await navigator.wakeLock?.request('screen')}catch{}spoll();return true};
Object.assign(ACT,{
cha(){if(M.sl){go({s:'sal'});return spoll()}go({s:'cha'})},
async snew(){const p=$('#sp').value.trim(),b=$('[data-a=snew]');let er;if(!p)return $('#sp').focus(),toast('Choisis un pseudo');b.disabled=true;
  for(let k=0;k<4;k++)try{await senter('salon_creer',alea(4,LET),p);return}catch(x){if(x.code==='23505')continue;er=x;break}b.disabled=false;soops(er)},
async sjoin(){const p=$('#sp').value.trim(),c=$('#sc').value.toUpperCase().replace(/[^A-Z]/g,''),b=$('[data-a=sjoin]');if(!p)return $('#sp').focus(),toast('Choisis un pseudo');if(c.length!==4)return toast('Le code a 4 lettres');b.disabled=true;
  try{if(await senter('salon_entrer',c,p))return;toast('Aucun salon avec ce code')}catch(x){soops(x)}b.disabled=false},
sal(){SL=false;go({s:'sal'});spoll()},sres(){if(M.sg&&M.sg.sal===M.sl.m)SL=false;go({s:'sres'});spoll()},sres1(){splay()},squit(){clearInterval(fclock.t);clearInterval(jclock.t);SL=false;go({s:'sal'});spoll();toast('Partie en pause','Les autres continuent')},
sdk(d){M.sl.d=d.d;const g=M.sl.g;M.sl.g=g?.[0]==='g'?['g',d.d,g[2]]:g?.[0]==='f'?['f',deckOf(d.d).u]:['g',d.d,0];save();sdraw()},
spick(d){M.sl.g=JSON.parse(d.g);save();sdraw()},slvl(d){M.sl.l=+d.v;save();sdraw()},
slaunch(){if(S)sask(M.sl.g||['g',D.id,0])},shas(){if(S)sask(JL[Math.random()*JL.length|0])},sagain(){if(S)sask(M.sl.p.g)},sforce(){$('.sheet').remove();slaunch(sask.g)},
smine(){const g=M.sg;if(g.runs){M.game=g;go({s:'end',p:0,perf:false})}else{setDeck(UN.find(u=>u.id===M.sl.p.g[1]).d[0]);go({s:'fend',free:g})}},
sinv(){send(`Rejoins mon salon sur Planète huit !\nCode : ${M.sl.c}\nDans l’appli : Challenge, puis le code.\n${SITE}`)},
sout(){sheet('Quitter le salon ?',`<div class="set"><p>Tu pourras revenir avec le code ${M.sl.c}, tes points restent.</p><button class="big" data-a="shut">Rester</button><button class="big lite" data-a="soutok">Quitter</button></div>`)},soutok(){M.sl=M.sg=S=null;SL=false;try{sWake?.release()}catch{}save();$('.sheet').remove();go({s:'home'})}
});
document.addEventListener('visibilitychange',()=>{if(!document.hidden)spoll()});addEventListener('online',()=>spoll());
app.addEventListener('keydown',e=>{if(e.key==='Enter'&&e.target.id==='sc')ACT.sjoin()});
