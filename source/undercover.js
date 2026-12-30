/* ---------- Undercover : un seul téléphone, on se le passe ---------- */
const UW=@@MOTS;/* [thème, emoji, 'mot/mot,…'] */
const UL=[];UW.forEach((t,k)=>t[2].split(', ').forEach(p=>UL.push([k,...p.split('/')])));
const UCC=['#b3263f','#3c0b22'],UR={c:['🙂','Civil','Civils'],u:['🕵️','Imposteur','Imposteurs'],w:['👻','Mr. White','Mr. White']};
M.uc={pl:['','','',''],au:1,u:1,w:0,tours:1,timer:1,vote:0,know:0,off:[],...M.uc};M.us=M.us||{};M.uu=M.uu||[];
const UT=[60,120,180,0],urec=n=>n<5?[1,0]:n<7?[1,1]:n<9?[2,1]:n<12?[3,1]:n<15?[3,2]:[4,2];
/* il faut au moins deux civils et un intrus */
const ufix=()=>{const c=M.uc,n=c.pl.length;if(c.au)[c.u,c.w]=urec(n);while(c.u+c.w>n-2){if(c.u>c.w)c.u--;else c.w--}if(c.u+c.w<1)c.u=1};
const ups=()=>UL.map((_,i)=>i).filter(i=>!M.uc.off.includes(UW[UL[i][0]][0])),ual=g=>g.pl.map((_,i)=>i).filter(i=>!g.pl[i].x);
const upl=(n,r)=>n+' '+(r==='w'?'Mr. White':(n>1?UR[r][2]:UR[r][1]).toLowerCase());
function unew(){const c=M.uc,seen={};c.pl=c.pl.map(s=>s.trim());ufix();
  const N=c.pl.map((s,i)=>{let n=s||'Joueur '+(i+1);while(seen[n.toLowerCase()])n+=' bis';seen[n.toLowerCase()]=1;return n});
  let L=ups().filter(i=>!M.uu.includes(i));if(!L.length){const a=new Set(ups());M.uu=M.uu.filter(i=>!a.has(i));L=[...a]}
  const id=L[Math.random()*L.length|0];M.uu.push(id);const w=shuf(UL[id].slice(1),Math.random),R=shuf(N.map((_,i)=>i<c.u?'u':i<c.u+c.w?'w':'c'),Math.random);
  M.ug={ph:'pass',i:0,w,th:UL[id][0],pl:N.map((n,i)=>({n,r:R[i]})),man:0,tours:c.tours,timer:c.timer,vote:c.vote,know:c.know};save();go({s:'upass'})}
/* ordre de parole : le tour de table, en partant de quelqu'un au hasard, jamais Mr. White */
function uman(){const g=M.ug,A=ual(g),ok=A.filter(i=>g.pl[i].r!=='w'),s=A.indexOf(ok[Math.random()*ok.length|0]);g.man++;g.ord=A.slice(s).concat(A.slice(0,s));g.sp=0;g.ph='turn';g.v=g.out=g.tie=null;save();go({s:'uturn'})}
const uview=()=>({pass:'upass',turn:'uturn',talk:'utalk',vote:'uvote',out:'uout',end:'uend'})[M.ug.ph];
function uwin(){const g=M.ug,A=ual(g),n=r=>A.filter(i=>g.pl[i].r===r).length;return g.gs===true?'w':!n('u')&&!n('w')?'c':n('c')<2?'i':null}
function unext(){const g=M.ug,w=uwin();if(!w)return uman();g.ph='end';g.win=w;
  if(!g.pt){g.pt=1;g.pl.forEach(p=>{p.p=w==='c'?(p.r==='c'?2:0):w==='w'?(p.r==='w'&&p.gs?6:0):p.r==='u'?10:p.r==='w'&&!p.x?6:0;M.us[p.n]=(M.us[p.n]||0)+p.p})}save();go({s:'uend'})}
const uclean=s=>norm(s).replace(/[’'.-]/g,' ').replace(/\s+/g,' ').replace(/^(le|la|les|l|un|une|des|du|de) /,'').trim().replace(/(s|x)\b/g,'');
const udist=(a,b)=>{let p=Array.from({length:b.length+1},(_,i)=>i);for(let i=1;i<=a.length;i++){const q=[i];for(let j=1;j<=b.length;j++)q[j]=Math.min(p[j]+1,q[j-1]+1,p[j-1]+(a[i-1]!==b[j-1]));p=q}return p[b.length]};
const uok=(a,b)=>{a=uclean(a);b=uclean(b);return!!a&&udist(a,b)<=(b.length>8?2:b.length>4?1:0)};
function uvres(){const g=M.ug,C={};Object.values(g.v).forEach(t=>C[t]=(C[t]||0)+1);const m=Math.max(...Object.values(C)),T=Object.keys(C).filter(k=>C[k]===m).map(Number);g.cnt=C;
  if(T.length===1)return uelim(T[0]);if(!g.tie){g.tie=T;g.v={};save();return go({s:'uvote',eq:1})}uelim(null)}
function uelim(i){const g=M.ug;g.ph='out';g.out=i;g.gs=null;if(i!=null)g.pl[i].x=1;save();go({s:'uout'})}
const useg=(k,o)=>`<div class="seg">${o.map((t,i)=>`<button data-a="uset" data-k="${k}" data-v="${i}" aria-pressed="${+M.uc[k]===i}">${t}</button>`).join('')}</div>`;
const uhud=(b,s)=>`<div class="hud">${ic('close','uquit','Quitter')}<div class="tot"><b class="ut">${b}</b><small>${s}</small></div><div style="width:44px"></div></div>`;
const uava=i=>['#e0496b','#2f7de1','#12956a','#d9730d','#7a4ad6','#0b8ca0','#b8408f','#6b7d1e'][i%8],ubul=i=>`<i class="bul" style="background:${uava(i)}">${esc(M.ug.pl[i].n.slice(0,1).toUpperCase())}</i>`;
Object.assign(VIEW,{
uc(){theme(UCC);ufix();const c=M.uc,n=c.pl.length,g=M.ug,P=ups().length,st=(r,t)=>`<div class="step"><i>${UR[r][0]}</i><span><b>${t}</b><small>${r==='u'?'Un mot proche des autres':'Aucun mot, il doit deviner'}</small></span><button data-a="ustep" data-r="${r}" data-v="-1" aria-label="Moins : ${t}" ${c[r]<1||c.u+c.w<2?'disabled':''}>−</button><em>${c[r]}</em><button data-a="ustep" data-r="${r}" data-v="1" aria-label="Plus : ${t}" ${c.u+c.w>=n-2?'disabled':''}>+</button></div>`;
  return`<div class="scr">${top('🕵️ Undercover','home',ic('help','urules','Règles'))}
  ${g&&g.ph!=='end'?`<button class="big" style="flex:none" data-a="ures">Reprendre la partie en cours</button>`:''}
  <div class="card"><div class="set"><b>Joueurs (${n})</b><small>Dans l’ordre autour de la table.</small><div class="upl">${c.pl.map((s,i)=>`<div class="row"><i class="bul" style="background:${uava(i)}">${i+1}</i><input class="in" data-un="${i}" value="${esc(s)}" maxlength="14" placeholder="Joueur ${i+1}" aria-label="Pseudo du joueur ${i+1}" autocomplete="off" autocorrect="off" spellcheck="false" enterkeyhint="next">${n>3?`<button class="ic lite" data-a="udel" data-i="${i}" aria-label="Retirer"><svg viewBox="0 0 24 24"><path d="${P_.close}"/></svg></button>`:''}</div>`).join('')}</div>${n<20?'<button class="big lite" data-a="uadd">+ Ajouter un joueur</button>':''}</div></div>
  <div class="card">${st('u',c.u>1?'Imposteurs':'Imposteur')}${st('w','Mr. White')}<p class="note" style="margin-top:8px">${n-c.u-c.w} civils ont le même mot.${c.au?' Répartition conseillée pour '+n+' joueurs.':` <button class="ulk" data-a="uauto">Remettre le conseil</button>`}</p></div>
  <div class="card quick"><div class="set"><b>Mots donnés avant le débat</b>${useg('tours',['1 tour','2 tours'])}</div><div class="set"><b>Minuteur du débat</b>${useg('timer',['1 min','2 min','3 min','Sans'])}</div>
  <div class="set"><b>Vote</b>${useg('vote',['À main levée','Secret'])}<small>${c.vote?'Le téléphone passe, chacun vote en cachette.':'Vous votez ensemble, puis vous touchez le nom.'}</small></div><div class="set"><b>L’imposteur sait qu’il l’est</b>${useg('know',['Non','Oui'])}</div></div>
  <button class="mode" style="flex:none" data-a="uth"><i style="background:${UCC[0]}">🗂️</i><span><b>Thèmes</b><small>${c.off.length?UW.length-c.off.length+' thèmes sur '+UW.length:'Tous les thèmes'}, ${fnum(P)} paires de mots</small></span></button></div>
  <div class="foot"><button class="big" data-a="ustart">Distribuer les mots</button></div>`},
/* un joueur découvre son mot : le cache se soulève, puis se referme avant de passer le téléphone */
upass(){theme(UCC);const g=M.ug,i=V.re??g.i,p=g.pl[i],nx=V.re==null&&g.pl[i+1];return`<div class="play">${V.re!=null?`<div class="hud">${ic('back','ures','Retour')}<div class="tot"><b class="ut">Revoir son mot</b></div><div style="width:44px"></div></div>`:uhud('Distribution',`joueur ${i+1} sur ${g.pl.length}`)}
  <div class="peek"><div class="pword" id="pw"></div><div class="cover" id="cv" style="background:linear-gradient(160deg,${uava(i)},#1d0a20)"><p>${V.sn?'C’est vu,':'Passe le téléphone à'}</p><h2>${esc(p.n)}</h2><div class="cvup"><svg viewBox="0 0 24 24"><path d="M6 14l6-6 6 6M6 20l6-6 6 6"/></svg>${V.sn?'Glisse encore pour revoir':'Glisse vers le haut pour voir ton mot'}</div><button class="cvb" data-a="upeek">${V.sn?'Revoir':'Ou touche ici'}</button><span class="cvd">Glisse vers le bas pour cacher</span></div></div>
  <button class="big" style="flex:none" data-a="upnext" ${V.sn?'':'disabled'}>${!V.sn?'Regarde ton mot d’abord':V.re!=null?'Revenir au jeu':nx?'Passer à '+esc(nx.n):'Tout le monde a vu, on joue'}</button></div>`},
uturn(){theme(UCC);const g=M.ug,n=g.ord.length,t=Math.floor(g.sp/n),k=g.sp%n,i=g.ord[k],last=g.sp+1>=n*g.tours;return`<div class="play">${uhud('Manche '+g.man,g.tours>1?`tour de mots ${t+1} sur ${g.tours}`:'chacun donne un mot')}
  <div class="board usc"><div class="uwho">${ubul(i)}<small>C’est à</small><b>${esc(g.pl[i].n)}</b><p>Donne un seul mot en rapport avec le tien, sans te trahir.</p></div>
  <div class="uord">${g.ord.map((j,x)=>`<div class="${x<k?'done':x===k?'on':''}"><em>${x<k?'✓':x+1}</em>${esc(g.pl[j].n)}</div>`).join('')}</div></div>
  <button class="big" style="flex:none" data-a="usay">${last?'Lancer le débat':'Au suivant : '+esc(g.pl[g.ord[(k+1)%n]].n)}</button><button class="big sec" style="flex:none" data-a="urev">Revoir un mot</button></div>`},
utalk(){theme(UCC);const g=M.ug,T=UT[g.timer];return`<div class="play">${uhud('Débat','qui n’a pas le même mot ?')}
  <div class="board usc uta">${T?`<div class="ucl"><svg viewBox="0 0 200 200"><circle cx="100" cy="100" r="88"/><circle id="uar" cx="100" cy="100" r="88" pathLength="100" stroke-dasharray="100 100" transform="rotate(-90 100 100)"/></svg><b id="uti"></b></div><div class="two" style="width:100%"><button class="big lite" data-a="upause">${g.tp!=null?'Reprendre':'Pause'}</button><button class="big lite" data-a="uplus">+ 30 s</button></div>`:'<div class="uwho"><i style="font-size:70px;font-style:normal">💬</i><b>Débattez !</b><p>Prenez votre temps, puis passez au vote.</p></div>'}
  <p class="note" style="text-align:center">Encore en jeu : ${ual(g).map(i=>esc(g.pl[i].n)).join(', ')}</p></div>
  <button class="big" style="flex:none" data-a="uvgo">Passer au vote</button><button class="big sec" style="flex:none" data-a="urev">Revoir un mot</button></div>`},
uvote(){theme(UCC);const g=M.ug,A=ual(g),L=g.tie||A;if(g.vote){const i=A.find(i=>g.v[i]==null);if(V.vi!==i)return`<div class="pass"><p>${g.tie?`Égalité entre ${L.map(j=>esc(g.pl[j].n)).join(' et ')}. On revote.<br><br>`:''}Passe le téléphone à</p><h2>${esc(g.pl[i].n)}</h2><p>Vote secret, personne ne regarde.</p><button class="big" style="flex:none;width:220px" data-a="uvi" data-i="${i}">Je vote</button></div>`;
    return`<div class="play">${uhud('Vote',esc(g.pl[i].n)+', qui veux-tu éliminer ?')}<div class="board usc"><div class="uvl">${L.filter(j=>j!==i).map(j=>`<button data-a="uvt" data-i="${j}">${ubul(j)}<b>${esc(g.pl[j].n)}</b></button>`).join('')}</div></div></div>`}
  return`<div class="play">${uhud('Vote','qui est éliminé ?')}<div class="board usc"><div class="uvl">${L.map(j=>`<button data-a="uvs" data-i="${j}" aria-pressed="${V.sel===j}">${ubul(j)}<b>${esc(g.pl[j].n)}</b></button>`).join('')}</div></div>
  <button class="big" style="flex:none" data-a="uvok" ${V.sel==null?'disabled':''}>${V.sel==null?'Touche un nom':'Éliminer '+esc(g.pl[V.sel].n)}</button><button class="big sec" style="flex:none" data-a="uvno">Égalité, personne ne sort</button></div>`},
uout(){theme(UCC);const g=M.ug,p=g.out!=null?g.pl[g.out]:null,A=ual(g),n=r=>A.filter(i=>g.pl[i].r===r).length,T=g.vote&&g.cnt?`<p class="note" style="text-align:center">${Object.entries(g.cnt).sort((a,b)=>b[1]-a[1]).map(([i,c])=>esc(g.pl[i].n)+' '+c).join(' · ')} voix</p>`:'',w=p?.r==='w';
  return`<div class="play">${uhud('Manche '+g.man,'résultat du vote')}<div class="board usc uta">${p?`<div class="uwho pop"><i class="uro">${UR[p.r][0]}</i><small>${esc(p.n)} était</small><b>${UR[p.r][1]}</b></div>`:'<div class="uwho"><i class="uro">⚖️</i><b>Personne ne sort</b><p>Les voix sont à égalité.</p></div>'}${T}
  ${w&&g.gs==null?`<div class="set" style="width:100%"><b style="text-align:center">Dernière chance : quel est le mot des civils ?</b><input class="in" id="ug" maxlength="40" autocomplete="off" autocorrect="off" spellcheck="false" placeholder="Le mot des civils" aria-label="Le mot des civils" enterkeyhint="done"><button class="big lite" data-a="uguess">Valider</button></div>`:w&&g.gs===false?`<div class="set" style="width:100%"><b style="text-align:center">« ${esc(g.gt)} » n’est pas le mot.</b><button class="big lite" data-a="uacc">C’est presque ça, on l’accepte</button></div>`:''}
  ${uwin()||w&&g.gs==null?'':`<p class="note" style="text-align:center">Il reste ${[n('u')?upl(n('u'),'u'):'',n('w')?upl(n('w'),'w'):''].filter(Boolean).join(' et ')} parmi ${A.length} joueurs.</p>`}</div>
  ${w&&g.gs==null?'':`<button class="big" style="flex:none" data-a="ucont">${uwin()?'Voir le résultat':'Manche suivante'}</button>`}</div>`},
uend(){theme(UCC);const g=M.ug,W=g.win,T=g.pl.map(p=>[p.n,M.us[p.n]||0]).sort((a,b)=>b[1]-a[1]),mr=g.pl.find(p=>p.gs);return`<div class="scr">${top('Fin de partie','uc')}
  <div class="card jc"><i>${W==='c'?'🎉':W==='w'?'👻':'🕵️'}</i><b>${W==='c'?'Les civils gagnent':W==='w'?esc(mr.n)+' gagne':'Les intrus gagnent'}</b><p>${W==='c'?'Tous les intrus ont été démasqués.':W==='w'?'Mr. White a deviné le mot des civils.':'Il ne reste plus assez de civils pour les arrêter.'}</p></div>
  <div class="two umo"><div class="card"><small>Mot des civils</small><b>${esc(g.w[0])}</b></div><div class="card"><small>Mot de l’imposteur</small><b>${esc(g.w[1])}</b></div></div>
  <div class="card res" style="padding-block:4px">${g.pl.map((p,i)=>`<div class="li"><i class="f">${UR[p.r][0]}</i><span>${esc(p.n)}<small>${UR[p.r][1]}${p.x?', éliminé':''}</small></span><b style="font-size:19px;color:${p.p?'var(--c)':'var(--mut)'}">+${p.p}</b></div>`).join('')}</div>
  <div class="lbl">Score de la soirée</div><div class="card res" style="padding-block:4px">${T.map(x=>`<div class="li"><b class="n" style="text-align:left">${T.findIndex(y=>y[1]===x[1])+1}</b><span>${esc(x[0])}</span><b style="font-size:20px">${x[1]}</b></div>`).join('')}<button data-a="uzero" style="justify-content:center;font-weight:700;color:var(--c)">Remettre les scores à zéro</button></div></div>
  <div class="foot"><button class="big sec" data-a="uc">Réglages</button><button class="big" data-a="ustart">Rejouer</button></div>`}
});
/* minuteur : fondé sur l'heure de fin, il reste juste même si l'écran s'éteint */
const uleft=()=>{const g=M.ug;return g.tp!=null?g.tp:Math.max(0,(g.t1-Date.now())/1000)};
let uac=null;const ubip=()=>{try{navigator.vibrate?.([300,120,300]);if(uac)for(const d of[0,.3,.6]){const o=uac.createOscillator(),v=uac.createGain();o.frequency.value=880;v.gain.value=.25;o.connect(v).connect(uac.destination);o.start(uac.currentTime+d);o.stop(uac.currentTime+d+.18)}}catch{}};
function utick(){clearInterval(utick.t);const f=()=>{const g=M.ug,e=$('#uti');if(V.s!=='utalk'||!g||!e)return clearInterval(utick.t);const s=uleft(),n=Math.ceil(s);e.textContent=Math.floor(n/60)+':'+String(n%60).padStart(2,'0');$('#uar').setAttribute('stroke-dasharray',s/Math.max(g.tm,s)*100+' 100');e.classList.toggle('hot2',n<=10);if(s<=0&&!g.tz){g.tz=1;save();ubip();toast('Temps écoulé','Passez au vote')}};f();utick.t=setInterval(f,250)}
/* le cache : le mot n'est écrit dans la page que pendant que le cache est levé */
const uword=()=>{const g=M.ug,p=g.pl[V.re??g.i];return p.r==='w'?`<small>Tu es</small><b>Mr. White</b><p>Tu n’as pas de mot. Écoute les autres, fais semblant et devine le leur.</p>`:`<small>${g.know&&p.r==='u'?'Tu es l’imposteur. Ton mot':'Ton mot'}</small><b>${esc(p.r==='u'?g.w[1]:g.w[0])}</b><p>${g.know?(p.r==='u'?'Les autres ont un mot proche. Fonds-toi dans la masse.':'Tu es civil. Trouve qui n’a pas ce mot.'):'Retiens-le. Tu ne sais pas si les autres ont le même.'}</p>`};
const ucov=(o)=>{const c=$('#cv');if(!c)return;c.classList.toggle('up',o);c.style.transform='';if(o){$('#pw').innerHTML=uword()+'<button class="big lite" data-a="uhide">Cacher mon mot</button>';V.op=1}else{if(V.op){V.op=0;V.sn=1;setTimeout(()=>{if(V.s==='upass'&&!V.op)draw()},260)}setTimeout(()=>{if(!V.op&&$('#pw'))$('#pw').innerHTML=''},240)}};
{let y0=null,dy=0;app.addEventListener('pointerdown',e=>{const c=e.target.closest('#cv');if(!c||e.target.closest('.cvb'))return;y0=e.clientY;dy=0;try{c.setPointerCapture(e.pointerId)}catch{}c.classList.add('drag');if(!V.op)$('#pw').innerHTML=uword()});
app.addEventListener('pointermove',e=>{if(y0==null)return;const c=$('#cv');dy=e.clientY-y0;const h=c.offsetHeight,b=V.op?-h*.86:0;c.style.transform=`translateY(${Math.min(0,Math.max(-h*.86,b+dy))}px)`});
const up=()=>{if(y0==null)return;y0=null;const c=$('#cv');if(!c)return;c.classList.remove('drag');if(V.op)ucov(!(dy>40));else ucov(dy<-70)};app.addEventListener('pointerup',up);app.addEventListener('pointercancel',up)}
document.addEventListener('visibilitychange',()=>{if(document.hidden&&V.s==='upass'&&V.op)ucov(false)});
Object.assign(ACT,{
uc(){go({s:'uc'})},ures(){const g=M.ug;go({s:uview()});if(g.ph==='talk')utick()},uquit(){go({s:'uc'});toast('Partie gardée','Tu peux la reprendre')},
uset(d){M.uc[d.k]=+d.v;uredraw()},ustep(d){const c=M.uc;c.au=0;c[d.r]=Math.max(0,c[d.r]+ +d.v);ufix();uredraw()},uauto(){M.uc.au=1;uredraw()},
uadd(){if(M.uc.pl.length>19)return;M.uc.pl.push('');uredraw();const l=document.querySelectorAll('[data-un]');l[l.length-1].focus()},udel(d){M.uc.pl.splice(d.i,1);uredraw()},
uth(){sheet('Thèmes',`<div id="ut">${uthl()}</div>`)},utg(d){const o=M.uc.off,n=UW[d.i][0],k=o.indexOf(n);if(k<0){if(o.length>UW.length-2)return toast('Garde au moins un thème');o.push(n)}else o.splice(k,1);save();$('#ut').innerHTML=uthl()},
uall(d){M.uc.off=d.v==='1'?[]:UW.slice(1).map(t=>t[0]);save();$('#ut').innerHTML=uthl()},
ustart(){unew()},upeek(){ucov(true)},uhide(){ucov(false)},
upnext(){const g=M.ug;if(!V.sn)return;if(V.re!=null)return ACT.ures();if(g.i+1<g.pl.length){g.i++;save();go({s:'upass'})}else uman()},
usay(){const g=M.ug;g.sp++;if(g.sp<g.ord.length*g.tours){save();return draw()}try{uac=uac||new(window.AudioContext||window.webkitAudioContext)();uac.resume?.()}catch{}g.ph='talk';g.tm=UT[g.timer];g.t1=Date.now()+g.tm*1e3;g.tp=null;g.tz=0;save();go({s:'utalk'});utick()},
upause(){const g=M.ug;if(g.tp!=null){g.t1=Date.now()+g.tp*1e3;g.tp=null}else g.tp=uleft();save();draw();utick()},
uplus(){const g=M.ug,s=uleft()+30;g.tz=0;if(g.tp!=null)g.tp=s;else g.t1=Date.now()+s*1e3;g.tm=Math.max(g.tm,s);save();utick()},
urev(){const g=M.ug;sheet('Qui veut revoir son mot ?',`<div class="uvl">${ual(g).map(i=>`<button data-a="urv" data-i="${i}">${ubul(i)}<b>${esc(g.pl[i].n)}</b></button>`).join('')}</div>`)},urv(d){go({s:'upass',re:+d.i})},
uvgo(){const g=M.ug;g.ph='vote';g.v={};g.tie=null;g.cnt=null;save();go({s:'uvote'})},uvi(d){go({s:'uvote',vi:+d.i})},uvt(d){const g=M.ug;g.v[V.vi]=+d.i;save();if(ual(g).every(i=>g.v[i]!=null))uvres();else go({s:'uvote'})},
uvs(d){V.sel=+d.i;draw()},uvok(){if(V.sel!=null)uelim(V.sel)},uvno(){uelim(null)},
uguess(){const g=M.ug,t=$('#ug').value.trim();if(!t)return $('#ug').focus();document.activeElement?.blur();g.gt=t;g.gs=uok(t,g.w[0]);if(g.gs){g.pl[g.out].gs=1;save();return unext()}save();draw()},uacc(){const g=M.ug;g.gs=true;g.pl[g.out].gs=1;save();unext()},ucont(){unext()},
uzero(){M.us={};save();draw()},
urules(){sheet('Undercover',`<div class="set"><p>Les <b>civils</b> ont tous le même mot. L’<b>imposteur</b> a un mot proche. <b>Mr. White</b> n’a rien.</p><p>1. Chacun découvre son mot en cachette.<br>2. À tour de rôle, on donne un mot en rapport avec le sien.<br>3. On débat, puis on vote pour éliminer quelqu’un.<br>4. On recommence jusqu’à ce qu’un camp gagne.</p><p><b>Civils</b> : ils gagnent s’ils éliminent tous les intrus (2 points chacun).<br><b>Imposteurs</b> : ils gagnent s’il ne reste qu’un civil (10 points).<br><b>Mr. White</b> : s’il survit avec les imposteurs, ou s’il devine le mot quand il est éliminé (6 points).</p></div>`)}
});
const P_=P;const uredraw=()=>{save();const y=$('.scr').scrollTop;draw();$('.scr').scrollTop=y};
const uthl=()=>`<p class="note" style="margin:0 0 10px">${fnum(ups().length)} paires de mots. Celles déjà jouées ne reviennent qu’une fois toutes vues.</p><div class="two" style="margin-bottom:10px"><button class="big lite" data-a="uall" data-v="1">Tout</button><button class="big lite" data-a="uall" data-v="0">Un seul</button></div><div class="uthm">${UW.map((t,i)=>`<button data-a="utg" data-i="${i}" aria-pressed="${!M.uc.off.includes(t[0])}"><i>${t[1]}</i><span>${t[0]}<small>${t[2].split(', ').length} paires</small></span></button>`).join('')}</div>`;
app.addEventListener('input',e=>{const n=e.target.dataset.un;if(n!=null){M.uc.pl[n]=e.target.value;save()}});
app.addEventListener('keydown',e=>{if(e.key!=='Enter')return;if(e.target.id==='ug')return ACT.uguess();const n=e.target.dataset.un;if(n==null)return;const x=document.querySelector(`[data-un="${+n+1}"]`);x?x.focus():ACT.uadd()});
