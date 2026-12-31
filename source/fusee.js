/* ---------- défi fusée : une question, on cherche la bonne réponse la plus rare ---------- */
const FQ=7,FT=30,FMAX=FQ*1000,FC=['#24439c','#0b0a2e'];
const FST=[[0,'Au sol','🌍'],[400,'Dans les nuages','☁️'],[1100,'Au-dessus des avions','✈️'],[1900,'Dans la stratosphère','🎈'],[2700,'Dans l’espace','✨'],[3500,'À la station spatiale','🛰️'],[4400,'Parmi les satellites','📡'],[5300,'En route vers la Lune','☄️'],[6100,'En orbite lunaire','🌘'],[6700,'Sur la Lune','🌕']];
const fst=p=>FST.filter(s=>p>=s[0]).pop(),FU=u=>window.FUS?.[u],fver=u=>{const F=FU(u);return F?F.n.length+'-'+F.q.length:''};
const fpts=(q,i)=>{const k=q[3].indexOf(i);return k<0?0:Math.round(10+90*k/(q[3].length-1))*10};
const fnum=n=>n.toLocaleString('fr-FR');
/* sept questions du jour, les mêmes pour tous, sans répétition avant d'avoir épuisé la liste */
function fday(u,t){const Q=FU(u).q,n=Math.floor(Date.UTC(t/10000|0,(t/100|0)%100-1,t%100)/864e5),out=[],s={geo:11,an:23,sp:37}[u];
  for(const[d,k]of[[1,2],[2,3],[3,2]]){const L=Q.map((_,i)=>i).filter(i=>Q[i][2]===d);let p=n*k;for(let j=0;j<k;p++){const q=shuf(L,rng(s*1000+d*100+Math.floor(p/L.length)))[p%L.length];if(!out.includes(q)){out.push(q);j++}}}return out}
const frnd=u=>{const Q=FU(u).q,t=new Set(fday(u,today())),out=[];for(const[d,k]of[[1,2],[2,3],[3,2]])out.push(...shuf(Q.map((_,i)=>i).filter(i=>Q[i][2]===d&&!t.has(i)),Math.random).slice(0,k));return out};
const fg=()=>V.free||M.fus[D.u],ftot=g=>g.a.reduce((s,a)=>s+a.p,0),fkey=(u,t)=>u+t;
const fstreak=()=>{const d=new Date();let n=0;const k=()=>M.fd[fkey(D.u,dnum(d))];if(k()==null)d.setDate(d.getDate()-1);while(k()!=null){n++;d.setDate(d.getDate()-1)}return n};
const ROCK=`<svg viewBox="0 0 80 132" class="rk8" aria-hidden="true"><path class="fl2" d="M27 96c0 14 6 24 13 34 7-10 13-20 13-34z" fill="#ff9f45"/><path class="fl1" d="M33 96c0 9 3 15 7 21 4-6 7-12 7-21z" fill="#ffe27a"/><path d="M22 62L6 84c-2 3-2 14 0 18l18-12zM58 62l16 22c2 3 2 14 0 18L56 90z" fill="#e0405a"/><path d="M40 2c15 14 21 32 21 52 0 16-4 30-9 42H28c-5-12-9-26-9-42C19 34 25 16 40 2z" fill="#fff"/><path d="M40 2c15 14 21 32 21 52 0 16-4 30-9 42H40z" fill="#dcd6ee"/><path d="M40 2c7 6.500 12 14 15.500 22h-31C28 16 33 8.500 40 2z" fill="#e0405a"/><circle cx="40" cy="48" r="11" fill="#ffc53d"/><circle cx="40" cy="48" r="7.500" fill="#2a6fd6"/><path d="M28 96h24l3 6H25z" fill="#5b5078"/></svg>`;
/* le ciel : 0,5 px par point, la fusée reste à l'écran et le décor descend */
const FK=.5,sky=(p,cls='')=>`<div class="sky ${cls}"><div class="world" style="transform:translateY(${p*FK}px)">${Array.from({length:70},(_,i)=>{const r=rng(i*77+5);return`<i class="star" style="left:${r()*100|0}%;bottom:${1250+r()*2900|0}px;opacity:${(.4+r()*.6).toFixed(1)};scale:${(.6+r()*1.2).toFixed(1)}"></i>`}).join('')}
  ${FST.slice(1).map(([a,n,e],i)=>`<div class="ms" style="bottom:${a*FK+150}px;${i%2?'right:20px;text-align:right':'left:20px'}"><u style="${a>=6700?'font-size:92px':''}">${e}</u><small>${n}</small></div>`).join('')}<div class="ground"></div></div><div class="rocket">${ROCK}</div></div>`;
const fclock=()=>{clearInterval(fclock.t);if(V.s!=='fq')return;const g=fg(),end=g.t0+FT*1000,f=()=>{const b=$('#fb');if(V.s!=='fq'||!b)return clearInterval(fclock.t);const l=Math.max(0,end-Date.now());b.style.width=l/FT/10+'%';b.classList.toggle('hot',l<8000);$('#fs').textContent=Math.ceil(l/1000);if(!l){clearInterval(fclock.t);fans(null)}};fclock.t=setInterval(f,200);f()};
function fnext(){const g=fg();if(g.a.length>=FQ){if(g.sal)return sdone(Math.round(ftot(g)/FQ));if(g.jour){jdone(Math.round(ftot(g)/FQ),g.a.map(a=>fsq(a.p)).join(''));return go({s:'jour'})}return go({s:'fend',free:V.free})}g.t0=Date.now();g.miss=null;g.n0=g.a.length;save();go({s:'fq',free:V.free});$('#fi')?.focus();fclock()}
function fans(i){const g=fg(),q=FU(D.u).q[g.q[g.a.length]];if(V.s!=='fq')return;
  if(i!=null&&!q[3].includes(i)&&g.miss==null){g.miss=i;save();const n=$('#fi');n.value='';n.focus();$('#fg').innerHTML=`<p class="fmiss">${esc(FU(D.u).n[i][0])} ne convient pas. Encore un essai !</p>`;return}
  clearInterval(fclock.t);const b=ftot(g),p=i==null?0:fpts(q,i);g.a.push({i,p});if(g.a.length>=FQ&&!V.free){M.fd[fkey(D.u,g.day)]=b+p}
  if(g.a.length>=FQ&&!g.jour){const k=D.u;if(!(M.fb[k]>=b+p)){g.rec=M.fb[k]!=null;M.fb[k]=b+p}}save();document.activeElement?.blur();
  go({s:'fly',free:V.free,from:b});requestAnimationFrame(()=>requestAnimationFrame(()=>{const w=$('.world');if(w&&p){$('.sky').classList.add('go');w.style.transform=`translateY(${(b+p)*FK}px)`}setTimeout(()=>$('.sky')?.classList.remove('go'),1700)}))}
function fsug(v){const F=FU(D.u),g=fg(),q=F.q[g.q[g.a.length]],s=norm(v).replace(/[’'-]/g,' '),K=new Set(q[3].map(i=>F.n[i][1]).concat(F.c.indexOf(q[1])));if(s.length<2){$('#fg').innerHTML='';return}
  const L=[];F.n.forEach((x,i)=>{if(!K.has(x[1]))return;let b=9;for(const m of x.m=x.m||[x[0],...(x[2]||[])].map(n=>norm(n).replace(/[’'-]/g,' '))){b=Math.min(b,m===s?0:m.startsWith(s)?1:(' '+m).includes(' '+s)?2:9)}if(b<9)L.push([b,i])});
  L.sort((a,b)=>a[0]-b[0]||F.n[a[1]][0].length-F.n[b[1]][0].length);$('#fg').innerHTML=L.slice(0,5).map(([,i])=>`<button class="ansb" data-a="fans" data-i="${i}">${esc(F.n[i][0])}</button>`).join('')||'<p class="fmiss">Pas dans le dictionnaire du jeu.</p>'}
const fsq=p=>p>=800?'🟩':p>=500?'🟦':p>=250?'🟨':p?'🟧':'🟥';
const ftext=g=>{const d=String(g.day),t=ftot(g);return`🚀 Fusée ${un().n}, le ${+d.slice(6)}/${d.slice(4,6)}\n${fnum(t)} points sur ${fnum(FMAX)}, ${fst(t)[1].toLowerCase()} ${fst(t)[2]}\n${g.a.map(a=>fsq(a.p)).join('')}\n${SITE}`};
const fname=a=>a.i==null?'Pas de réponse':FU(D.u).n[a.i][0];
const uniBar=()=>`<div class="uni">${UN.map(u=>`<button data-a="uni" data-u="${u.id}" aria-pressed="${u.id===D.u}"><i>${u.e}</i>${u.n}</button>`).join('')}</div>`;
Object.assign(VIEW,{
fus(){theme(FC);if(SM)return`<div class="scr">${top('La fusée','home')}${uniBar()}<div class="fhero">${sky(0,'msky')}</div><div class="card"><div class="set"><b>La réponse la plus rare gagne</b><p>${FQ} questions, ${FT} secondes chacune, les mêmes pour tout le monde. Plus ta réponse est rare, plus la fusée monte.</p><small>Deux essais par question.</small></div></div></div><div class="foot"><button class="big" data-a="sfl">Lancer pour tous</button></div>`;const t=today(),g=M.fus[D.u],s=M.fd[fkey(D.u,t)],n=fstreak();return`<div class="scr">${top('La fusée')}${uniBar()}
  <div class="fhero">${sky(s||(g?ftot(g):0),'msky')}</div>
  <div class="card"><div class="set"><b>La réponse la plus rare gagne</b><p>${FQ} questions, ${FT} secondes chacune. Donne une bonne réponse que peu de gens trouveraient : plus elle est rare, plus la fusée monte.</p><small>Deux essais par question. La réponse la plus évidente vaut 100 points, la plus rare 1 000. La Lune est à ${fnum(6700)}.</small></div></div>
  <button class="big" style="flex:none" data-a="fgo">${s!=null?'Revoir ma fusée du jour, '+fnum(s):g?'Continuer le défi du jour':'Défi du jour'}</button>
  <button class="big sec" style="flex:none" data-a="ffree">Partie libre</button>
  <p class="lightnote" style="text-align:center">${s!=null?'Prochaine fusée demain':'Le défi est le même pour tous, un seul essai'}</p>
  <div class="tri st"><div><b>${M.fb[D.u]?fnum(M.fb[D.u]):'–'}</b>Record</div><div><b>${n}</b>${n>1?'Jours de suite':'Jour de suite'}</div><div><b>${fnum(FU(D.u).n.length)}</b>Réponses connues</div></div></div>`},
fq(){theme(FC);const g=fg(),q=FU(D.u).q[g.q[g.a.length]];return`<div class="play fq"><div class="hud">${ic('close','fquit','Quitter')}<div class="tot"><b>${fnum(ftot(g))}</b><small>question ${g.a.length+1} sur ${FQ}</small></div><div class="fsec" id="fs">${FT}</div></div><div class="fbar"><i id="fb"></i></div>
  <div class="card fcard"><h3>${esc(q[0])}</h3><input class="in" id="fi" autocomplete="off" autocorrect="off" autocapitalize="off" spellcheck="false" enterkeyhint="done" placeholder="Ta réponse la plus rare" aria-label="Ta réponse"><div class="cats" id="fg">${g.miss!=null?`<p class="fmiss">${esc(FU(D.u).n[g.miss][0])} ne convient pas. Encore un essai !</p>`:''}</div><button class="big lite" data-a="fans">Je passe</button></div></div>`},
fly(){theme(FC);const g=fg(),k=g.a.length-1,a=g.a[k],q=FU(D.u).q[g.q[k]],N=FU(D.u).n,L=q[3],r=L.indexOf(a.i),t=ftot(g),up=fst(t)[0]>fst(V.from)[0];
  return`<div class="fly">${sky(V.from)}<div class="hud fhud"><div class="tot"><b>${fnum(t)}</b><small>${fst(t)[2]} ${fst(t)[1]}</small></div></div>
  <div class="fres"><div class="card"><div class="fl0"><span>${esc(fname(a))}<small>${a.i==null?'La fusée reste sur place':!a.p?'Ce n’était pas une bonne réponse':r===L.length-1?'La plus rare de toutes !':r===0?'La réponse la plus évidente':`Plus rare que ${r} réponse${r>1?'s':''} sur ${L.length}`}</small></span><b class="${a.p>=800?'r1':a.p>=500?'r2':a.p>=250?'r3':a.p?'r4':'r5'}">+${fnum(a.p)}</b></div>
  <p class="note">Les plus rares : <b>${L.slice(-3).reverse().map(i=>esc(N[i][0])).join(', ')}</b></p></div>
  <div class="row"><button class="big sec" style="flex:0 1 150px" data-a="flist" data-k="${k}">Les ${L.length} réponses</button><button class="big" data-a="fnext">${k+1<FQ?'Question suivante':'Arrivée'}</button></div></div></div>`},
fend(){theme(FC);const g=fg(),t=ftot(g),s=fst(t),nx=FST.find(x=>x[0]>t);return`<div class="scr">${top(V.free?.sal?'Challenge':V.free?.jour?'Jeu du jour':V.free?'Partie libre':'Fusée du jour',V.free?.sal?'sres':V.free?.jour?'jour':'fus')}<div class="fhero big1">${sky(t,'msky')}</div>
  <div class="score" style="grid-template-columns:1fr"><div>${s[2]} ${s[1]}<b>${fnum(t)}</b>${nx?`Encore ${fnum(nx[0]-t)} points et c’était «\u00a0${nx[1].toLowerCase()}\u00a0»`:'Mission accomplie !'}</div></div>${g.rec?'<p class="verdict">Nouveau record !</p>':''}
  <div class="card res" style="padding-block:4px">${g.a.map((a,k)=>`<button data-a="flist" data-k="${k}"><span>${esc(fname(a))}<small>${esc(FU(D.u).q[g.q[k]][0])}</small></span><b class="rk ${a.p>=800?'r1':a.p>=500?'r2':a.p>=250?'r3':a.p?'r4':'r5'}">${fnum(a.p)}</b></button>`).join('')}</div><p class="lightnote">Touche une ligne pour voir toutes les bonnes réponses.</p></div>
  <div class="foot">${V.free?.sal?'<button class="big" data-a="sres">Retour aux résultats</button>':V.free?.jour?'<button class="big" data-a="jour">Retour au jeu du jour</button>':V.free?'<button class="big sec" data-a="fus">Accueil fusée</button><button class="big" data-a="ffree">Rejouer</button>':'<button class="big sec" data-a="ffree">Partie libre</button><button class="big" data-a="fsend">Partager</button>'}</div>`}
});
Object.assign(ACT,{
fus(){go({s:'fus'})},
fgo(){const t=today(),g=M.fus[D.u];if(g?.day===t){if(g.a.length>=FQ)return go({s:'fend'});if(g.t0){/* question déjà vue : le temps continue de courir */if(Date.now()-g.t0>=FT*1000&&g.a.length===g.n0){V={s:'fq'};return fans(null)}if(g.a.length===g.n0){go({s:'fq'});$('#fi').focus();return fclock()}}return fnextd()}
  if(M.fd[fkey(D.u,t)]!=null)return toast('Déjà jouée aujourd’hui : '+fnum(M.fd[fkey(D.u,t)]),'Prochaine fusée demain');M.fus[D.u]={day:t,v:fver(D.u),q:fday(D.u,t),a:[]};V={s:'fus'};fnextd()},
ffree(){V={s:'fus',free:{q:frnd(D.u),a:[]}};fnext()},
fnext(){V.free?fnext():fnextd()},
fans(d){fans(d.i!=null?+d.i:null)},
fquit(){clearInterval(fclock.t);if(V.free?.sal)return ACT.squit();if(V.free&&!V.free.jour)return go({s:'fus'});go({s:V.free?'jour':'fus'});toast('Le chrono continue','Cette question reste en cours')},
flist(d){const g=fg(),q=FU(D.u).q[g.q[d.k]],a=g.a[d.k];sheet(esc(q[0]),`<p class="note">De la plus rare à la plus évidente.</p><div class="res">${q[3].slice().reverse().map(i=>`<div class="li" style="min-height:44px;${a.i===i?'color:#0b7a45':''}"><span>${esc(FU(D.u).n[i][0])}${a.i===i?'<small class="ok">Ta réponse</small>':''}</span><b>${fnum(fpts(q,i))}</b></div>`).join('')}</div>`)},
fsend(){send(ftext(M.fus[D.u]))}
});
function fnextd(){const g=M.fus[D.u];g.n0=g.a.length;fnext()}
