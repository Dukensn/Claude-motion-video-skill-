// calculateur : mêmes calculs que le fichier Excel
(()=>{
const F=document.querySelector('form[data-cle=calculateur]'),{nombre,beau,garde,maj}=window.outils,$=(s,r=document)=>r.querySelector(s),$$=(s,r=document)=>[...r.querySelectorAll(s)];
const MOIS=['Septembre','Octobre','Novembre','Décembre','Janvier','Février','Mars','Avril','Mai','Juin','Juillet','Août'];
const el=k=>F.elements[k],v=k=>{const x=nombre(el(k)?.value);return Number.isNaN(x)||x<0?0:x||0},plein=k=>{const x=nombre(el(k).value);return x!==null&&!Number.isNaN(x)};
let R=null;
function calcule(){
 const av=el('ver').value=='Avec étage',m={av,mon:el('mon').value};
 m.e1=0;m.e2=0;for(let i=0;el('c1.'+i);i++){m.e1+=v('c1.'+i);if(av)m.e2+=v('c2.'+i)}
 m.marge=v('marge')||1;m.t1=m.e1*m.marge;m.t2=m.e2*m.marge;
 m.acquis=0;m.promis=0;for(let i=0;i<7;i++){const e=el('e'+i).value;if(e=='Acquis')m.acquis+=v('m'+i);if(e=='Promis')m.promis+=v('m'+i)}
 m.manque=Math.max(0,m.t1-m.acquis);
 const sal=y=>[0,1,2,3,4,5].reduce((a,i)=>a+v('s'+i)*v(`p${i}.${y}`),0),aut=[0,1,2,3,4,5,6].reduce((a,i)=>a+v('a'+i),0),pret=v('a7');
 m.salMois=sal(0);m.autMois=aut+pret;const imp=Math.min(1,v('imp10')/10),H=v('hausse')/100,fr=v('frais')/100;let cum=0;
 m.an=[0,1,2,3,4,5].map(y=>{const hf=y>=4?1+fr:1,hd=(1+H)**y,cm=v('cm.'+y),cf=av?v('cf.'+y):0,n=v('el.'+y);
  const a={y,cm,cf,n,places:cm*v('mat')+cf*v('fon'),pers:[0,1,2,3,4,5].reduce((s,i)=>s+v(`p${i}.${y}`),0)};
  a.ins=n*v('insc')*hf;a.sco=n*v('scol')*v('mois')*hf;a.au=n*v('autres');a.entre=(a.ins+a.sco+a.au)*(1-imp);
  a.sal=sal(y)*v('msal')*hd;a.dep=(aut*hd+pret)*12;a.sort=a.sal+a.dep;a.gain=a.entre-a.sort;a.rap=n?a.entre/n:0;a.min=a.rap?Math.ceil(a.sort/a.rap-1e-9):0;cum+=a.gain;a.cum=cum;
  a.dit=n>a.places?'Plus d’élèves que de places':n>153?'Accord du ministère à demander':cm+cf>(av?4:3)?'L’étage doit être prêt':'';return a});
 let c=v('res');m.caisse=MOIS.map((_,i)=>{const e=((i?0:m.an[0].ins+m.an[0].au)+(i<v('mois')?v('el.0')*v('scol'):0))*(1-imp),s=m.an[0].sort/12;c+=e-s;return{e,s,c}});m.bas=Math.min(...m.caisse.map(x=>x.c));m.mbas=MOIS[m.caisse.findIndex(x=>x.c==m.bas)];
 // ce qui manque pour calculer
 m.manqueSal=[];if(!m.salMois)m.manqueSal.push(['l’équipe et les salaires',1]);if(!v('msal'))m.manqueSal.push(['les mois de salaire',1]);
 m.manqueFam=[];if(!v('el.0'))m.manqueFam.push(['les élèves attendus',2]);if(!v('scol'))m.manqueFam.push(['la scolarité',2]);if(!v('mois'))m.manqueFam.push(['les mois payés',2]);
 return m}
const g=(n,m)=>beau(Math.round(n))+(m.mon=='Dollars'?' dollars':' gourdes');
const phrases=m=>{const L=[],a=m.an[0],faut=x=>`Pour ce calcul, il faut encore ${x.map(z=>z[0]).join(', ').replace(/, ([^,]*)$/,' et $1')}.`,va=x=>x[0][1];
 L.push(!m.e1&&!m.e2?{t:'Montant à trouver pour construire',p:'Écrivez vos prix de construction.',va:0}:{t:m.av&&m.e2?'À trouver pour le rez-de-chaussée':'Montant à trouver pour construire',n:g(m.t1,m),p:`Les prix (${g(m.e1,m)}) × ${beau(m.marge,2)}, la marge de sécurité.`});
 if(m.e2)L.push({t:'À trouver pour l’étage',n:g(m.t2,m),p:m.e1?`Avec le rez-de-chaussée : ${g(m.t1+m.t2,m)}.`:'Écrivez aussi les prix du rez-de-chaussée.'});
 if(m.e1)L.push(m.manque>0?{t:'Il manque encore',n:g(m.manque,m),p:(m.acquis?`${g(m.acquis,m)} sont acquis. `:'Aucun argent acquis pour le moment. ')+(m.promis?`${g(m.promis,m)} sont promis. `:'')+'On commence un chantier avec de l’argent acquis.',c:'mal'}:{t:'L’argent est là',n:g(m.acquis,m),p:'L’argent acquis suffit pour '+(m.av?'le rez-de-chaussée.':'construire.'),c:'bien'});
 L.push(m.manqueSal.length?{t:'Dépenses de l’école, par an',p:faut(m.manqueSal),va:1}:{t:'Dépenses de l’école, par an',n:g(a.sort,m),p:`Salaires : ${g(a.sal,m)}. Le reste : ${g(a.dep,m)}.`});
 const X=[...m.manqueSal,...m.manqueFam];
 if(X.length){L.push({t:'Nombre d’élèves au minimum',p:faut(X),va:va(X)});return L}
 const ok=a.places>=a.min;L.push({t:'Nombre d’élèves au minimum',n:beau(a.min),p:!a.places?'Écrivez les classes ouvertes pour comparer avec les places.':ok?`Il y a assez de places : ${beau(a.places)}.`:`Il y a seulement ${beau(a.places)} places. Il faut changer le prix, les dépenses ou trouver une aide.`,c:!a.places?'':ok?'bien':'mal'});
 L.push(a.gain>=0?{t:'La première année, il reste',n:g(a.gain,m),p:`L’école gagne ${g(a.entre,m)} et dépense ${g(a.sort,m)}.`,c:'bien'}:{t:'La première année, il manque',n:g(-a.gain,m),p:`L’école gagne ${g(a.entre,m)} et dépense ${g(a.sort,m)}.`,c:'mal'});
 L.push(m.bas<0?{t:'Des mois sans argent',n:g(m.bas,m),p:`La caisse est au plus bas en ${m.mbas.toLowerCase()}. Il faut une réserve plus grande au départ.`,c:'mal'}:{t:'La caisse au plus bas',n:g(m.bas,m),p:`C’est en ${m.mbas.toLowerCase()}. L’école peut payer chaque mois.`,c:'bien'});
 return L};
const e=t=>String(t).replace(/[&<]/g,x=>({'&':'&amp;','<':'&lt;'}[x])),neg=x=>x<0?' neg':'';
function montre(){
 const m=R=calcule(),av=m.av;$$('[data-avec]',F).forEach(x=>x.hidden=!av);$$('[data-sans]',F).forEach(x=>x.hidden=av);$$('[data-e2]',F).forEach(x=>x.hidden=!av);
 $$('[data-e1]',F).forEach(x=>x.textContent=av?'Rez-de-chaussée':'Prix');$$('input[name^="c1."]',F).forEach(x=>x.placeholder=av?'Rez-de-ch.':'Prix');
 $$('.panneau[data-i="0"] .ligne.e2',F).forEach(x=>x.classList.toggle('un',!av));
 $('#t0').textContent=g(m.e1+m.e2,m);$('#t1').textContent=g(m.salMois+m.autMois,m);$('#t3').textContent=g(m.acquis,m);
 for(const k of['cm','cf','el','p0','p1','p2','p3','p4','p5']){const o=$(`[data-an=${k}]`),x=k=='cf'&&!av?0:v(k+'.0');o.textContent=x?beau(x):''}
 const a=m.an[0];$('#places').textContent=a.places?`Places dans ces classes : ${beau(a.places)}.`+(a.dit?' '+a.dit+'.':''):'';
 const w=[];if(v('scol')&&v('insc')>2*v('scol'))w.push('Inscription trop haute : la loi permet 2 mois de scolarité au plus en maternelle, 3 en fondamental.');if(v('imp10')>10)w.push('Sur 10 familles, on ne peut pas dépasser 10.');if(v('frais')>10)w.push('La loi limite la hausse des prix à 10 %.');$('#aprix').textContent=w.join(' ');
 let h='<div class="res">'+phrases(m).map(x=>`<div class="${x.c||''}"><p><b>${e(x.t)}</b></p>${x.n?`<output>${e(x.n)}</output>`:''}<p>${e(x.p)}</p>${x.n===undefined?`<p class="noprint" style="margin-top:10px"><button type="button" class="bouton clair" data-pas="${x.va}">Compléter</button></p>`:''}</div>`).join('')+'</div>';
 const pret=!m.manqueSal.length&&!m.manqueFam.length,Y=m.an.filter(a=>a.n);
 if(pret){if(Y.length>1)h+='<h3>Les années suivantes</h3><div class="defile"><table><tr><th scope="col">Année</th><th scope="col" class="n">Élèves</th><th scope="col" class="n">Minimum</th><th scope="col" class="n">Gagne</th><th scope="col" class="n">Dépense</th><th scope="col" class="n">Reste</th></tr>'+Y.map(a=>`<tr><td><b>Année ${a.y+1}</b>${a.dit?`<br><span class="non petit">${a.dit}</span>`:''}${a.pers?'':'<br><span class="non petit">Équipe à remplir</span>'}</td><td class="n">${beau(a.n)}</td><td class="n">${beau(a.min)}</td><td class="n">${beau(Math.round(a.entre))}</td><td class="n">${beau(Math.round(a.sort))}</td><td class="n${neg(a.gain)}">${beau(Math.round(a.gain))}</td></tr>`).join('')+'</table></div>';
  h+='<h3>La caisse, mois par mois, la première année</h3><table><tr><th scope="col">Mois</th><th scope="col" class="n">Entre</th><th scope="col" class="n">Sort</th><th scope="col" class="n">En caisse</th></tr>'+m.caisse.map((x,i)=>`<tr><td>${MOIS[i]}</td><td class="n">${beau(Math.round(x.e))}</td><td class="n">${beau(Math.round(x.s))}</td><td class="n${neg(x.c)}"><b>${beau(Math.round(x.c))}</b></td></tr>`).join('')+'</table>';
  if(!plein('imp10'))h+='<p class="gris">Le calcul suppose que toutes les familles paient. <button type="button" class="bouton clair noprint" data-pas="2">Changer</button></p>'}
 $('#resultat').innerHTML=h}
window.resumeTexte=()=>{const m=R;if(!m||(!m.e1&&!m.e2&&!m.salMois&&!v('el.0')&&!m.acquis&&!m.promis))return'';return[`Version : ${m.av?'avec étage':'sans étage'}`,...phrases(m).filter(x=>x.n).map(x=>`${x.t} : ${x.n}. ${x.p}`)].join('\n')};
let k=0;const va=i=>{k=i;$$('.panneau',F).forEach(p=>p.hidden=+p.dataset.i!=i);$$('.etapes button').forEach(b=>b.dataset.pas==i?b.setAttribute('aria-current','step'):b.removeAttribute('aria-current'))};
document.addEventListener('click',ev=>{const b=ev.target.closest('[data-pas]');if(b){va(+b.dataset.pas);const t=$(`.panneau[data-i="${k}"] h2`);t.focus({preventScroll:true});$('.etapes').scrollIntoView();return}
 const p=ev.target.closest('[data-p]');if(p){const i=$('input',p.parentNode),n=Math.max(0,Math.min(+i.dataset.max,(nombre(i.value)||0)+ +p.dataset.p));i.value=n||'';garde();maj()}});
F.addEventListener('change',ev=>{const i=ev.target,mx=i.dataset.max||(/^cm\./.test(i.name)?3:/^cf\./.test(i.name)?6:0);if(mx&&nombre(i.value)>+mx){i.value=mx;garde();maj()}});
$('#recopie').onclick=()=>{for(let i=0;i<6;i++)for(let y=1;y<6;y++)el(`p${i}.${y}`).value=el(`p${i}.0`).value;garde();maj()};
F.addEventListener('maj',montre);montre();va(0);window.calcule=calcule;
})();
