/* ---------- Challenge : un salon, un code, la même partie en même temps sur chaque téléphone ---------- */
const SVER='@@SVER',CHC=['#0a8f86','#053f4d'],LET='ABCDEFGHJKLMNPQRSTUVWXYZ';
let S=null,sOff=false,sTm=0,sRun=0,sWake=null,sKeep=null;
const smin=()=>M.tel=M.tel||alea(12,'abcdefghijklmnopqrstuvwxyz0123456789'),sin=()=>['sal','sres','sgo'].includes(V.s),
 sact=()=>!!M.sl&&(sin()||SM||SL&&['play','end','jq','fq','fly','fend'].includes(V.s));
/* une partie reçue d'un autre téléphone n'est acceptée que si elle est connue ici */
const nin=(a,n)=>Array.isArray(a)&&a.every(x=>Number.isInteger(x)&&x>=0&&x<n);
const sok=p=>{const g=p?.g;if(!Array.isArray(g)||!Number.isInteger(p.s))return false;if(g[0]==='f')return UN.some(u=>u.id===g[1]);const d=DK.find(d=>d.id===g[1]);if(!d)return false;
  if(g[0]==='g')return[0,1,2].includes(g[2])&&nin(p.c,d.cats.length)&&p.c.length===8&&new Set(p.c).size===8&&typeof p.n==='string'&&p.n.length<41&&Number.isInteger(p.r)&&p.r>=0&&p.r<6;
  return g[0]==='q'&&Object.hasOwn(Q,g[2])&&Array.isArray(p.q)&&p.q.length>0&&p.q.length<21&&p.q.every(x=>Array.isArray(x)&&(g[2]==='duel'?x.length===4&&nin([x[3]],d.cats.length)&&nin(x.slice(0,3),d.items.length):x.length>2&&nin(x,d.items.length)))};
/* ce qu'on envoie au salon : tout ce qu'il faut pour que chaque téléphone ait exactement la même partie */
const mkG=(c,src,o={})=>({g:['g',D.id,o.style??M.opt.style],c,n:String(src.n).slice(0,40),e:String(src.e).slice(0,8),a:src.id==='alea'?1:0,l:+(o.lvl??M.opt.lvl),r:+(o.reg??M.opt.reg),h:+!!(o.hide??M.opt.hide),t:+!!(o.tip??M.opt.tip),...(o.seed!=null?{s:o.seed}:{})});
function mkQ(k,w,N,l,r){const F=qok(k).filter(i=>l||known(i)),a=F.filter(i=>inReg(i,r)),P=a.length>=4?a:F;let L=jquest(k,Math.random,N,P,[]);if(L.length<5)L=jquest(k,Math.random,N,qok(k),[]);return{g:['q',D.id,k],w,N,l:+l,r:+r,q:L.map(c=>k==='duel'?[c.t,...c.o,c.cat]:[c.t,...c.o.filter(x=>x!==c.t)])}}
const mkS=g=>{if(g[0]==='f')return{g};setDeck(g[1]);return g[0]==='g'?mkG(randomCats(),{id:'alea',n:'Au hasard',e:'🎲'},{style:g[2],lvl:0,reg:0,hide:0,tip:1}):mkQ(g[2],0,10,0,0)};
/* la même chose en rejouant : mêmes réglages, nouveau tirage */
const mkA=p=>{const g=p.g;if(g[0]==='f')return{g};setDeck(g[1]);const{s,v,...o}=p;return g[0]==='g'?{...o,c:p.a?randomCats():p.c}:mkQ(g[2],p.w,p.N,p.l,p.r)};
const sinf=p=>{const I=jinfo(p.g);I.s=I.s.toLowerCase();if(p.g[0]==='f')return I;const d=deckOf(p.g[1]),x=(p.r&&d.reg[p.r]?', '+d.reg[p.r]:'')+(p.l?'':', '+d.w.p+(d.w.fem?' connues':' connus'));return p.g[0]==='g'?{...I,e:p.e||I.e,n:p.n,s:I.s+x+(p.h?', suspense':'')}:{...I,s:I.s+x+(p.w?', à écrire':''),t:p.q.length+' questions, une bonne réponse rapide rapporte plus'}};
const sfait=g=>g.runs?g.runs[0].at.filter(x=>x!=null).length:g.a.length,snb=p=>p.g[0]==='g'?8:p.g[0]==='q'?p.q.length:FQ,
 spt=g=>g.fin??(g.runs?0:g.k?jqt(g):Math.round(ftot(g)/FQ)),sdet=g=>g.runs?g.runs[0].at:g.a.map(a=>[a.k??a.t??a.i??null,a.p]);
async function spush(){const g=M.sg;if(!g||g.snt||!M.sl||g.sal!==M.sl.m)return;const k=sfait(g),f=g.fin!=null;if(!f&&k===g.pk)return;
  await api('salon_score',{c:M.sl.c,t:M.tel,m:g.sal,k,s:spt(g),f,d:f?sdet(g):null});g.pk=k;if(f)g.snt=1;save()}
async function spoll(){clearTimeout(sTm);if(!sact()||document.hidden||sRun)return;sRun=1;const c=M.sl.c;
  try{await spush();const t0=Date.now(),e=await api('salon_etat',{c,t:M.tel}),rt=(Date.now()-t0)/2;sOff=false;
    if(M.sl?.c===c){if(!e){M.sl=S=null;SL=SM=false;save();if(V.s!=='home')go({s:'cha'});toast('Ce salon est fermé')}else{S=e;const me=e.j.find(j=>j.moi);if(me&&me.v!==SVER){me.v=SVER;api('salon_entrer',{c,t:M.tel,n:me.n,v:SVER}).catch(()=>{})}srecv(e,rt)}}}
  catch{if(M.sl?.c===c){sOff=true;sdraw()}}
  sRun=0;clearTimeout(sTm);if(sact())sTm=setTimeout(spoll,sin()?2000:3500)}
function srecv(e,rt){const l=M.sl;if(e.m>l.m){const first=!l.m,all=e.r.length&&e.r.every(r=>r.f);
    if(first&&(e.dans<-150||all)||!sok(e.p)){l.m=e.m;l.p=sok(e.p)?e.p:null;M.sg=null;save();return sdraw()}
    if(SM&&V.s==='pick')sKeep={d:D.id,v:{...V}};SM=false;$('.sheet')?.remove();clearInterval(fclock.t);clearInterval(jclock.t);l.m=e.m;l.p=e.p;l.T=Date.now()+e.dans*1000-rt;M.sg=null;SL=false;busy=false;save();
    if(e.p.v!==SVER){go({s:'sal'});return toast('Versions différentes','Fermez et rouvrez l’appli sur chaque téléphone',5000)}
    go({s:'sgo'});return stick()}
  sdraw()}
/* redessine sans gêner : ni pendant un choix, ni par-dessus une fenêtre */
function sdraw(){if(!['sal','sres'].includes(V.s)||$('.sheet'))return;const y=$('.scr').scrollTop;draw();$('.scr').scrollTop=y}
function stick(){clearInterval(stick.t);const f=()=>{if(V.s!=='sgo')return clearInterval(stick.t);const n=Math.ceil((M.sl.T-Date.now())/1000);if(n<1){clearInterval(stick.t);return splay()}const b=$('#sn');if(b&&b.textContent!==String(n)){b.textContent=n;b.classList.remove('pop');void b.offsetWidth;b.classList.add('pop')}};f();stick.t=setInterval(f,100)}
const sfus=(u,s)=>{const L=FU(u).q,r=rng(s+5),o=[];for(const[d,k]of[[1,2],[2,3],[3,2]])o.push(...shuf(L.map((_,i)=>i).filter(i=>L[i][2]===d),r).slice(0,k));return o};
function splay(){const p=M.sl.p,[k,d,x]=p.g,m=M.sl.m,n=M.sg?.sal!==m;SL=true;SM=false;if(k!=='f'||D.u!==d)setDeck(k==='f'?UN.find(u=>u.id===d).d[0]:d);
  if(k==='g'){if(n)start(p.c,{id:'salon',n:p.n,e:p.e,c:un().c},{seed:p.s,style:x,lvl:p.l?1:0,reg:p.r,hide:p.h,tip:!!p.t,day:1,sal:m});else{M.game=M.sg;go({s:'play',spin:x<2})}}
  else if(k==='q'){if(n)M.sg={sal:m,k:x,w:p.w?1:0,q:p.q.map((c,i)=>x==='duel'?{t:c[0],o:c.slice(1,3),cat:c[3]}:{t:c[0],o:shuf(c,rng(p.s+i))}),a:[],t0:0};save();jnext()}
  else{if(n)M.sg={sal:m,jour:1,q:sfus(d,p.s),a:[]};save();const g=M.sg;if(g.n0===g.a.length&&g.t0){go({s:'fq',free:g});fclock()}else{V={s:'fus',free:g};fnext()}}
  spoll()}
function sdone(p){const g=M.sg;g.fin=p;SL=false;save();go({s:'sres'});spoll()}
async function slaunch(q){if(slaunch.b)return;slaunch.b=1;const p={s:Math.random()*36**5|0,...q,v:SVER};
  try{await api('salon_lancer',{c:M.sl.c,t:M.tel,m:S.m+1,p});sRun=0;if(V.s==='pick')SM=SM&&(V.cats=[],sKeep=null,V.s='gr',true);await spoll()}catch{toast('Salon injoignable','Vérifie ta connexion et réessaie')}slaunch.b=0}
/* avant de relancer : prévenir si quelqu'un joue encore */
const sgoing=()=>S.m?S.j.filter(j=>j.ici&&!j.moi&&!S.r.find(r=>r.i===j.i&&r.f)&&S.r.some(r=>r.i===j.i)):[];
function sask(g){if(!S)return toast('Connexion au salon…');const L=sgoing();if(!L.length)return slaunch(g);sask.g=g;sheet('La partie n’est pas finie',`<div class="set"><p>${L.map(j=>esc(j.n)).join(', ')} ${L.length>1?'jouent':'joue'} encore. Lancer la suite arrête la partie en cours.</p><button class="big" data-a="shut">Attendre</button><button class="big lite" data-a="sforce">Lancer quand même</button></div>`)}
const sava=i=>`<i class="bul" style="background:${uava(i-1)}">${esc((S.j.find(j=>j.i===i)?.n||'?').slice(0,1).toUpperCase())}</i>`;
const ssq=(r,g)=>{if(!Array.isArray(r.d))return'';const k=M.sl.p.g[0];return r.d.map((x,i)=>k==='g'?(g?SQ[rkCls(pts(g.cats[+x]??g.cats[0],g.runs[0].ct[i]))]:''):k==='q'?(x[1]>85?'🟩':x[1]?'🟨':'🟥'):fsq(+x[1])).join('')};
Object.assign(VIEW,{
cha(){theme(CHC);return`<div class="scr">${top('⚡ Challenge')}<div class="card jc"><i>📱📱📱</i><b>Tous en même temps</b><p>Chacun sur son téléphone, la même partie au même moment. À la fin, vous comparez vos réponses.</p></div>
  <div class="card"><div class="set"><b>Ton pseudo</b><input class="in" id="sp" maxlength="14" placeholder="Ton pseudo" aria-label="Ton pseudo" autocomplete="off" value="${esc(M.ps||'')}"></div></div>
  <button class="big" style="flex:none" data-a="snew">Créer un salon</button>
  <div class="card"><div class="set"><b>Un ami a déjà créé le salon ?</b><input class="in scode" id="sc" maxlength="4" placeholder="CODE" aria-label="Code du salon" autocapitalize="characters" autocomplete="off" autocorrect="off" spellcheck="false"><button class="big lite" data-a="sjoin">Rejoindre</button></div></div>
  <p class="lightnote" style="text-align:center">Il faut du réseau sur chaque téléphone. Le salon se ferme tout seul au bout de deux jours.</p></div>`},
sal(){theme(CHC);const l=M.sl;if(!l)return VIEW.cha();const J=S?.j||[],cur=l.p?.v===SVER&&(M.sg?.sal===l.m?M.sg.fin==null:!!S&&!(S.r.length&&S.r.every(r=>r.f)));
  const G=(a,c,e,n,t,x='')=>`<button class="gcard" ${x} data-a="${a}" style="background:${c}"><i>${e}</i><span><b>${n}</b>${t}</span></button>`;
  return`<div class="scr">${top('⚡ Challenge')}
  <div class="card scd"><div class="sct"><div><small>Code du salon</small><b>${l.c}</b></div><button class="big lite" data-a="sinv">Inviter</button></div>
  <div class="spl">${J.map(j=>`<div class="${j.ici?'':'off'}">${sava(j.i)}<span>${esc(j.n)}${j.moi?' (toi)':''}<small>${j.v!==SVER&&!j.moi?'version différente':!j.ici?'absent':fnum(j.tot)+' points'}</small></span></div>`).join('')||'<p class="note">Connexion au salon…</p>'}</div>${J.length===1?'<small>Sur les autres téléphones : Challenge, puis le code.</small>':''}${J.some(j=>j.v!==SVER&&j.ici&&!j.moi)?'<small>Fermez et rouvrez l’appli sur chaque téléphone pour avoir tous la même version.</small>':''}${sOff?'<small>Salon injoignable pour l’instant, je réessaie.</small>':''}</div>
  ${cur?`<button class="big" style="flex:none" data-a="sres1">${M.sg?'Reprendre ma partie':'Rejoindre la partie en cours'}</button>`:l.m&&l.p?'<button class="big sec" style="flex:none" data-a="sres">Résultats de la dernière partie</button>':''}
  <div class="lbl">Choisis un jeu pour tout le salon</div>
  <div class="hgm">${G('shas','linear-gradient(135deg,#ffc53d,#f09a1a);color:#2d1c05','🎲','Surprise','Un jeu tiré au sort, lancé tout de suite')}
  ${UN.map((u,i)=>G('sgu',`linear-gradient(135deg,${u.c[0]},${u.c[1]})`,u.e,u.n,'Grilles, catégories au choix et quiz',`data-u="${u.id}"`)).join('')}
  ${G('sfu','linear-gradient(135deg,#24439c,#0b0a2e)','🚀','La fusée','Trouve la bonne réponse la plus rare')}</div>
  <button class="more" style="color:#fff;margin:0" data-a="sout">Quitter le salon</button></div>`},
sgo(){theme(CHC);const p=M.sl.p,I=sinf(p);return`<div class="pass"><p>${I.e} ${esc(I.n)}, ${esc(I.s)}</p><h2 id="sn" class="sn"></h2><p>${I.t}.</p><p>${(S?.j||[]).filter(j=>j.ici).map(j=>esc(j.n)).join(', ')}</p></div>`},
sres(){theme(CHC);const l=M.sl;if(!l?.p||!S)return VIEW.sal();const p=l.p,g=M.sg?.sal===l.m?M.sg:null,I=sinf(p),N=snb(p),R=S.j.map(j=>({...j,r:S.r.find(r=>r.i===j.i)})).filter(j=>j.r||j.ici).map(j=>j.moi&&g?.fin!=null&&!j.r?.f?{...j,r:{i:j.i,k:N,s:g.fin,f:true,d:sdet(g)}}:j).sort((a,b)=>(b.r?.f?1:0)-(a.r?.f?1:0)||(b.r?.f?b.r.s-a.r.s:(b.r?.k||0)-(a.r?.k||0))||a.i-b.i),F=R.filter(j=>j.r?.f),W=R.filter(j=>!j.r?.f&&j.ici),pos=j=>F.findIndex(x=>x.r.s===j.r.s),all=F.length&&!W.length,win=F.filter(j=>j.r.s===F[0].r.s);
  if(p.g[0]!=='f')setDeck(p.g[1]);
  const T=S.j.slice().sort((a,b)=>b.tot-a.tot);
  return`<div class="scr">${top('Résultats','sal')}<p class="lightnote" style="text-align:center">${I.e} ${esc(I.n)}, ${esc(I.s)}</p>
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
const senter=async(f,c,p)=>{const r=await api(f,{c,t:smin(),n:p,v:SVER});if(!r)return false;M.ps=p;M.sl={c,m:0,p:null};M.sg=null;S=null;save();go({s:'sal'});try{sWake=await navigator.wakeLock?.request('screen')}catch{}spoll();return true};
Object.assign(ACT,{
cha(){if(M.sl){go({s:'sal'});return spoll()}go({s:'cha'})},
async snew(){const p=$('#sp').value.trim(),b=$('[data-a=snew]');let er;if(!p)return $('#sp').focus(),toast('Choisis un pseudo');b.disabled=true;
  for(let k=0;k<4;k++)try{await senter('salon_creer',alea(4,LET),p);return}catch(x){if(x.code==='23505')continue;er=x;break}b.disabled=false;soops(er)},
async sjoin(){const p=$('#sp').value.trim(),c=$('#sc').value.toUpperCase().replace(/[^A-Z]/g,''),b=$('[data-a=sjoin]');if(!p)return $('#sp').focus(),toast('Choisis un pseudo');if(c.length!==4)return toast('Le code a 4 lettres');b.disabled=true;
  try{if(await senter('salon_entrer',c,p))return;toast('Aucun salon avec ce code')}catch(x){soops(x)}b.disabled=false},
sal(){SL=SM=false;go({s:'sal'});spoll()},sres(){if(M.sg&&M.sg.sal===M.sl.m)SL=false;go({s:'sres'});spoll()},sres1(){splay()},squit(){clearInterval(fclock.t);clearInterval(jclock.t);SL=false;go({s:'sal'});spoll();toast('Partie en pause','Les autres continuent')},
sgu(d){SM=true;ACT.gu(d)},sfu(){SM=true;go({s:'fus'})},sfl(){sask({g:['f',D.u]})},
shas(){if(S)sask(mkS(JL[Math.random()*JL.length|0]))},sagain(){if(S)sask(mkA(M.sl.p))},sforce(){$('.sheet').remove();slaunch(sask.g)},
smine(){const g=M.sg;if(g.runs){M.game=g;go({s:'end',p:0,perf:false})}else{setDeck(UN.find(u=>u.id===M.sl.p.g[1]).d[0]);go({s:'fend',free:g})}},
sinv(){send(`Rejoins mon salon sur Planète huit !\nCode : ${M.sl.c}\nDans l’appli : Challenge, puis le code.\n${SITE}`)},
sout(){sheet('Quitter le salon ?',`<div class="set"><p>Tu pourras revenir avec le code ${M.sl.c}, tes points restent.</p><button class="big" data-a="shut">Rester</button><button class="big lite" data-a="soutok">Quitter</button></div>`)},soutok(){M.sl=M.sg=S=sKeep=null;SL=SM=false;try{sWake?.release()}catch{}save();$('.sheet').remove();go({s:'home'})}
});
document.addEventListener('visibilitychange',()=>{if(!document.hidden)spoll()});addEventListener('online',()=>spoll());
app.addEventListener('keydown',e=>{if(e.key==='Enter'&&e.target.id==='sc')ACT.sjoin()});
