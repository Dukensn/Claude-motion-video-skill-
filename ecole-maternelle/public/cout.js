// estimation du coût (même modèle que documents/cout.py) et calcul d'un prêt
(()=>{
const F=document.querySelector('form[data-cle]'),{nombre,beau,garde,maj}=window.outils,$=s=>document.querySelector(s),v=k=>{const x=nombre(F.elements[k]?.value);return x>0?x:0};
if($('#pret-r')){const f=()=>{const m=v('pm'),t=v('pt')/100,n=Math.round(v('pn')),e=v('pe'),z=$('#pret-r');if(!m||!n){z.innerHTML='';return}
  const p=t?m*t/(1-(1+t)**-n):m/n;z.innerHTML=`<div class="total"><span>À payer par mois</span><output>${beau(Math.round(p))} gourdes</output></div><p>Au total, vous rendez ${beau(Math.round(p*n))} gourdes. Le prêt coûte donc <b>${beau(Math.round(p*n-m))} gourdes</b>.${t?` L’intérêt fait ${beau(t*1200,1)} % par an.`:''}</p>`+(e?`<p>Chaque élève paie <b>${beau(Math.round(p/e))} gourdes par mois</b> pour le prêt. Avec la moitié des élèves : ${beau(Math.round(p/Math.max(1,Math.floor(e/2))))} gourdes.</p>`:'')};
 F.addEventListener('maj',f);f();
 window.resumeTexte=()=>v('pm')&&v('pn')?'Prêt étudié : '+beau(v('pm'))+' gourdes sur '+beau(v('pn'))+' mois.\nÀ payer par mois : '+$('#pret-r output').textContent+'.\n'+[...document.querySelectorAll('#pret-r p')].map(x=>x.textContent).join('\n'):''}
if(!$('#cout'))return;
const D=JSON.parse($('#cout-data').textContent),NV=3;
const calc=()=>{const P={},pos=D.postes.map(()=>[0,1,2].map(()=>[0,0])),fam=[0,1,2].map(()=>({}));let n=0;for(const k in D.prix){const x=v('x.'+k),q=D.prix[k];P[k]=x?(n++,[x,x]):[q[2],q[3]]}
 for(const[po,,,q,r]of D.ouvrages)for(const h of[0,1]){const c={};if(Array.isArray(r))c[r[2]]=r[h];else for(const k in r){const f=D.prix[k][4];c[f]=(c[f]||0)+r[k]*P[k][h]}
  const s0=Object.values(c).reduce((a,b)=>a+b,0);if(!D.hors.includes(po))c.entr=s0*P.frais[h]/100;const s=s0+(c.entr||0);
  for(let i=0;i<NV;i++){pos[po][i][h]+=q[i]*s;for(const f in c)(fam[i][f]??=[0,0])[h]+=q[i]*c[f]}}return{pos,fam,n}};
const lire=()=>{const m=D.modes.find(x=>x[0]==F.elements.m.value),$d=F.elements.d.value=='d',R=calc(),un=$d?1000:100000,ro=x=>beau(Math.round(($d?x/D.dollar:x)/un)*un),mo=$d?'dollars':'gourdes';
 const S=L=>[0,1].map(h=>L.reduce((a,i)=>a+m[2].reduce((b,j)=>b+R.pos[i][j][h],0),0)),E=([a,b])=>ro(a)==ro(b)?ro(a):`${ro(a)} à ${ro(b)}`,T=S(D.postes.map((_,i)=>i));return{m,R,ro,mo,S,E,T,mid:(T[0]+T[1])/2,$d}};
const tab=(a,b,L,tot)=>`<table class="fiche"><tr><th scope="col">${a}</th><th scope="col">${b}</th></tr>${L.map((r,i)=>`<tr${tot&&i==L.length-1?' class="tot"':''}><td>${r[0]}</td><td data-l="${b}">${r[1]}</td></tr>`).join('')}</table>`;
let ouvert=[];
const montre=()=>{const x=lire(),{m,R,mo,S,E,T,mid,ro}=x;ouvert=[...document.querySelectorAll('#cout details')].map(d=>d.open);
 const bes=k=>m[2].reduce((a,j)=>a+D.ouvrages.reduce((s,o)=>s+(Array.isArray(o[4])?0:(o[4][k]||0)*o[3][j]),0),0),fam=D.fam.map(([k,l])=>[l,[0,1].map(h=>m[2].reduce((a,j)=>a+(R.fam[j][k]?.[h]||0),0))]),pc=y=>Math.round((y[1][0]+y[1][1])/2/mid*100);
 $('#cout').innerHTML=`<div class="res"><div><p><b>Coût probable</b></p><output>${E(T)}</output><p>${mo}, pour ${m[4]} classes et ${m[3]} places.${R.n?` ${R.n} de vos prix ${R.n>1?'sont utilisés':'est utilisé'}.`:''}</p></div><div class="bien"><p><b>À chercher, avec la marge</b></p><output>${ro(mid*1.5)}</output><p>${mo} : le milieu de l’estimation × 1,5, votre marge de sécurité.</p></div></div>
 <h2>Combien pour chaque étape ?</h2>${tab('Étape',mo[0].toUpperCase()+mo.slice(1),[...D.etapes.map(([n,L],i)=>[`${i+1}. ${n}`,E(S(L))]),['Total',E(T)]],1)}
 <p>Une place d’élève coûte ${beau(Math.round((x.$d?T[0]/D.dollar:T[0])/m[3]/10)*10)} à ${beau(Math.round((x.$d?T[1]/D.dollar:T[1])/m[3]/10)*10)} ${mo}.</p>
 <h2>Où va l’argent ?</h2>${tab('Sur 100 '+mo,'Part',fam.map(y=>[y[0],pc(y)]))}
 <p class="petit">Les portes, fenêtres, sanitaires et l’électricité sont comptés posés, dans les matériaux.</p>
 <details class="bloc"><summary>Voir chaque dépense</summary><div>${tab('Dépense',mo[0].toUpperCase()+mo.slice(1),D.postes.slice(0,-1).map((n,i)=>[n,S([i])]).filter(y=>y[1][1]).map(([n,s])=>{const f=w=>beau(Math.round((x.$d?w/D.dollar:w)/(x.$d?100:10000))*(x.$d?100:10000));return[n,`${f(s[0])} à ${f(s[1])}`]}))}</div></details>
 <details class="bloc"><summary>Voir les quantités à acheter</summary><div>${tab('Matériau ou travail','Quantité',[['ciment','sacs',10],['fer','kg',100],['bloc','blocs',100],['sable','m³',5],['gravier','m³',5],['boss','journées de boss',10],['ouvrier','journées d’ouvrier',10]].map(([k,u,r])=>[D.prix[k][0].split(',')[0].split(' (')[0],`environ ${beau(Math.round(bes(k)/r)*r)} ${u}`]))}<p class="petit">Ordre de grandeur, pertes comprises. L’ingénieur donnera les vraies quantités.</p></div></details>
 <p class="rang noprint"><button type="button" class="bouton jaune" id="vers">Mettre ces prix dans le calculateur</button></p><p id="versdit" role="status"></p>`;
 document.querySelectorAll('#cout details').forEach((d,i)=>d.open=!!ouvert[i]);let sur=0;
 $('#vers').onclick=e=>{let A={};try{A=JSON.parse(localStorage.getItem('ecole-calculateur'))||{}}catch{}
  if(Object.keys(A).some(k=>/^c[12]\./.test(k))&&Date.now()-sur>8000){sur=Date.now();$('#versdit').textContent='Le calculateur contient déjà des prix. Appuyez encore une fois pour les remplacer.';return}
  for(const k in A)if(/^c[12]\./.test(k))delete A[k];const y=lire(),sans=y.m[0]=='sans',u=y.$d?D.dollar:1,p=y.$d?100:5000,w=(i,j)=>Math.round((y.R.pos[i][j][0]+y.R.pos[i][j][1])/2/u/p)*p;
  A.ver=sans?'Sans étage':'Avec étage';A.mon=y.$d?'Dollars':'Gourdes';D.postes.forEach((_,i)=>{const a=w(i,sans?2:0),b=y.m[0]=='tout'?w(i,1):0;if(a)A['c1.'+i]=beau(a);if(b)A['c2.'+i]=beau(b)});
  try{localStorage.setItem('ecole-calculateur',JSON.stringify(A));$('#versdit').innerHTML='C’est fait. <a href="/calculateur.html">Ouvrir le calculateur</a>. Ce sont des estimations : remplacez-les par vos devis.'}catch{$('#versdit').textContent='Cet appareil ne permet pas de garder les prix.'}}};
window.resumeTexte=()=>{const{m,mo,E,S,T,mid,ro,R}=lire();return[`Version : ${m[1]} (${m[4]} classes, ${m[3]} places)`,`Coût probable : ${E(T)} ${mo}`,`À chercher avec la marge de 1,5 : ${ro(mid*1.5)} ${mo}`,'',...D.etapes.map(([n,L],i)=>`${i+1}. ${n} : ${E(S(L))}`),'',R.n?`${R.n} prix relevés à Léogâne.`:'Prix à vérifier à Léogâne. Ce n’est pas un devis.'].join('\n')};
F.addEventListener('maj',montre);montre();
})();
