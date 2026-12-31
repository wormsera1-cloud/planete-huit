/* ---------- jeu du jour : un jeu différent chaque jour, le même pour tous, un seul essai, un score sur 1 000 ---------- */
const [DB,DK_]='@@DB'.split(' '),JC=['#c8890a','#7a4a00'];
/* g : grille [paquet, façon] ; q : quiz [paquet, jeu] ; f : fusée [univers] */
const JL=[['g','pays',0],['q','pays','flag'],['g','mix',2],['f','geo'],['q','pays','cap'],['g','foot',0],['q','mix','fam'],['g','pays',1],['f','an'],['q','pays','shape'],['g','oi',0],['q','foot','nat'],['g','vil',2],['f','sp'],['q','pays','map'],['g','bas',0],['q','pays','duel'],['g','mam',1],['q','vil','nat'],['g','foot',2],['q','mix','duel'],['g','ten',0],['g','pays',2],['q','ten','nat']];
const jn=t=>Math.floor(Date.UTC(t/10000|0,(t/100|0)%100-1,t%100)/864e5),JU=j=>j[0]==='f'?j[1]:deckOf(j[1]).u;
/* un tour complet avant de revoir le même jeu ; jamais deux fois de suite le même univers et le même genre */
const jtour=c=>{const r=rng(c*31+7),L=shuf(JL,r);for(let i=1;i<L.length;i++)if(JU(L[i])===JU(L[i-1])&&L[i][0]===L[i-1][0])for(let k=i+1;k<L.length;k++)if(JU(L[k])!==JU(L[i-1])||L[k][0]!==L[i-1][0]){[L[i],L[k]]=[L[k],L[i]];break}return L};
const jour=t=>{const n=jn(t);return jtour(Math.floor(n/JL.length))[n%JL.length]};
const jinfo=j=>{if(j[0]==='f'){const u=UN.find(u=>u.id===j[1]);return{e:'🚀',n:'La fusée',s:u.n,t:'7 questions, la réponse la plus rare monte le plus haut'}}
  const d=deckOf(j[1]),u=UN.find(u=>u.id===d.u),q=j[0]==='q'?Q[j[2]]:null;if(!q)return{e:d.e,n:'Les huit',s:d.n+', '+STY[j[2]].toLowerCase(),t:['Donne à chacun sa meilleure catégorie','Les catégories arrivent, choisis à qui les donner','Les huit sont visibles, range-les librement'][j[2]]};
  const N={flag:'Drapeaux',cap:'Capitales',shape:'Formes',map:'Carte',duel:'Duel de rangs',fam:'Le bon portrait',nat:d.id==='vil'?'Dans quel pays ?':'Nationalités',photo:'Qui est-ce ?'}[j[2]];return{e:typeof q.art==='string'&&!q.art.startsWith('<')?q.art:'🧩',n:N,s:d.n,t:'10 questions, une bonne réponse rapide rapporte plus'}};
const jid=j=>j.join('-').slice(0,12),jseed=t=>(jn(t)*7919+13)%60466176;
function jdone(p,txt){const t=today();if(M.jh[t])return;M.jh[t]={p,x:txt,j:jid(jour(t))};const k=Object.keys(M.jh).sort();for(const d of k.slice(0,-400))delete M.jh[d];save();sync()}
const jstreak=()=>{const d=new Date();let n=0;if(!M.jh[dnum(d)])d.setDate(d.getDate()-1);while(M.jh[dnum(d)]){n++;d.setDate(d.getDate()-1)}return n};
const jdate=t=>new Date(t/10000|0,(t/100|0)%100-1,t%100),jlong=t=>jdate(t).toLocaleDateString('fr-FR',{weekday:'long',day:'numeric',month:'long'});
const jclean=()=>{const t=today();for(const k of['jg','jq','jf'])if(M[k]&&M[k].day!==t)M[k]=null};
const jrun=()=>M.jg||M.jq||M.jf;
function jplay(){SL=false;jclean();const t=today(),j=jour(t);if(M.jh[t])return go({s:'jour'});
  if(j[0]==='f')setDeck(UN.find(u=>u.id===j[1]).d[0]);else setDeck(j[1]);
  if(j[0]==='g'){if(M.jg){M.game=M.jg;save();return go({s:'play',spin:M.jg.style<2})}
    return start(randomCats([],rng(jseed(t)),true),{id:'jour',n:'Jeu du jour',e:'📅',c:un().c},{seed:jseed(t),style:j[2],lvl:0,reg:0,day:t})}
  if(j[0]==='q'){if(!M.jq){M.jq={day:t,k:j[2],q:jquest(j[2],rng(jseed(t))),a:[],t0:0};save()}return jnext()}
  if(!M.jf)M.jf={day:t,v:fver(j[1]),jour:1,q:fjour(j[1],t),a:[]};const g=M.jf;if(g.n0===g.a.length&&g.t0){go({s:'fq',free:g});$('#fi')?.focus();return fclock()}V={s:'fus',free:g};fnext()}
/* fusée du jour : d'autres questions que le défi propre à la fusée */
const fjour=(u,t)=>{const Q=FU(u).q,no=new Set(fday(u,t)),r=rng(jseed(t)+5),o=[];for(const[d,k]of[[1,2],[2,3],[3,2]])o.push(...shuf(Q.map((_,i)=>i).filter(i=>Q[i][2]===d&&!no.has(i)),r).slice(0,k));return o};
function jquest(k,r,N=10,all=qok(k),kn=all.filter(known)){const full=all.length>7?all:qok(k),out=[],used=new Set();
  if(k==='duel'){for(let n=0;n<4000&&out.length<N;n++){const cat=r()*CA.length|0,l=shuf((out.length<5&&kn.length>20?kn:all).filter(i=>CA[cat].r[i]!=null),r).slice(0,2);if(l.length<2||used.has(cat))continue;const d=CA[cat].r[l[0]]-CA[cat].r[l[1]];if(Math.abs(d)<8)continue;used.add(cat);out.push({cat,o:l,t:d<0?l[0]:l[1]})}return out}
  const df=Q[k].diff,sim=D.u==='an'?i=>X(i).f?.fam||X(i).c:D.u==='sp'?i=>df?0:X(i).z:i=>CO[i][2];
  for(const t of shuf(kn,r).slice(0,6).concat(shuf(all,r))){if(out.length>=N)break;if(used.has(t))continue;used.add(t);const near=shuf(full.filter(i=>i!==t&&sim(i)===sim(t)),r).slice(0,D.u==='geo'?9:2),far=shuf(full.filter(i=>i!==t&&!near.includes(i)),r),o=[t];
    for(const i of near.concat(far)){if(o.length>3)break;if(!df||o.every(j=>df(j)!==df(i)))o.push(i)}out.push({t,o:shuf(o,r)})}return out}
const JT=12,jT=g=>g.w?25:JT,jqt=g=>Math.round(g.a.reduce((s,a)=>s+a.p,0)*(g.sal?10/g.q.length:1));
/* le quiz en cours : celui du jour, ou celui du salon */
let SL=false;const JQ=()=>SL?M.sg:M.jq;
function jnext(){const g=JQ();if(g.a.length>=g.q.length){const s=jqt(g);if(g.sal)return sdone(s);if(!M.jh[g.day])jdone(s,g.a.map(a=>a.p>85?'🟩':a.p?'🟨':'🟥').join(''));return go({s:'jour'})}
  /* rouvrir l'appli ne rend pas de temps : le chrono de la question en cours continue */
  if(g.n0!==g.a.length){g.n0=g.a.length;g.t0=Date.now();save()}go({s:'jq'});$('#jy')?.focus();jclock()}
function jclock(){clearInterval(jclock.t);const g=JQ(),f=()=>{const b=$('#fb');if(V.s!=='jq'||V.ans!=null||!b)return clearInterval(jclock.t);b.style.width=Math.max(0,100-(Date.now()-g.t0)/jT(g)/10)+'%'};jclock.t=setInterval(f,100);f()}
const uni8=u=>UN.find(x=>x.id===u);
Object.assign(VIEW,{
jq(){const g=JQ(),q=Q[g.k],c=g.q[V.ans!=null?g.a.length-1:g.a.length],done=V.ans!=null;theme([q.c,q.c2]);
  return`<div class="play"><div class="hud">${ic('close',g.sal?'squit':'jour','Quitter')}<div class="tot"><b>${jqt(g)}</b><small>question ${g.a.length+(done?0:1)} sur ${g.q.length}</small></div><div style="width:44px"></div></div><div class="fbar"><i id="fb" style="${done?'width:0':''}"></i></div>
  <div class="board quiz"><div class="ask">${q.ask(c)}</div><p class="qn">${q.q(c)}</p>
  ${g.k==='duel'?`<div class="duel">${c.o.map(t=>`<button data-a="jans" data-t="${t}" class="${done?(t===c.t?'good':V.ans===t?'bad':''):''}"><i class="f">${flag(t)}</i><b>${esc(CO[t][1])}</b>${done?`<span>${CA[c.cat].r[t]}e<br>${esc(fmt(CA[c.cat],CA[c.cat].v[t]))}</span>`:''}</button>`).join('')}</div>`
  :g.w&&!done?`<div class="set"><input class="in" id="jy" autocomplete="off" autocorrect="off" spellcheck="false" placeholder="${g.k==='cap'?'Capitale':cap1(D.w.s)}" aria-label="Ta réponse"><div class="cats" id="sg"></div><button class="big lite" data-a="jans" data-t="-1">Je ne sais pas</button></div>`
  :`<div class="cats">${(g.w?[c.t]:c.o).map(t=>`<button class="ansb ${done?(t===c.t?'good':V.ans===t?'bad':''):''}" data-a="jans" data-t="${t}">${esc(q.lab(t))}</button>`).join('')}</div>`}
  ${done?'<button class="big" style="flex:none" data-a="jnext">Continuer</button>':''}</div></div>`},
jour(){jclean();const t=today(),j=jour(t),I=jinfo(j),h=M.jh[t],n=jstreak(),m=jinfo(jour(dnum(new Date(Date.now()+864e5)))),past=Object.keys(M.jh).filter(d=>+d!==t).sort().reverse();theme(JC);
  return`<div class="scr">${top('📅 Jeu du jour')}<div class="card jc"><small>${jlong(t)}</small><i>${I.e}</i><b>${I.n}</b><span>${I.s}</span>${h?`<em>${fnum(h.p)}<small> / 1 000</small></em>${h.x?`<u>${h.x}</u>`:''}`:`<p>${I.t}.</p>`}</div>
  ${h?'<button class="big" style="flex:none" data-a="jsend">Partager mon score</button>':`<button class="big" style="flex:none" data-a="jplay">${jrun()?'Continuer':'Jouer'}</button>`}
  <p class="lightnote" style="text-align:center">${h?(n>1?n+' jours de suite. ':'')+'Demain : '+m.n+', '+m.s:'Le même pour tout le monde, un seul essai.'}</p>
  ${h&&M.jg?.end?'<button class="big sec" style="flex:none" data-a="jgrid">Revoir ma grille</button>':h&&M.jf?.a.length>=FQ?'<button class="big sec" style="flex:none" data-a="jfus">Revoir mes réponses</button>':''}
  ${teamHTML()}
  ${(()=>{const I=jinfo(jour(jback(-1)));return`<div class="card"><div class="set"><b>Ma semaine</b><div class="wk">${[6,5,4,3,2,1,0].map(k=>{const d=jback(k),x=M.jh[d];return`<div class="${x?'on':''} ${k?'':'now'}">${jdate(d).toLocaleDateString('fr-FR',{weekday:'short'}).slice(0,3)}<b>${x?fnum(x.p):'–'}</b></div>`}).join('')}</div><small>Demain : ${I.n}, ${I.s.toLowerCase()} ${I.e}</small></div></div>`})()}
  ${past.length?`<div class="lbl">Mes jours d’avant</div><div class="card res" style="padding-block:4px">${past.slice(0,M.jall?400:5).map(d=>{const h=M.jh[d],i=jinfo(h.j.split('-').map((x,k)=>k===2&&/^\d$/.test(x)?+x:x));return`<div class="li"><i class="f">${i.e}</i><span>${i.n}<small>${jlong(+d)}, ${i.s}</small></span><b style="font-size:20px">${fnum(h.p)}</b></div>`}).join('')}</div>`:''}</div>`}
});
/* ---------- équipes : classement en ligne, sans compte ---------- */
const api=(f,b)=>{const c=new AbortController(),t=setTimeout(()=>c.abort(),12e3);return fetch(DB+'/rest/v1/rpc/'+f,{method:'POST',headers:{apikey:DK_,'content-type':'application/json'},body:JSON.stringify(b),signal:c.signal}).then(async r=>{const j=await r.json();if(!r.ok)throw Object.assign(Error(),{st:r.status,code:j?.code});return j}).finally(()=>clearTimeout(t))};
const RC='ABCDEFGHJKLMNPQRSTUVWXYZ23456789',alea=(n,a)=>Array.from(crypto.getRandomValues(new Uint8Array(n)),x=>a[x%a.length]).join('');
const jback=k=>{const d=new Date();d.setDate(d.getDate()-k);return dnum(d)};
/* envoie les scores des 7 derniers jours pas encore partis, puis relit ceux de l'équipe */
let busyS=0;async function sync(say){const e=M.eq;if(!DB||!e||busyS)return;busyS=1;let ok=true;
  try{for(let k=6;k>=0;k--){const d=jback(k),h=M.jh[d];if(!h||e.ok[d]||d<e.d)continue;
      try{await api('score_envoyer',{c:e.c,d,t:M.tel,n:e.p,p:h.p,j:h.j})}/* déjà envoyé : false, sans erreur */
      catch(x){if(!/^(22|23)/.test(x.code||''))throw x/* score refusé par la base : inutile de réessayer */}
      e.ok[d]=1;save()}
    e.s=await api('equipe_scores',{c:e.c,d:jback(6)})||{};e.t=Date.now();save()}
  catch{ok=false}busyS=0;V.off=!ok;if(V.s==='jour'&&!$('.sheet')){const y=$('.scr').scrollTop;draw();$('.scr').scrollTop=y}if(say)toast(ok?'Classement à jour':'Classement injoignable',ok?'':'Il se mettra à jour plus tard')}
const okC=c=>/^[A-Z0-9]{6}$/.test(c);
function teamHTML(){if(!DB)return'';const e=M.eq;if(!e)return`<div class="card"><div class="set"><b>Joue contre tes amis</b><small>Un pseudo et un code d’équipe suffisent, sans compte. Chacun voit les scores du jour de l’équipe.</small></div><div class="two" style="margin-top:12px"><button class="big lite" data-a="tnew">Créer une équipe</button><button class="big lite" data-a="tjoin">J’ai un code</button></div></div>`;
  const wk=V.wk,s=e.s||{},R={};for(const d in s){if(!wk&&+d!==today())continue;const J=jid(jour(+d));for(const p in s[d]){const x=s[d][p];if(x.j!==J)continue;/* autre version du jeu : pas comparable */const o=R[p]=R[p]||{n:'',p:0,k:0};o.n=x.n;o.p+=x.p;o.k++}}
  const L=Object.entries(R).sort((a,b)=>b[1].p-a[1].p),pos=i=>L.findIndex(x=>x[1].p===L[i][1].p)+1,hid=!wk&&!M.jh[today()];
  return`<div class="card"><div class="hd" style="margin-bottom:10px"><h3>${esc(e.n)}</h3><button class="ic lite" data-a="tset" aria-label="Mon équipe"><svg viewBox="0 0 24 24"><path d="${P.gear}"/></svg></button></div>
  <div class="seg"><button data-a="twk" data-v="0" aria-pressed="${!wk}">Aujourd’hui</button><button data-a="twk" data-v="1" aria-pressed="${!!wk}">7 derniers jours</button></div>
  ${L.length?`<div class="res" style="margin-top:6px">${L.map(([p,o],i)=>`<div class="li"><b class="n" style="text-align:left;font-size:20px">${['🥇','🥈','🥉'][pos(i)-1]||pos(i)}</b><span style="${p===M.tel?'color:var(--c)':''}">${esc(o.n)}${p===M.tel?' (toi)':''}${wk?`<small>${o.k} jour${o.k>1?'s':''} joué${o.k>1?'s':''}</small>`:''}</span><b style="font-size:20px">${hid?'?':fnum(o.p)}</b></div>`).join('')}</div>${hid?'<p class="note">Joue d’abord : les scores s’affichent après.</p>':''}`:`<p class="note" style="margin-top:10px">Personne n’a encore joué${wk?'':' aujourd’hui'}.</p>`}
  <div class="two" style="margin-top:10px"><button class="big lite" data-a="tinv">Inviter</button><button class="big lite" data-a="tsync">Actualiser</button></div>${V.off?'<p class="note" style="margin-top:8px">Classement injoignable pour l’instant : ton score partira dès que possible.</p>':''}</div>`}
const tform=(t,new_)=>sheet(t,`<div class="set">${new_?'<input class="in" id="tn" maxlength="20" placeholder="Nom de l’équipe" aria-label="Nom de l’équipe" autocomplete="off">':'<input class="in" id="tc" maxlength="8" placeholder="Code à 6 caractères" aria-label="Code de l’équipe" autocapitalize="characters" autocomplete="off" autocorrect="off" spellcheck="false">'}<input class="in" id="tp" maxlength="14" placeholder="Ton pseudo" aria-label="Ton pseudo" autocomplete="off" value="${esc(M.ps||'')}"><button class="big" data-a="tok" data-n="${new_?1:''}">${new_?'Créer':'Rejoindre'}</button><small>Ton pseudo et tes scores sont visibles par toute personne qui a le code.</small></div>`);
const invT=()=>`Rejoins mon équipe « ${M.eq.n} » sur Planète huit !\nCode : ${M.eq.c}\nDans l’appli : Jeu du jour, puis « J’ai un code ».\n${SITE}`;
Object.assign(ACT,{
jour(){clearInterval(jclock.t);go({s:'jour'});if(M.eq&&Date.now()-(M.eq.t||0)>3e4||M.eq&&M.jh[today()]&&!M.eq.ok[today()])sync()},jplay(){jplay()},jnext(){jnext()},
jans(d){const g=JQ();if(V.ans!=null)return;const c=g.q[g.a.length],t=+d.t,ok=t===c.t,s=(Date.now()-g.t0)/1000;g.a.push({t,p:ok?Math.round(60+40*Math.max(0,1-Math.max(0,s-1)/(jT(g)-1))):0});save();V.ans=t;clearInterval(jclock.t);draw();toast(ok?'Bravo ! +'+g.a.at(-1).p:'Raté',ok?'':'Réponse : '+Q[g.k].lab(c.t));if(ok&&g.k!=='duel'){const n=g.a.length;setTimeout(()=>{if(V.s==='jq'&&V.ans!=null&&g.a.length===n&&!$('.sheet'))jnext()},1100)}},
jsend(){const t=today(),h=M.jh[t],I=jinfo(jour(t)),d=String(t);send(`📅 Planète huit, jeu du ${+d.slice(6)}/${d.slice(4,6)}\n${I.e} ${I.n}, ${I.s}\n${fnum(h.p)} points sur 1 000${h.x?'\n'+h.x:''}\n${SITE}`)},
jgrid(){M.game=M.jg;go({s:'end',p:0,perf:false})},jfus(){setDeck(UN.find(u=>u.id===jour(today())[1]).d[0]);go({s:'fend',free:M.jf})},
tnew(){tform('Créer une équipe',1);$('#tn').focus()},tjoin(){tform('Rejoindre une équipe');$('#tc').focus()},
async tok(d){const p=$('#tp').value.trim(),b=$('.sheet [data-a=tok]');if(!p)return toast('Choisis un pseudo');let c,n;M.tel=M.tel||alea(12,'abcdefghijklmnopqrstuvwxyz0123456789');
  if(d.n){n=$('#tn').value.trim();if(!n)return toast('Donne un nom à l’équipe');c=alea(6,RC)}else{c=$('#tc').value.toUpperCase().replace(/[^A-Z0-9]/g,'');if(!okC(c))return toast('Le code a 6 caractères')}
  b.disabled=true;try{if(d.n)await api('equipe_creer',{c,n});else{n=await api('equipe_nom',{c});if(!n){b.disabled=false;return toast('Aucune équipe avec ce code')}}}
  catch{b.disabled=false;return toast('Classement injoignable','Vérifie ta connexion et réessaie')}
  M.ps=p;M.eq={c,n:String(n).slice(0,20),p,ok:{},s:{},t:0,d:0};save();$('.sheet')?.remove();draw();if(d.n)ACT.tset();sync()},
tset(){const e=M.eq;sheet(esc(e.n),`<div class="set"><p>Code de l’équipe</p><p class="tcode">${e.c}</p><button class="big" data-a="tinv">Inviter des amis</button><b>Mon pseudo</b><div class="row"><input class="in" id="tp" maxlength="14" value="${esc(e.p)}" aria-label="Mon pseudo" autocomplete="off"><button class="big lite" style="flex:none" data-a="tps">Changer</button></div><button class="more" data-a="tout">Quitter l’équipe</button></div>`)},
tps(){const p=$('#tp').value.trim();if(!p)return;M.ps=M.eq.p=p;save();toast('Pseudo changé','Pour tes prochains scores')},
tout(){sheet('Quitter l’équipe ?',`<div class="set"><p>Tes scores déjà envoyés restent dans le classement.</p><button class="big" data-a="shut">Rester</button><button class="big lite" data-a="toutok">Quitter</button></div>`)},
toutok(){M.eq=null;save();$('.sheet').remove();draw()},
tinv(){send(invT())},tsync(){sync(1)},twk(d){V.wk=+d.v;const y=$('.scr').scrollTop;draw();$('.scr').scrollTop=y}
});
addEventListener('online',()=>sync());document.addEventListener('visibilitychange',()=>{if(!document.hidden){if(M.eq)sync();if(['home','jour'].includes(V.s)&&!$('.sheet'))draw()}});
