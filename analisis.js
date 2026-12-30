/* Análisis: estadística, gráficos y mapas fijos de todos los planos cargados. Todo se calcula de los mismos datos del mapa: los años nuevos entran solos. */
'use strict';
(()=>{
const A=$('#analisis'),suma=(l,f)=>l.reduce((a,p)=>a+(f(p)||0),0),clases=Object.keys(CCLA);
const med=l=>{const v=l.filter(p=>p.sup_dibujada_m2>0).map(p=>p.sup_dibujada_m2).sort((a,b)=>a-b),n=v.length;return n?n%2?v[(n-1)/2]:(v[n/2-1]+v[n/2])/2:null};
const ent=x=>nf(x,x%1&&x<100?1:0),area=m=>m<1e4?nf(m)+' m²':(m/1e4).toLocaleString('es-AR',{maximumFractionDigits:m<1e6?1:0})+' ha',pct=x=>nf(x)+' %';
/* add: se puede sumar entre grupos */
const M={
 n:{t:'Cantidad de planos',f:l=>l.length,v:ent,add:1},
 sup:{t:'Superficie medida',f:l=>suma(l,p=>p.sup_dibujada_m2),v:area,add:1,nota:'Un terreno medido en dos planos cuenta dos veces.'},
 lot:{t:'Lotes creados',f:l=>suma(l,p=>p.lotes),v:ent,add:1},
 via:{t:'Superficie para rutas, calles y ochavas',f:l=>suma(l,p=>p._via),v:area,add:1,nota:'Es la superficie que los planos extraen o ceden. Si un plano reemplaza a otro, las dos cuentan.'},
 med:{t:'Tamaño típico del plano (mediana)',f:med,v:area,nota:'La mitad de los planos mide menos y la otra mitad mide más.'},
 lxp:{t:'Lotes por división',f:l=>{const d=l.filter(p=>p.tipo=='División'&&p.lotes>0);return d.length?suma(d,p=>p.lotes)/d.length:null},v:x=>nf(x,1)},
 hoy:{t:'Parcelas de hoy por cada lote creado',f:l=>{const d=l.filter(p=>p.tipo=='División'&&p.lotes>0&&p.parcelas_2024);return d.length?suma(d,p=>p.parcelas_2024)/suma(d,p=>p.lotes):null},v:x=>nf(x,2),nota:'Más de 1: el suelo se siguió dividiendo. Menos de 1: hubo lotes que se unieron.'},
 fir:{t:'Planos con ubicación firme',f:l=>l.length?l.filter(p=>p.certeza=='firme').length/l.length*100:null,v:pct}};
const TAM=[['menos de 1.000 m²',1e3],['1.000 m² a 1 ha',1e4],['1 a 10 ha',1e5],['10 a 50 ha',5e5],['50 a 200 ha',2e6],['más de 200 ha',1/0]],tam=p=>p.sup_dibujada_m2?TAM.find(t=>p.sup_dibujada_m2<t[1])[0]:'sin ubicar';
const D={
 anio:{t:'Año',k:p=>p.anio},dec:{t:'Década',k:p=>p._dec,n:k=>DEC(+k)},circ:{t:'Circunscripción',k:p=>p._circ,n:k=>k==SINC?k:'Circ. '+k},
 secc:{t:'Sección de la Circ. I',k:p=>p._circ=='I'&&p._secc||null,n:k=>'Sección '+k,o:['A','B','C','D','E','F']},clase:{t:'Objeto',k:p=>p._clase},tam:{t:'Tamaño',k:tam,o:TAM.map(t=>t[0])},
 amb:{t:'Planta urbana o campo',k:p=>p._amb},prof:{t:'Profesional',k:p=>p._prof},cert:{t:'Certeza de la ubicación',k:p=>p.certeza}};
const SEP={clase:clases,amb:['Planta urbana y quintas','Campo'],cert:['firme','aproximada','sin ubicar']};
const S={ma:'n',mb:'',por:'anio',sep:'',d:0,h:0,circ:'',clase:'',amb:'',ver:'g',mul:'clase',zona:'p',m2:'n'};
let LL,INV,Y0,Y1,V=[],GR={},nG=0,prep=false;
const opc=(o,s,v='')=>(v?`<option value="">${v}</option>`:'')+o.map(([k,t])=>`<option value="${k}"${String(k)==String(s)?' selected':''}>${esc(t)}</option>`).join('');
const sel=(id,t,o,v)=>`<label>${t}<select data-s="${id}">${opc(o,S[id],v)}</select></label>`;
const libre=()=>!S.circ&&!S.clase&&!S.amb;
const guardar=(t,l)=>{GR[++nG]={t,l};return nG};
const marca=(t,l)=>l.length?`data-gr="${guardar(t,l)}"`:'';
const grupos=(l,k)=>{const m=new Map();for(const p of l){const x=D[k].k(p);if(x!=null)m.has(x)?m.get(x).push(p):m.set(x,[p])}return m};

/* ---------- gráficos ---------- */
const lindo=m=>{const p=10**Math.floor(Math.log10(m||1)),q=[1,1.5,2,3,4,5,8,10].find(q=>q*p>=m);return q*p};
const pila=(l,m,div=1)=>S.sep&&M[m].add?SEP[S.sep].map((s,i)=>[s,M[m].f(l.filter(p=>D[S.sep].k(p)==s))/div,i]).filter(x=>x[1]>0):[['',M[m].f(l)/div,-1]];
const tinta=(i,m)=>i<0?S.sep?'var(--sin)':`var(--${m=='b'?'dos':'uno'})`:`var(--k${i})`;
const ley=()=>S.sep?`<p class="ley">${SEP[S.sep].map((s,i)=>`<span><i style="background:var(--k${i})"></i>${esc(s)}</span>`).join('')}</p>`:'';
const filasPila=(q,m)=>q.length>1?'<br>'+q.map(x=>`${esc(x[0])}: ${M[m].v(x[1])}`).join('<br>'):'';
function columnas(m,cual){const dec=S.por=='dec',g=grupos(V,S.por),ks=[];for(let y=S.d;y<=S.h;y++)dec?ks.at(-1)!=Math.floor(y/10)*10&&ks.push(Math.floor(y/10)*10):ks.push(y);
 const W=Math.max(300,$('.an').clientWidth-34),H=230,L=62,B=dec?34:20,T=10,w=(W-L-4)/ks.length,bw=Math.min(24,Math.max(2,w-2)),ny=k=>[...LL].filter(y=>y>=S.d&&y<=S.h&&Math.floor(y/10)*10==k).length,tot=k=>{let n=0;for(let y=Math.max(k,S.d);y<=Math.min(k+9,S.h);y++)n++;return n};
 const val=k=>{const l=g.get(k)||[],n=dec?ny(k):1;return{l,q:pila(l,m,dec&&M[m].add?n||1:1),v:M[m].f(l)==null?null:M[m].f(l)/(dec&&M[m].add?n||1:1),hay:dec?n>0:LL.has(k)}},vs=ks.map(val),mx=lindo(Math.max(...vs.map(x=>x.v||0),0)||1),y=v=>T+(H-T-B)*(1-v/mx);
 let s='';for(const f of[0,.25,.5,.75,1])s+=`<line x1="${L}" x2="${W}" y1="${y(mx*f)}" y2="${y(mx*f)}" class="${f?'gr':'eje'}"/><text x="${L-6}" y="${y(mx*f)+4}" text-anchor="end">${M[m].v(mx*f)}</text>`;
 vs.forEach((q,i)=>{const x=L+i*w,k=ks[i],t=dec?DEC(k):k;if(!q.hay){const n=dec?0:INV[k];s+=`<rect class="ray" x="${x}" y="${T}" width="${w+.3}" height="${H-T-B}" data-tip="<b>${t}</b><br>${dec?'Sin años cargados todavía':`Sin cargar todavía: hay ${n} planos en el archivo`}"/>`}
  else{let a=0;const c=q.q.filter(z=>z[1]>0);c.forEach((z,j)=>{const y1=y(a+z[1]),y2=y(a),h=Math.max(1,y2-y1-(j?1:0)),r=j==c.length-1?Math.min(3,bw/3,h):0,X=x+(w-bw)/2;s+=`<path d="M${X},${y1+h}V${y1+r}q0,${-r} ${r},${-r}h${bw-2*r}q${r},0 ${r},${r}V${y1+h}Z" fill="${tinta(z[2],cual)}"/>`;a+=z[1]});
   s+=`<rect class="toca" x="${x}" y="${T}" width="${w}" height="${H-T-B}" ${marca(String(t),q.l)} data-tip="<b>${t}</b><br>${q.v==null?'Sin dato':`${M[m].t}: ${M[m].v(q.v)}`}${dec&&M[m].add?' por año cargado':''}${filasPila(q.q,m)}${dec?`<br>${ny(k)} de ${tot(k)} años cargados`:''}"/>`}
  if(dec){s+=`<text x="${x+w/2}" y="${H-B+15}" text-anchor="middle">${W<520?"'"+String(k).slice(2):DEC(k)}</text><text class="ch" x="${x+w/2}" y="${H-B+29}" text-anchor="middle">${W<520?`${ny(k)}/${tot(k)}`:`${ny(k)} de ${tot(k)} años`}</text>`}else if(!(k%(w<9&&W<700?10:5))||ks.length<13)s+=`<text x="${x+w/2}" y="${H-5}" text-anchor="middle">${k}</text>`});
 return`<svg viewBox="0 0 ${W} ${H}" width="${W}" height="${H}" role="img" aria-label="${M[m].t} por ${D[S.por].t.toLowerCase()}">${s}</svg>`}
function filasDe(){const g=grupos(V,S.por),o=D[S.por].o;let k=[...g.keys()];if(o)k=o.filter(x=>g.has(x));else if(S.por=='anio'||S.por=='dec')k.sort((a,b)=>a-b);else k.sort((a,b)=>(M[S.ma].f(g.get(b))??-1)-(M[S.ma].f(g.get(a))??-1));let r=k.map(x=>({t:String((D[S.por].n||String)(x)),l:g.get(x)}));if(S.por=='prof'&&r.length>16&&S.ver=='g'){const n=r.length-15,l=r.slice(15).flatMap(x=>x.l);r=r.slice(0,15);if(M[S.ma].add)r.push({t:`Otros ${n}`,l})}return r}
function barrasH(m,cual,F){const mx=Math.max(...F.map(f=>M[m].f(f.l)||0))||1;return`<div class="bh">${F.map(f=>{const v=M[m].f(f.l),q=pila(f.l,m);return`<div class="bf toca" ${marca(f.t,f.l)} data-tip="<b>${esc(f.t)}</b><br>${v==null?'Sin dato':`${M[m].t}: ${M[m].v(v)}`}${filasPila(q,m)}<br>${nf(f.l.length)} ${f.l.length==1?'plano':'planos'}"><span>${esc(f.t)}</span><div>${v?q.map(z=>`<i style="width:${z[1]/mx*100}%;background:${tinta(z[2],cual)}"></i>`).join(''):''}</div><b>${v==null?'sin dato':M[m].v(v)}</b></div>`}).join('')}</div>`}
const ms=()=>[S.ma,...(S.mb&&S.mb!=S.ma?[S.mb]:[])];
function hTabla(F){return`<div class="corre"><table class="tt"><tr><th>${D[S.por].t}</th><th class="num">Planos</th>${ms().filter(m=>m!='n').map(m=>`<th class="num">${M[m].t}</th>`).join('')}</tr>${F.map(f=>`<tr><td>${esc(f.t)}</td><td class="num">${nf(f.l.length)}</td>${ms().filter(m=>m!='n').map(m=>`<td class="num">${M[m].f(f.l)==null?'':M[m].v(M[m].f(f.l))}</td>`).join('')}</tr>`).join('')}</table></div>`}
function comparar(){const F=filasDe(),t=S.por=='anio'||S.por=='dec',C=['a','b'];let h='';if(!V.length)h='<p class="nota">Ningún plano cumple con esos filtros.</p>';else if(S.ver=='t')h=hTabla(F);else h=`${ms().some(m=>M[m].add)?ley():''}<div class="${t?'uno':'dos'}">${ms().map((m,i)=>`<figure><figcaption>${M[m].t}${S.por=='dec'&&M[m].add?', promedio por año cargado':''}</figcaption>${t?columnas(m,C[i]):barrasH(m,C[i],F)}</figure>`).join('')}</div>${t?'<p class="nota"><i class="ray2"></i> Años que todavía no están cargados. No quiere decir que no haya habido mensuras.</p>':''}`;
 const no=[...new Set(ms().map(m=>M[m].nota).filter(Boolean))];if(S.sep&&ms().some(m=>!M[m].add))no.push('Los promedios y porcentajes no se separan en colores porque no se pueden sumar.');if(S.por=='prof'&&S.ver=='g'&&F.length>14)no.push('Se ven los 15 primeros; en la tabla están todos.');
 $('#gC').innerHTML=h+(no.length?`<p class="nota">${no.join(' ')}</p>`:'')}

/* ---------- mapas fijos ---------- */
let P0,PLA={},CIP={};const KX=Math.cos(34.45*Math.PI/180),pr=c=>[((c[0]-P0[0])*KX*P0[2]).toFixed(1),((P0[1]-c[1])*P0[2]).toFixed(1)],tra=g=>(g.type=='Polygon'?[g.coordinates]:g.coordinates).map(p=>p.map(r=>'M'+r.map(c=>pr(c).join()).join('L')+'Z').join('')).join('');
function preparar(){prep=true;LL=new Set(todos());INV=ANIOS.inventario;Y0=Math.min(...Object.keys(INV));Y1=Math.max(...Object.keys(INV));S.d=S.d||Y0;S.h=S.h||Y1;
 const c=Object.entries(CIRC).filter(([k])=>!k.includes(' ')).flatMap(([,v])=>v.g.flatMap(p=>p[0]));const xs=c.map(q=>q[0]),ys=c.map(q=>q[1]);P0=[Math.min(...xs),Math.max(...ys),1];P0[2]=6000/((Math.max(...xs)-P0[0])*KX);CAJA.p=[-80,-80,6160,(P0[1]-Math.min(...ys))*P0[2]+160];
 const u=Object.entries(CIRC).filter(([k])=>k.startsWith('I ')&&k!='I F').flatMap(([,v])=>v.g.flatMap(p=>p[0])).map(pr),ux=u.map(q=>+q[0]),uy=u.map(q=>+q[1]),a=Math.min(...ux),b=Math.min(...uy);CAJA.u=[a-15,b-15,Math.max(...ux)-a+30,Math.max(...uy)-b+30];
 for(const[k,v]of Object.entries(CIRC)){CIP[k]=tra({type:'MultiPolygon',coordinates:v.g});const p=turf.polygon(v.g.slice().sort((a,b)=>turf.area(turf.polygon(b))-turf.area(turf.polygon(a)))[0]);const q=turf.centroid(p);v.c=pr((turf.booleanPointInPolygon(q,p)?q:turf.pointOnFeature(p)).geometry.coordinates)}
 for(const f of MENS)if(/Polygon/.test(f.geometry.type))PLA[f.id]=tra(f.geometry)}
const CAJA={},vb=z=>CAJA[z].map(x=>Math.round(x)).join(' ');
function cortesDe(v){v=v.filter(x=>x>0).sort((a,b)=>a-b);const r=x=>{const p=10**(Math.floor(Math.log10(x))-1);return Math.round(x/p)*p};return[...new Set([.2,.4,.6,.8].map(q=>r(v[Math.min(v.length-1,Math.floor(q*v.length))])))].filter(c=>c>v[0]&&c<=v.at(-1))}
const nivel=(v,c)=>{const i=c.filter(x=>v>=x).length;return c.length?Math.round(i/c.length*4):2};
function leyR(c,vs,m,cual){const v=vs.filter(x=>x>0),f=M[m].v;if(!v.length)return'';const lim=[Math.min(...v),...c],r=lim.map((x,i)=>[i<lim.length-1?f==ent?lim[i+1]-1<=x?f(x):`${f(x)} a ${f(lim[i+1]-1)}`:`${f(x)} a menos de ${f(lim[i+1])}`:c.length?`${f(x)} o más`:f(x),nivel(x,c)]);return`<p class="ley">${r.map(([t,n])=>`<span><i style="background:var(--${cual}${n})"></i>${t}</span>`).join('')}<span><i class="nada"></i>sin planos</span></p>`}
function mapaValor(m,cual){const cg=grupos(V,'circ'),sg=grupos(V,'secc'),val={};for(const k of ROM)val[k]=cg.has(k)?M[m].f(cg.get(k)):null;for(const k of D.secc.o)val['I '+k]=sg.has(k)?M[m].f(sg.get(k)):null;const cp=cortesDe(ROM.map(k=>val[k])),cu=cortesDe(D.secc.o.map(k=>val['I '+k])),dib=(ks,c,z,fs)=>`<svg viewBox="${vb(z)}" role="img" aria-label="${M[m].t}">${ks.map(k=>{const l=z=='p'?cg.get(k)||[]:sg.get(k.slice(2))||[],t=z=='p'?'Circ. '+k:'Circ. I, Sección '+k.slice(2);return`<path d="${CIP[k]}" class="zona toca" style="${val[k]?`fill:var(--${cual}${nivel(val[k],c)})`:''}" ${marca(t,l)} data-tip="<b>${t}</b><br>${val[k]==null?'Sin planos cargados':`${M[m].t}: ${M[m].v(val[k])}`}<br>${nf(l.length)} ${l.length==1?'plano':'planos'}"/>`}).join('')}${ks.map(k=>`<text x="${CIRC[k].c[0]}" y="${CIRC[k].c[1]}" style="font-size:${fs}px" class="halo">${k.replace('I ','')}</text>`).join('')}</svg>`;
 return`<figure><figcaption>${M[m].t}</figcaption><div class="par"><div><small>Todo el partido, por circunscripción</small>${dib(ROM,cp,'p',190)}${leyR(cp,ROM.map(k=>val[k]),m,cual)}</div><div><small>Planta urbana y quintas (Circ. I), por sección</small>${dib(D.secc.o.map(k=>'I '+k),cu,'u',CAJA.u[2]*.05)}${leyR(cu,D.secc.o.map(k=>val['I '+k]),m,cual)}</div></div></figure>`}
function mapas(){$('#gM').innerHTML=V.length?ms().map((m,i)=>mapaValor(m,i?'b':'a')).join(''):'<p class="nota">Ningún plano cumple con esos filtros.</p>'}
function chicos(){const g=grupos(V.filter(p=>PLA[p.id]),S.mul),o=S.mul=='clase'?clases:D[S.mul].o||[...g.keys()].sort((a,b)=>typeof a=='number'?a-b:String(a).localeCompare(b)),z=S.zona;$('#gP').innerHTML=o.filter(k=>g.has(k)).map(k=>{const l=g.get(k),t=String((D[S.mul].n||String)(k)),n=S.mul=='dec'?[...LL].filter(y=>Math.floor(y/10)*10==k).length:0;return`<figure class="toca" ${marca(t,l)}><figcaption>${esc(t)} <span>${nf(l.length)} ${l.length==1?'plano':'planos'}${n?`, ${n} de ${Math.min(10,Y1-k+1)-Math.max(0,Y0-k)} años cargados`:''}</span></figcaption><svg viewBox="${vb(z)}" role="img" aria-label="${esc(t)}: ${l.length} planos">${(z=='p'?ROM:D.secc.o.map(k=>'I '+k)).map(k=>`<path d="${CIP[k]}" class="fondo"/>`).join('')}<path d="${l.map(p=>PLA[p.id]).join('')}" class="pl"/></svg></figure>`}).join('')}

/* ---------- circunscripción por año ---------- */
function calor(){const m=S.m2,ks=[];for(let y=S.d;y<=S.h;y++)ks.push(y);const g=new Map();for(const p of V){const k=p._circ+p.anio;g.has(k)?g.get(k).push(p):g.set(k,[p])}const vs=[...g].map(([,l])=>M[m].f(l)),c=cortesDe(vs),W=Math.max(700,$('.an').clientWidth-34),L=70,w=(W-L)/ks.length,h=19;let s='';
 ks.forEach((y,i)=>{if(!LL.has(y))s+=`<rect class="ray" x="${L+i*w}" y="0" width="${w+.3}" height="${h*16}" data-tip="<b>${y}</b><br>Sin cargar todavía: hay ${INV[y]} planos en el archivo"/>`;if(!(y%5)||ks.length<16)s+=`<text x="${L+i*w+w/2}" y="${h*16+15}" text-anchor="middle">${y}</text>`});
 ROM.forEach((r,j)=>{s+=`<text x="${L-8}" y="${j*h+14}" text-anchor="end">Circ. ${r}</text><line class="gr" x1="${L}" x2="${W}" y1="${(j+1)*h}" y2="${(j+1)*h}"/>`;ks.forEach((y,i)=>{const l=g.get(r+y);if(!l)return;const v=M[m].f(l);s+=`<rect class="toca" x="${L+i*w+.75}" y="${j*h+1}" width="${Math.max(1,w-1.5)}" height="${h-2}" rx="1.5" style="fill:${v?`var(--a${nivel(v,c)})`:'none'}" ${marca(`Circ. ${r}, ${y}`,l)} data-tip="<b>Circ. ${r}, ${y}</b><br>${M[m].t}: ${v==null?'sin dato':M[m].v(v)}<br>${l.length} ${l.length==1?'plano':'planos'}"/>`})});
 $('#gH').innerHTML=`<div class="corre"><svg viewBox="0 0 ${W} ${h*16+20}" width="${W}" height="${h*16+20}" role="img" aria-label="${M[m].t} por circunscripción y año">${s}</svg></div>${leyR(c,vs,m,'a')}<p class="nota"><i class="ray2"></i> Años sin cargar todavía. Un casillero vacío sobre fondo liso es un año cargado sin planos en esa circunscripción.</p>`}

/* ---------- divisiones ---------- */
let todasDiv=false;function divisiones(){const d=V.filter(p=>p.tipo=='División'&&p.lotes>1&&p.parcelas_2024).sort((a,b)=>(b.parcelas_2024-b.lotes)-(a.parcelas_2024-a.lotes)),v=todasDiv?d:d.slice(0,12),ig=d.filter(p=>p.parcelas_2024==p.lotes).length,ma=d.filter(p=>p.parcelas_2024>p.lotes).length;
 $('#gD').innerHTML=d.length?`<p>De ${nf(d.length)} divisiones en dos o más lotes, en ${nf(ma)} hay hoy más parcelas que lotes creó el plano, en ${nf(ig)} hay la misma cantidad y en ${nf(d.length-ma-ig)} hay menos.</p><div class="corre"><table class="tt"><tr><th>Plano</th><th>Lugar</th><th class="num">Lotes que creó</th><th class="num">Parcelas 2024</th></tr>${v.map(p=>`<tr><td><a href="#" data-id="${p.id}">${p.id}</a></td><td>${esc(p.lugar)}</td><td class="num">${nf(p.lotes)}</td><td class="num">${nf(p.parcelas_2024)}</td></tr>`).join('')}</table></div>${d.length>12?`<button data-b="div">${todasDiv?'Ver solo las 12 primeras':`Ver las ${nf(d.length)}`}</button>`:''}`:'<p class="nota">No hay divisiones con esos filtros.</p>'}

/* ---------- pantalla ---------- */
function cifras(){const inv=Object.entries(INV).filter(([y])=>+y>=S.d&&+y<=S.h),car=inv.filter(([y])=>LL.has(+y)),c=(v,t)=>`<div><b>${v}</b><span>${t}</span></div>`;
 $('#cif').innerHTML=c(nf(V.length),V.length==1?'plano':'planos')+c(area(M.sup.f(V)),'medidas en total')+c(nf(M.lot.f(V)),'lotes creados')+c(area(M.via.f(V)),'para rutas, calles y ochavas')+c(V.length?pct(M.fir.f(V)):'sin dato','con ubicación firme');
 $('#avance').textContent=`Están cargados ${car.length} de los ${inv.length} años de este período. En el archivo hay ${nf(suma(inv,x=>x[1]))} planos y faltan cargar ${nf(suma(inv.filter(([y])=>!LL.has(+y)),x=>x[1]))}: los totales van a crecer.`}
function calcular(){V=PLANOS.filter(p=>p.anio>=S.d&&p.anio<=S.h&&(!S.circ||p._circ==S.circ)&&(!S.clase||p._clase==S.clase)&&(!S.amb||p._amb==S.amb))}
function todo(){GR={};nG=0;calcular();cifras();comparar();mapas();chicos();calor();divisiones()}
const ops=o=>Object.entries(o).map(([k,v])=>[k,v.t]);
window.pintarAnalisis=()=>{if(!prep){preparar();const ys=Object.keys(INV).map(Number),falt=ANIOS.anios.filter(a=>a.faltan?.length);
 A.innerHTML=`<div class="an"><div class="cab"><h2>Análisis de las mensuras</h2><p id="avance"></p></div>
 <div class="fila2">${sel('d','Desde',ys.map(y=>[y,y]))}${sel('h','Hasta',ys.map(y=>[y,y]))}${sel('circ','Circunscripción',ROM.map(c=>[c,'Circ. '+c]),'Todas')}${sel('clase','Objeto',clases.map(c=>[c,c]),'Todos')}${sel('amb','Zona',SEP.amb.map(c=>[c,c]),'Todo el partido')}<button data-b="mapa">Ver estos planos en el mapa</button></div>
 <div id="cif"></div>
 <section><h3>Elegir y comparar</h3><div class="fila2">${sel('ma','Qué ver',ops(M))}${sel('mb','Comparar con',ops(M),'Nada')}${sel('por','Agrupado por',ops(D))}${sel('sep','Separado en colores por',[['clase','Objeto'],['amb','Planta urbana o campo'],['cert','Certeza']],'Nada')}<div class="seg"><button data-ver="g" class="on">Gráfico</button><button data-ver="t">Tabla</button></div><button data-b="csv">Bajar en CSV</button></div><div id="gC"></div></section>
 <section><h3>En el mapa</h3><p class="nota">Lo elegido arriba, por circunscripción y por sección. Tocá una zona para ver sus planos en el mapa dinámico.</p><div id="gM"></div></section>
 <section><h3>Dónde está cada plano</h3><div class="fila2">${sel('mul','Un mapa por cada',[['clase','Objeto'],['dec','Década'],['tam','Tamaño'],['cert','Certeza']])}${sel('zona','Mostrar',[['p','Todo el partido'],['u','Planta urbana y quintas']])}</div><div id="gP"></div></section>
 <section><h3>Cada circunscripción, año por año</h3><div class="fila2">${sel('m2','Qué ver',ops(M))}</div><div id="gH"></div></section>
 <section><h3>Qué pasó con las divisiones</h3><div id="gD"></div></section>
 ${falt.length?`<section><details><summary>Planos que faltan en la carpeta de Geodesia</summary>${falt.map(a=>`<p><b>${a.anio}</b>: ${a.faltan.map(n=>`94-${n}-${a.anio}`).join(', ')}</p>`).join('')}</details></section>`:''}</div>`;
 A.append(Object.assign(document.createElement('div'),{id:'tip',hidden:true}))}todo()};
A.addEventListener('change',e=>{const k=e.target.dataset.s;if(!k)return;S[k]=k=='d'||k=='h'?+e.target.value:e.target.value;if(S.d>S.h){S[k=='d'?'h':'d']=S[k];$(`[data-s=${k=='d'?'h':'d'}]`).value=S[k]}
 if(['d','h','circ','clase','amb'].includes(k))todo();else if(k=='mul'||k=='zona')chicos();else if(k=='m2')calor();else{comparar();if(k=='ma'||k=='mb')mapas()}});
A.addEventListener('click',e=>{const t=e.target,b=t.dataset.b;if(t.dataset.id){e.preventDefault();return verPlano(t.dataset.id)}if(t.dataset.ver){S.ver=t.dataset.ver;t.parentNode.querySelectorAll('button').forEach(x=>x.classList.toggle('on',x==t));return comparar()}
 if(b=='div'){todasDiv=!todasDiv;return divisiones()}if(b=='mapa')return V.length?verSolo('Elegidos en Análisis',V):0;
 if(b=='csv'){const v=S.ver;S.ver='t';const F=filasDe();S.ver=v;const c=x=>x==null?'':typeof x=='number'?String(Math.round(x*100)/100).replace('.',','):/[;"]/.test(x)?`"${x.replace(/"/g,'""')}"`:x,u=m=>M[m].v==area?' (m²)':'';return baja(new Blob(['\ufeff'+[[D[S.por].t,'Planos',...ms().filter(m=>m!='n').map(m=>M[m].t+u(m))],...F.map(f=>[f.t,f.l.length,...ms().filter(m=>m!='n').map(m=>M[m].f(f.l))])].map(r=>r.map(c).join(';')).join('\r\n')],{type:'text/csv'}),'mensuras_por_'+S.por+'.csv')}
 const g=t.closest('[data-gr]');if(g&&!(matchMedia('(hover:none)').matches&&tocado!=g)){const q=GR[g.dataset.gr];tip(null);verSolo(q.t,q.l)}else if(g){tocado=g}});
let tocado=null;const tip=(e,h)=>{const t=$('#tip');if(!t)return;t.hidden=!h;if(!h)return;t.innerHTML=h;const r=t.getBoundingClientRect();t.style.left=Math.max(6,Math.min(innerWidth-r.width-8,e.clientX+14))+'px';t.style.top=(e.clientY+r.height+22>innerHeight?e.clientY-r.height-12:e.clientY+16)+'px'};
A.addEventListener('pointermove',e=>{const t=e.target.closest?.('[data-tip]');tip(e,t?t.dataset.tip+(t.dataset.gr?`<br><small>${matchMedia('(hover:none)').matches?'Tocá otra vez':'Un clic'} para verlos en el mapa</small>`:''):null)});A.addEventListener('pointerdown',e=>{if(e.pointerType=='touch'){const t=e.target.closest('[data-tip]');tip(e,t?t.dataset.tip+(t.dataset.gr?'<br><small>Tocá otra vez para verlos en el mapa</small>':''):null)}});A.addEventListener('pointerleave',()=>tip(null));A.addEventListener('scroll',()=>tip(null));
let tr,an=innerWidth;addEventListener('resize',()=>{if(innerWidth==an)return;an=innerWidth;clearTimeout(tr);tr=setTimeout(()=>{if(document.body.dataset.vista=='analisis'&&prep)todo()},200)});
if(document.body.dataset.vista=='analisis'&&window.__listo)pintarAnalisis();
})();
