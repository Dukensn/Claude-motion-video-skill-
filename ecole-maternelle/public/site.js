// menu, plein écran, réponses enregistrées sur le téléphone, envoi
(()=>{
const $=(s,r=document)=>r.querySelector(s),$$=(s,r=document)=>[...r.querySelectorAll(s)];
const bm=$('#menu'),nav=$('.haut nav');if(bm)bm.onclick=()=>{const o=nav.classList.toggle('ouvert');bm.setAttribute('aria-expanded',o);bm.textContent=o?'Fermer':'Menu'};
// sections : ouvrir celle du lien
const viser=()=>{const e=location.hash&&document.getElementById(decodeURIComponent(location.hash.slice(1)));if(e&&e.tagName=='DETAILS'){e.open=true;e.scrollIntoView()}};viser();addEventListener('hashchange',viser);
let avant=[];addEventListener('beforeprint',()=>{avant=$$('details').filter(d=>!d.open);avant.forEach(d=>d.open=true)});addEventListener('afterprint',()=>avant.forEach(d=>d.open=false));
// version avec / sans étage
const vb=$$('.choix [data-v]');if(vb.length){const voir=v=>{$$('[data-version]').forEach(s=>s.hidden=s.dataset.version!=v);vb.forEach(b=>b.setAttribute('aria-pressed',b.dataset.v==v))};
 vb.forEach(b=>b.onclick=()=>{voir(b.dataset.v);history.replaceState(null,'','#'+b.dataset.v)});const lire=()=>voir(location.hash=='#sans-etage'?'sans-etage':'avec-etage');lire();addEventListener('hashchange',lire)}
// image en plein écran
if($('.vue')){
 const d=document.createElement('dialog');d.id='grand';d.setAttribute('aria-label','Image en plein écran');
 d.innerHTML='<div class="bar"><p></p><button class="ferme" type="button">Fermer</button></div><div class="scene"><img alt="" draggable="false"></div><div class="bar bas"><button type="button" data-a="-1">Précédente</button><button type="button" data-z="0.6667" aria-label="Réduire">−</button><button type="button" data-z="1.5" aria-label="Agrandir">+</button><button type="button" data-a="1">Suivante</button><a download>Télécharger l’image</a></div>';
 document.body.append(d);const im=$('img',d),sc=$('.scene',d),P=new Map;let L=[],k=0,s=1,x=0,y=0,ouvert=false;
 const pose=()=>{const r=sc.getBoundingClientRect(),q=im.naturalWidth?Math.min(r.width/im.naturalWidth,r.height/im.naturalHeight):1,mx=Math.max(0,(im.naturalWidth*q*s-r.width)/2),my=Math.max(0,(im.naturalHeight*q*s-r.height)/2);x=Math.max(-mx,Math.min(mx,x));y=Math.max(-my,Math.min(my,y));im.style.transform=`translate(${x}px,${y}px) scale(${s})`};
 const zoom=(f,cx=0,cy=0)=>{const n=Math.max(1,Math.min(6,s*f));x=cx-(cx-x)*n/s;y=cy-(cy-y)*n/s;s=n;pose()};
 const montre=i=>{k=(i+L.length)%L.length;const a=L[k];s=1;x=y=0;im.src=a.href;im.alt=$('img',a).alt;$('p',d).innerHTML='';$('p',d).append(a.dataset.t);const m=document.createElement('small');m.textContent=(k+1)+' sur '+L.length;$('p',d).append(m);const dl=$('a',d);dl.href=a.href;dl.download=a.href.split('/').pop();pose()};
 im.onload=pose;addEventListener('resize',()=>ouvert&&pose());
 const ouvre=a=>{L=$$('.vue').filter(v=>v.offsetParent);montre(L.indexOf(a));d.showModal();ouvert=true;document.documentElement.style.overflow='hidden';history.pushState({vue:1},'')};
 const ferme=()=>{if(!ouvert)return;ouvert=false;d.close();document.documentElement.style.overflow='';im.removeAttribute('src');P.clear();L[k].focus({preventScroll:true});L[k].scrollIntoView({block:'nearest'})};
 const quitte=()=>history.state&&history.state.vue?history.back():ferme();
 addEventListener('popstate',ferme);d.addEventListener('cancel',e=>{e.preventDefault();quitte()});$('.ferme',d).onclick=quitte;
 $$('.vue').forEach(a=>a.onclick=e=>{e.preventDefault();ouvre(a)});
 $$('[data-a]',d).forEach(b=>b.onclick=()=>montre(k+ +b.dataset.a));$$('[data-z]',d).forEach(b=>b.onclick=()=>zoom(+b.dataset.z));
 d.onkeydown=e=>{if(e.key=='ArrowRight')montre(k+1);if(e.key=='ArrowLeft')montre(k-1);if(e.key=='+')zoom(1.5);if(e.key=='-')zoom(.6667)};
 const ctr=p=>{const r=sc.getBoundingClientRect();return[p.x-r.left-r.width/2,p.y-r.top-r.height/2]};let dep=null,tap=0,bouge=false;
 sc.onpointerdown=e=>{sc.setPointerCapture(e.pointerId);P.set(e.pointerId,{x:e.clientX,y:e.clientY});if(P.size==1){dep={x:e.clientX,y:e.clientY};bouge=false}else bouge=true};
 sc.onpointermove=e=>{const p=P.get(e.pointerId);if(!p)return;const n={x:e.clientX,y:e.clientY};if(P.size==2){const o=[...P].find(([i])=>i!=e.pointerId)[1],a=Math.hypot(p.x-o.x,p.y-o.y),b=Math.hypot(n.x-o.x,n.y-o.y);x+=(n.x-p.x)/2;y+=(n.y-p.y)/2;zoom(b/Math.max(a,1),...ctr({x:(n.x+o.x)/2,y:(n.y+o.y)/2}))}else if(s>1){x+=n.x-p.x;y+=n.y-p.y;pose()}P.set(e.pointerId,n);if(dep&&Math.hypot(n.x-dep.x,n.y-dep.y)>12)bouge=true};
 const fin=e=>{if(!P.delete(e.pointerId)||P.size)return;const dx=e.clientX-dep.x,dy=e.clientY-dep.y;if(e.type=='pointerup'&&s==1&&Math.abs(dx)>60&&Math.abs(dx)>2*Math.abs(dy))montre(k+(dx<0?1:-1));else if(!bouge){const t=Date.now();if(t-tap<350){s>1?(s=1,x=y=0,pose()):zoom(2.5,...ctr({x:e.clientX,y:e.clientY}));tap=0}else tap=t}};
 sc.onpointerup=fin;sc.onpointercancel=fin;sc.addEventListener('wheel',e=>{e.preventDefault();zoom(e.deltaY<0?1.2:1/1.2,...ctr({x:e.clientX,y:e.clientY}))},{passive:false})}
// nombres écrits comme on veut : 1500, 1 500, 1.500, 2,5
const nombre=t=>{t=String(t??'').replace(/[\s\u00a0\u202f]/g,'').replace(/(gourdes?|htg|g|usd|\$|%)$/i,'');if(!t)return null;if(/^-?\d{1,3}([.,]\d{3})+$/.test(t))t=t.replace(/[.,]/g,'');else if(/^-?\d{1,3}(,\d{3})+\.\d+$/.test(t))t=t.replace(/,/g,'');else if(/^-?\d{1,3}(\.\d{3})+,\d+$/.test(t))t=t.replace(/\./g,'').replace(',','.');else t=t.replace(',','.');return/^-?\d+(\.\d+)?$/.test(t)?+t:NaN};
const beau=(n,d=0)=>n.toLocaleString('fr-FR',{maximumFractionDigits:d}).replace(/[\u202f\u00a0]/g,'\u00a0');
// réponses
const F=$('form[data-cle]');
if(F){const cle='ecole-'+F.dataset.cle,ch=()=>$$('[name]',F);let D={};try{D=JSON.parse(localStorage.getItem(cle))||{}}catch{}
 const lisF=e=>e.type=='checkbox'?e.checked:e.type=='radio'?(e.checked?e.value:undefined):e.value;
 const mets=()=>ch().forEach(e=>{const v=D[e.name];if(e.type=='radio')e.checked=v===undefined?e.defaultChecked:v===e.value;else if(e.type=='checkbox')e.checked=v===undefined?e.defaultChecked:!!v;else e.value=v===undefined?e.defaultValue:v});
 const haut=e=>{if(e.tagName=='TEXTAREA'&&!CSS.supports('field-sizing','content')){e.style.height='auto';e.style.height=e.scrollHeight+4+'px'}};
 const garde=()=>{D={};ch().forEach(e=>{const v=lisF(e);if(v!==undefined&&v!==''&&v!==false||e.type=='checkbox'&&e.defaultChecked)D[e.name]=v});try{localStorage.setItem(cle,JSON.stringify(D))}catch{}};
 const totaux=()=>$$('table[data-tot]',F).forEach(t=>{const R=[...t.rows];$$('output[data-col]',t).forEach(o=>{let n=0,c=0,mal=false;R.forEach(r=>{const e=r.cells[+o.dataset.col]?.querySelector('input');if(!e)return;const v=nombre(e.value);if(Number.isNaN(v))mal=true;else if(v){n+=v;c++}});o.dataset.n=n;o.dataset.c=c;o.textContent=mal?'?':o.dataset.f=='c'?(c||''):(n?beau(n,2):'')});
  if(t.dataset.tot=='cal'){const m=[];for(let i=1;i<=6;i++){const o=$(`output[data-col="${i}"][data-f=s]`,t);if(+o.dataset.c>4)m.push(`Année ${i} : ${o.dataset.c} classes, l’étage doit être prêt.`);if(+o.dataset.n>153)m.push(`Année ${i} : plus de 153 élèves, il faut l’accord du ministère.`)}const z=$('#cal');if(z)z.textContent=m.join(' ')}});
 const fait=$('#fait'),compte=()=>{if(fait){const N=new Set($$('[data-num]',F).map(e=>e.dataset.num)),O=new Set($$('[data-num]',F).filter(e=>e.type=='radio'||e.type=='checkbox'?e.checked:e.value.trim()).map(e=>e.dataset.num));fait.textContent=O.size?`${O.size} ${O.size>1?'réponses':'réponse'} sur ${N.size}`:''}};
 const maj=()=>{totaux();compte();F.dispatchEvent(new Event('maj'))};
 mets();$$('textarea',F).forEach(haut);F.onsubmit=e=>e.preventDefault();F.oninput=e=>{haut(e.target);garde();maj()};
 F.addEventListener('change',e=>{const t=e.target;if(t.matches('[data-n]')){const v=nombre(t.value);const mauvais=Number.isNaN(v)||v<0;t.setAttribute('aria-invalid',mauvais);if(v!==null&&!mauvais){t.value=beau(v,2);garde();maj()}}});
 // texte à envoyer
 const texte=()=>{const S=[];let sec='',rg='';ch().forEach(e=>{let v=lisF(e);if(v===undefined||v===false||v==='')return;if(e.closest('[data-hors]'))return;if(e.type=='checkbox')v=e.dataset.v||'oui';v=String(v).trim();if(!v)return;const s=e.dataset.s||'',r=e.dataset.r||'',c=e.dataset.c||'';
   if(s&&s!=sec){S.push('','*'+s+'*');sec=s;rg=''}const val=(c?c+' : ':'')+v;if(r==rg&&r)S[S.length-1]+=(c?' ; ':', ')+val;else S.push((r?r+(/[?:]$/.test(r)?' ':' : '):'')+val);rg=r});
  const x=window.resumeTexte?window.resumeTexte():'';if(!S.length&&!x)return'';return'*'+F.dataset.titre+'*\n'+(S.join('\n')+(x?'\n\n'+x:'')).trim()};
 window.reponses={texte};const dit=t=>{const z=$('.dit');if(z)z.textContent=t};
 const vide=()=>{dit('Rien à envoyer pour le moment : écrivez d’abord une réponse.')};
 const copie=async t=>{try{await navigator.clipboard.writeText(t);return true}catch{const a=document.createElement('textarea');a.value=t;document.body.append(a);a.select();let o=false;try{o=document.execCommand('copy')}catch{}a.remove();return o}};
 const on=(i,f)=>{const b=document.getElementById(i);if(b)b.onclick=f};
 on('wa',async()=>{const t=texte();if(!t)return vide();const u='https://wa.me/?text='+encodeURIComponent(t);if(u.length>7000){if(navigator.share){try{await navigator.share({text:t})}catch{}return}const ok=await copie(t);dit(ok?'Le texte est long : il est copié. Ouvrez WhatsApp et collez-le.':'Le texte est trop long pour WhatsApp. Utilisez « Imprimer ou garder en PDF ».');return}dit('WhatsApp s’ouvre : choisissez la personne, puis envoyez.');window.open(u,'_blank','noopener')});
 on('copier',async()=>{const t=texte();if(!t)return vide();dit(await copie(t)?'Copié. Vous pouvez coller le texte dans un message.':'La copie n’a pas marché sur cet appareil.')});
 on('imprimer',()=>print());
 let sur=0;on('effacer',e=>{const b=e.currentTarget;if(Date.now()-sur>6000){sur=Date.now();b.textContent='Appuyez encore une fois pour tout effacer';setTimeout(()=>b.textContent='Effacer mes réponses',6000);return}sur=0;try{localStorage.removeItem(cle)}catch{}D={};ch().forEach(x=>{x.type=='radio'||x.type=='checkbox'?x.checked=x.defaultChecked:x.value=x.defaultValue});b.textContent='Effacer mes réponses';maj();dit('Vos réponses sont effacées.')});
 window.outils={nombre,beau,garde,maj};maj()}
})();
