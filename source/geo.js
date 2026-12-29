const fs=require('fs'),topo=require('/tmp/w/geo/node_modules/topojson-client');
const all=JSON.parse(fs.readFileSync('/tmp/w/src/countries.json'));
const C=all.filter(c=>c.unMember||['VAT','PSE','TWN','UNK','XKX'].includes(c.cca3));
const load=n=>{const t=JSON.parse(fs.readFileSync(`/tmp/w/geo/node_modules/world-atlas/countries-${n}.json`));return topo.feature(t,t.objects.countries).features};
const f10=load('10m'),f50=load('50m');
const find=(fs_,c)=>fs_.filter(f=>f.id===c.ccn3||(c.cca2==='XK'&&f.properties.name==='Kosovo')||(c.cca2==='SO'&&f.properties.name==='Somaliland')||(c.cca2==='CY'&&f.properties.name==='N. Cyprus'));
const polys=fs_=>fs_.flatMap(f=>f.geometry.type==='Polygon'?[f.geometry.coordinates]:f.geometry.coordinates);
const R=Math.PI/180;
const laea=(lo,la)=>([x,y])=>{const l=(x-lo)*R,p=y*R,p0=la*R,k=Math.sqrt(2/(1+Math.sin(p0)*Math.sin(p)+Math.cos(p0)*Math.cos(p)*Math.cos(l)));return[k*Math.cos(p)*Math.sin(l),-k*(Math.cos(p0)*Math.sin(p)-Math.sin(p0)*Math.cos(p)*Math.cos(l))]};
const area=r=>{let a=0;for(let i=0,j=r.length-1;i<r.length;j=i++)a+=r[j][0]*r[i][1]-r[i][0]*r[j][1];return Math.abs(a/2)};
const bb=ps=>{let b=[1e9,1e9,-1e9,-1e9];for(const r of ps)for(const[x,y]of r)b=[Math.min(b[0],x),Math.min(b[1],y),Math.max(b[2],x),Math.max(b[3],y)];return b};
function rdp(p,t){if(p.length<3)return p;const keep=new Uint8Array(p.length);keep[0]=keep[p.length-1]=1;const st=[[0,p.length-1]];
 while(st.length){const[a,b]=st.pop();let m=0,k=-1;const[x1,y1]=p[a],[x2,y2]=p[b],dx=x2-x1,dy=y2-y1,L=Math.hypot(dx,dy);for(let i=a+1;i<b;i++){const d=L<1e-9?Math.hypot(p[i][0]-x1,p[i][1]-y1):Math.abs(dy*(p[i][0]-x1)-dx*(p[i][1]-y1))/L;if(d>m){m=d;k=i}}if(m>t){keep[k]=1;st.push([a,k],[k,b])}}
 return p.filter((_,i)=>keep[i])}
const simp=(r,t)=>{const h=r.length>>1;return[...rdp(r.slice(0,h+1),t),...rdp(r.slice(h),t).slice(1)]};
const path=(rs,q)=>rs.map(r=>{let s='',px,py,n=0;r.forEach(([x,y],i)=>{x=Math.round(x*q);y=Math.round(y*q);if(!i)s+='M'+x+' '+y;else if(x!==px||y!==py)s+=(n++?' ':'l')+(x-px)+' '+(y-py);px=x;py=y});return n>2?s+'z':''}).join('').replace(/ -/g,'-');
const unw=r=>{const j=r.some((q,i)=>i&&Math.abs(q[0]-r[i-1][0])>180);return j?r.map(([x,y])=>[x<0?x+360:x,y]):r};
const out={},miss=[];
for(const c of C){
  let P=polys(find(f10,c)); if(!P.length){miss.push(c.cca2);continue}
  // plus grand polygone, projection centrée dessus, îles lointaines écartées
  const pr0=laea(c.latlng[1],c.latlng[0]);let big=P.map(p=>[area(p[0].map(pr0)),p]).filter(x=>isFinite(x[0])).sort((a,b)=>b[0]-a[0]);
  const m=big[0][1][0],cx=m.reduce((s,q)=>{let x=q[0];if(x-m[0][0]>180)x-=360;if(x-m[0][0]<-180)x+=360;return s+x},0)/m.length,cy=m.reduce((s,q)=>s+q[1],0)/m.length,pr=laea(cx,cy);
  let Q=big.map(([a,p])=>p.map(r=>r.map(pr))),A=area(Q[0][0]);
  const B=bb([Q[0][0]]),w=Math.max(B[2]-B[0],B[3]-B[1]);
  const arch=A/Q.reduce((s,p)=>s+area(p[0]),0)<.6; // archipel : on garde plus large
  const far=c.cca2==='US'?.12:arch?6:c.cca2==='CL'||c.cca2==='EC'||c.cca2==='PT'||c.cca2==='ES'?.12:.55;
  Q=Q.filter((p,i)=>{if(!i)return 1;const b=bb([p[0]]),g=Math.max(B[0]-b[2],b[0]-B[2],B[1]-b[3],b[1]-B[3],0);return g<=far*w&&area(p[0])>A*(arch?.0006:.0004)});
  const b=bb(Q.map(p=>p[0])),S=196/Math.max(b[2]-b[0],b[3]-b[1]),ox=(200-(b[2]-b[0])*S)/2,oy=(200-(b[3]-b[1])*S)/2;
  const rs=Q.flatMap(p=>p.filter((r,i)=>!i||area(r)*S*S>4)).map(r=>simp(r.map(([x,y])=>[(x-b[0])*S+ox,(y-b[1])*S+oy]),.55)).filter(r=>r.length>3);
  // carte du monde : équirectangulaire 1000x500
  const W=polys(find(f50,c).length?find(f50,c):find(f10,c)).map(p=>simp(unw(p[0]).map(([x,y])=>[(x+180)/.36,(90-y)/.36]),.35)).filter((r,i,a)=>r.length>3&&(area(r)>.6||a.length<3));
  const fill=Q.reduce((s,p)=>s+area(p[0])*S*S,0)/4e4;out[c.cca3]={t:fill<.02?1:0,s:path(rs,1),m:path(W,2),p:[Math.round((cx+540)%360/.36*2),Math.round((90-cy)/.36*2)]};
}
// Groenland, Sahara occidental, etc. pour un fond de carte complet (non cliquables)
const ids=new Set(C.map(c=>c.ccn3));const rest=polys(f50.filter(f=>!ids.has(f.id)&&!['Kosovo','Somaliland','N. Cyprus'].includes(f.properties.name)&&f.properties.name!=='Antarctica')).map(p=>simp(unw(p[0]).map(([x,y])=>[(x+180)/.36,(90-y)/.36]),.35)).filter(r=>r.length>3&&area(r)>1);
const DN=(t)=>new Intl.DisplayNames('fr',{type:t}),cu=DN('currency'),la=DN('language');
const info={};for(const c of C)info[c.cca3]={cur:Object.keys(c.currencies||{}).map(k=>{try{return cu.of(k)}catch{return k}}),lan:Object.entries(c.languages||{}).map(([k,v])=>{let n;try{n=la.of(k)}catch{}return n&&n!==k?n:v})};
fs.writeFileSync('/tmp/w/geo/geo.json',JSON.stringify({c:out,rest:path(rest,2),info}));
console.log('manquants',miss,'formes',Object.values(out).reduce((s,o)=>s+o.s.length,0),'carte',Object.values(out).reduce((s,o)=>s+o.m.length,0));
0&&console.log([...new Set(Object.values(info).flatMap(i=>i.lan))].join(', '));0&&console.log([...new Set(Object.values(info).flatMap(i=>i.cur))].join(', '));
fs.writeFileSync('/tmp/w/geo/t.html','<body style="margin:0;font:10px sans-serif;display:grid;grid-template-columns:repeat(18,1fr)">'+C.map(c=>`<div><svg viewBox="0 0 200 200" width="80"><path fill-rule="evenodd" d="${out[c.cca3]?.s}"/></svg><br>${c.cca2}</div>`).join('')+`<svg style="grid-column:1/-1" viewBox="0 0 2000 1000"><path fill="#ccc" d="${path(rest,2)}"/>${C.map(c=>`<path fill="hsl(${c.ccn3*47%360} 60% 60%)" d="${out[c.cca3]?.m}"/>`).join('')}</svg>`);

console.log('trop fins',C.filter(c=>out[c.cca3].t).map(c=>c.cca2).join(' '),'vides',C.filter(c=>!out[c.cca3].s||!out[c.cca3].m).map(c=>c.cca2+(out[c.cca3].s?'m':'s')).join(' '))