"""Calculateur financier : toutes les cases jaunes sont a remplir, le reste se calcule."""
import sys,os
from openpyxl import Workbook
from openpyxl.styles import Font,PatternFill,Alignment,Border,Side
from openpyxl.worksheet.datavalidation import DataValidation
from openpyxl.formatting.rule import CellIsRule
from openpyxl.utils import get_column_letter as L
OUT=os.environ['SORTIE']+'/2-Calculateur-financier.xlsx'
wb=Workbook();F='Arial';N='#,##0;-#,##0;"-"';P='0%'
J=PatternFill('solid',fgColor='FFFF99');G=PatternFill('solid',fgColor='F4EFE8');li=Side(style='thin',color='D6CFC6');bk=Side(style='medium',color='1D1A17')
def sheet(n,w):
    s=wb.create_sheet(n);s.sheet_view.showGridLines=False
    for i,x in enumerate(w):s.column_dimensions[L(i+1)].width=x
    s.page_setup.orientation='landscape' if len(w)>5 else 'portrait';s.page_setup.paperSize=9;s.page_setup.fitToWidth=1;s.page_setup.fitToHeight=0;s.sheet_properties.pageSetUpPr.fitToPage=True
    return s
def c(s,a,v,b=0,sz=11,col='1D1A17',nf=None,fill=None,al=None,wrap=False,it=False):
    x=s[a];x.value=v;x.font=Font(name=F,bold=bool(b),size=sz,color=col,italic=it)
    if nf:x.number_format=nf
    if fill:x.fill=fill
    x.alignment=Alignment(horizontal=al,vertical='center',wrap_text=wrap);return x
def inp(s,a,v=None,nf=N,al='right'):
    x=c(s,a,v,col='0000FF',nf=nf,fill=J,al=al);x.border=Border(li,li,li,li);return x
def tit(s,t,sub):
    c(s,'A1',t,1,16);c(s,'A2',sub,col='5F5850')
def head(s,r,cols,k=1):
    for i,v in enumerate(cols):
        x=c(s,f'{L(k+i)}{r}',v,1,al='left' if i==0 else 'right',wrap=True);x.border=Border(bottom=bk)
def tot(s,r,a,b):
    for i in range(a,b+1):x=s.cell(r,i);x.font=Font(name=F,bold=True,size=11);x.border=Border(top=bk);x.fill=G
wb.remove(wb.active)
# ------------------------------------------------ 1 Choix
s=sheet('1 Choix',[52,20,58]);tit(s,'Calculateur financier de l’école','Projet d’école à Léogâne. Remplissez les cases jaunes ; tout le reste se calcule.')
c(s,'A3','Écrivez les nombres sans espace ni monnaie. Exemple : pour 1 500 gourdes, tapez 1500. Pour 20 %, tapez 20%.',col='5F5850')
head(s,5,['Nos choix','Réponse','Explication'])
R=[('Version du plan','Avec étage',None,'Choisir dans la liste : Avec étage ou Sans étage.'),('Monnaie','Gourdes',None,'Gourdes ou Dollars. La même partout.'),('Élèves par classe',26,N,'26 à 30 dans notre plan. Le ministère indique 25 en maternelle.'),('Marge de sécurité',1.5,'0.0','On cherche 1,5 fois le coût estimé.'),
('Prix de l’inscription, par enfant',None,N,'Une fois par an.'),('Prix de la scolarité, par mois et par enfant',None,N,'Regarder les prix des écoles voisines.'),('Mois payés par les familles',10,N,'De septembre à juin.'),('Autres gains, par enfant et par an',None,N,'Uniformes, livres : seulement ce qui reste après l’achat.'),
('Part des familles qui ne paient pas',.2,P,'Proposition : 2 familles sur 10. À corriger.'),('Mois de salaire par an',12,N,'12, ou 13 avec un mois de prime.'),('Hausse des dépenses, par an',None,P,'Demander l’avis d’un comptable.'),('Nouveaux frais en année 5',0,P,'La loi de 2017 semble limiter la hausse à 10 % après quatre ans. À confirmer.')]
for i,(a,v,nf,e) in enumerate(R):
    r=6+i;c(s,f'A{r}',a);inp(s,f'B{r}',v,nf or '@');c(s,f'C{r}',e,col='5F5850',wrap=True)
for r in range(5,29):s[f'C{r}'].alignment=Alignment(horizontal='left',vertical='center',wrap_text=True,indent=1)
d=DataValidation(type='list',formula1='"Avec étage,Sans étage"',allow_blank=False);d.showErrorMessage=True;d.error='Choisissez dans la liste.';s.add_data_validation(d);d.add('B6')
d=DataValidation(type='list',formula1='"Gourdes,Dollars"');s.add_data_validation(d);d.add('B7')
head(s,19,['Le résultat','','Ce que cela veut dire'])
V="'1 Choix'!"
Z=[('Montant à trouver pour l’étape 1',"='2 Construire'!C37",N,'=IF(B20=0,"Remplir la feuille 2 Construire.","Marge de sécurité comprise.")'),('Montant à trouver pour l’étape 2',"='2 Construire'!D37",N,'=IF(B6="Sans étage","Pas d’étape 2 sans étage.","L’étage, à ouvrir en année 2.")'),
('Argent acquis qui manque pour l’étape 1',"='6 Sources'!B17",N,'=IF(B20=0,"",IF(B22<=0,"L’argent de l’étape 1 est là.","On ne commence pas encore le chantier."))'),
('Élèves au minimum, année 1',"=IF('4 Six ans'!B19=0,0,'4 Six ans'!B21)",N,'=IF(\'4 Six ans\'!B19=0,"Remplir les prix et les salaires.",IF(B23<=\'4 Six ans\'!B7,"Il y a assez de places : "&\'4 Six ans\'!B7&".","Trop d’élèves pour "&\'4 Six ans\'!B7&" places : monter le prix, baisser les dépenses ou trouver une aide."))'),
('Gain ou perte, année 1',"='4 Six ans'!B18",N,'=IF(AND(\'4 Six ans\'!B13=0,\'4 Six ans\'!B17=0),"",IF(B24>=0,"L’école paie ses dépenses.","L’école perd de l’argent cette année-là."))'),
('Caisse la plus basse, année 1',"='5 Caisse'!B11",N,'=IF(B25<0,"Des mois sans argent : prévoir une réserve plus grande.","")')]
for i,(a,f,nf,e) in enumerate(Z):
    r=20+i;c(s,f'A{r}',a,1);c(s,f'B{r}',f,1,nf=nf,al='right',fill=G);c(s,f'C{r}',e,wrap=True)
c(s,'A27','Exemple de réponse bien écrite (nombres inventés) :',1);c(s,'A28','Prix de la scolarité, par mois et par enfant');c(s,'B28',1500,nf=N,al='right',it=True);c(s,'C28','Nombre seul, dans la monnaie choisie.',it=True,col='5F5850')
# ------------------------------------------------ 2 Construire
for r in range(19,29):s[f'C{r}'].alignment=Alignment(horizontal='left',vertical='center',wrap_text=True,indent=1)
s=sheet('2 Construire',[46,31,18,18,14]);tit(s,'Combien coûte l’école avant l’ouverture ?','Étape 1 : le rez-de-chaussée, ou tout le bâtiment. Étape 2 : l’étage. D = devis, P = promis, E = estimé.')
AV=V+'$B$6="Avec étage"'
def q(a,b):return f'=IF({AV},"{a}","{b}")'
head(s,4,['Ce qu’il faut payer','Quantité, bâtiment entier','Étape 1','Étape 2','D, P ou E'])
BL=[('A. Terrain et papiers',[('Terrain : achat, titre, notaire, arpentage','660 m²'),('Étude de sol',''),('Plans et calculs de l’ingénieur',q('610 m² bâtis','250 m² bâtis')),('Permis de construire',''),('Création de l’école, autorisation','')]),
('B. Construction',[('Préparation et fondations',q('305 m² au sol','250 m² au sol')),('Poteaux, poutres et dalles',q('749 m² de dalles','379 m² de dalles')),('Murs et crépissage',q('706 m² (une face)','322 m² (une face)')),('Étanchéité du toit',q('374 m²','379 m²')),('Escaliers et garde-corps',q('2 escaliers, 56 m de garde-corps','aucun')),('Portes et fenêtres',q('13 portes, 40 fenêtres','7 portes, 17 fenêtres')),('Eau, toilettes, citerne, fosse',q('12 WC, 11 lavabos','7 WC, 6 lavabos')),('Électricité',''),('Carrelage et peinture',q('552 m² de sol','225 m² de sol')),('Mur de clôture et portails','104 m'),('Cour, jeux, évacuation de la pluie','environ 300 m²')]),
('C. Meubles et matériel',[('Tables et chaises d’élèves',q('45 tables, 234 chaises','15 tables, 78 chaises')),('Tableaux, rangements, bureaux',q('9 classes','3 classes')),('Livres et jeux',''),('Direction, attente et réunion','3 pièces'),('Premiers secours et entretien',''),('Panneaux solaires ou groupe','')]),
('D. Préparer l’ouverture',[('Recrutement et formation',''),('Annonces aux familles',''),('Réserve : au moins 3 mois de dépenses','')])]
r=5;T=[]
dv=DataValidation(type='list',formula1='"D,P,E"');s.add_data_validation(dv)
for t,rows in BL:
    c(s,f'A{r}',t,1);r+=1;a=r
    for n,qt in rows:
        c(s,f'A{r}',n);c(s,f'B{r}',qt,col='5F5850',al='right');inp(s,f'C{r}');inp(s,f'D{r}');inp(s,f'E{r}',nf='@',al='center');dv.add(f'E{r}');r+=1
    s[f'A{r-1}'].border=Border()
    T.append((a,r-1))
su=lambda k:'='+'+'.join(f'SUM({k}{a}:{k}{b})' for a,b in T)
r=35;assert T[-1][1]<34,T
for i,(n,f1,f2) in enumerate([('Total estimé : A + B + C + D',su('C'),f'=IF({AV},{su("D")[1:]},0)'),('Marge de sécurité',f'=C35*({V}$B$9-1)',f'=D35*({V}$B$9-1)'),('MONTANT À TROUVER','=C35+C36','=D35+D36')]):
    c(s,f'A{r+i}',n);c(s,f'C{r+i}',f1,nf=N,al='right');c(s,f'D{r+i}',f2,nf=N,al='right');tot(s,r+i,1,5)
s.freeze_panes='A5'
# ------------------------------------------------ 3 Chaque mois
s=sheet('3 Chaque mois',[36,18,11,11,11,11,11,11]);tit(s,'Combien dépense-t-elle chaque mois ?','Écrire le salaire d’une personne. Le nombre de personnes suit la version choisie ; on peut le corriger.')
head(s,4,['Poste','Salaire par mois']+[f'Année {i}' for i in range(1,7)])
po=['Direction','Professeurs','Aides de maternelle','Secrétaire et caisse','Entretien','Gardien']
for i,n in enumerate(po):
    r=5+i;c(s,f'A{r}',n);inp(s,f'B{r}')
    for y in range(6):
        k=L(3+y);a=f'{k}{r}'
        if n=='Professeurs':c(s,a,f"='4 Six ans'!{L(2+y)}5",nf=N,al='right',col='008000')
        elif n=='Entretien':inp(s,a,f'=IF(AND({AV},{y+1}>1),2,1)')
        else:inp(s,a,3 if n.startswith('Aides') else 1)
r=11;c(s,f'A{r}','Personnes');c(s,f'A{r+1}','Salaires par mois')
for y in range(6):
    k=L(3+y);c(s,f'{k}11',f'=SUM({k}5:{k}10)',nf=N,al='right');c(s,f'{k}12',f'=SUMPRODUCT($B$5:$B$10,{k}5:{k}10)',nf=N,al='right')
tot(s,11,1,8);tot(s,12,1,8)
c(s,'A13','Repère : le salaire minimum serait de 1 000 gourdes par jour dans les écoles privées depuis mai 2026, soit 26 000 par mois sur 26 jours. À confirmer.',col='5F5850')
head(s,15,['Autres dépenses','Par mois'])
for i,n in enumerate(['Électricité, carburant','Eau','Téléphone et internet','Fournitures de classe','Produits de ménage','Petites réparations','Assurance, taxes, banque','Remboursement du prêt']):
    c(s,f'A{16+i}',n);inp(s,f'B{16+i}')
c(s,'A24','Total des autres dépenses');c(s,'B24','=SUM(B16:B23)',nf=N,al='right');tot(s,24,1,2)
c(s,'A25','Ces montants sont ceux de l’année 1. La hausse choisie en feuille 1 s’applique ensuite, sauf au prêt.',col='5F5850')
# ------------------------------------------------ 4 Six ans
s=sheet('4 Six ans',[42]+[15]*6);tit(s,'Les six premières années','Le remplissage est une proposition : une nouvelle école se remplit petit à petit.')
head(s,4,['']+[f'Année {i}' for i in range(1,7)])
lab={5:'Classes ouvertes',6:'Remplissage des classes',7:'Places',8:'Élèves inscrits',10:'Inscriptions',11:'Scolarité',12:'Autres gains',13:'Entrées, après les impayés',15:'Salaires sur l’année',16:'Autres dépenses sur l’année',17:'Dépenses de l’année',18:'GAIN OU PERTE',19:'Ce qu’un élève rapporte vraiment',21:'Élèves au minimum',22:'Gain ou perte cumulé'}
for r,n in lab.items():c(s,f'A{r}',n)
rem=[.7,.8,.9,.9,.9,.9]
for y in range(6):
    k=L(2+y);m=L(3+y);X=V+'$B$'
    hf=f'IF({y+1}>=5,1+{X}17,1)';hd=f'(1+{X}16)^{y}'
    f={5:f'=IF({AV},{4+y},3)',7:f'={k}5*{X}8',8:f'=ROUND({k}7*{k}6,0)',10:f'={k}8*{X}10*{hf}',11:f'={k}8*{X}11*{X}12*{hf}',12:f'={k}8*{X}13',13:f'=SUM({k}10:{k}12)*(1-{X}14)',
    15:f"='3 Chaque mois'!{m}12*{X}15*{hd}",16:f"=(SUM('3 Chaque mois'!$B$16:$B$22)*{hd}+'3 Chaque mois'!$B$23)*12",17:f'={k}15+{k}16',18:f'={k}13-{k}17',19:f'=IF({k}8=0,0,{k}13/{k}8)',21:f'=IF({k}19=0,0,ROUNDUP({k}17/{k}19,0))',22:f'={k}18' if y==0 else f'={L(1+y)}22+{k}18'}
    for r,v in f.items():c(s,f'{k}{r}',v,nf=N,al='right')
    inp(s,f'{k}6',rem[y],P)
for r in(8,13,17,18,21):tot(s,r,1,7)
red=Font(name=F,color='C00000',bold=True)
s.conditional_formatting.add('B18:G18',CellIsRule(operator='lessThan',formula=['0'],font=red));s.conditional_formatting.add('B22:G22',CellIsRule(operator='lessThan',formula=['0'],font=red))
c(s,'A24','Si « Élèves au minimum » dépasse « Places », l’école ne peut pas payer ses dépenses avec les frais seuls.',col='5F5850')
c(s,'A25','La construction n’est pas comptée ici : elle est payée avec l’argent des feuilles 2 et 6.',col='5F5850')
# ------------------------------------------------ 5 Caisse
s=sheet('5 Caisse',[34]+[11.5]*12);tit(s,'La caisse, mois par mois, la première année','Les familles paient l’inscription en septembre, puis la scolarité chaque mois payé.')
M=['Sept','Oct','Nov','Déc','Janv','Févr','Mars','Avr','Mai','Juin','Juil','Août'];head(s,4,['']+M)
c(s,'A5','Argent qui entre');c(s,'A6','Argent qui sort');c(s,'A7','Reste du mois');c(s,'A8','DANS LA CAISSE');c(s,'A10','Réserve au départ');c(s,'A11','Caisse la plus basse')
inp(s,'B10');c(s,'D10','Écrire la réserve prévue en feuille 2, partie D.',col='5F5850')
for i in range(12):
    k=L(2+i)
    a=f"('4 Six ans'!$B$10+'4 Six ans'!$B$12)" if i==0 else '0'
    c(s,f'{k}5',f"=({a}+IF({i+1}<={V}$B$12,'4 Six ans'!$B$8*{V}$B$11,0))*(1-{V}$B$14)",nf=N,al='right')
    c(s,f'{k}6',"='4 Six ans'!$B$17/12",nf=N,al='right');c(s,f'{k}7',f'={k}5-{k}6',nf=N,al='right');c(s,f'{k}8',(f'=$B$10+{k}7' if i==0 else f'={L(1+i)}8+{k}7'),nf=N,al='right')
tot(s,8,1,13);c(s,'B11','=MIN(B8:M8)',1,nf=N,al='right',fill=G)
s.conditional_formatting.add('B8:M8',CellIsRule(operator='lessThan',formula=['0'],font=red));s.conditional_formatting.add('B11',CellIsRule(operator='lessThan',formula=['0'],font=red))
# ------------------------------------------------ 6 Sources
s=sheet('6 Sources',[44,20,18,20]);tit(s,'D’où vient l’argent ?','On commence un chantier avec de l’argent acquis, pas seulement promis.')
head(s,4,['Source','Montant','Où en est-on ?','Pour quand ?']);dv=DataValidation(type='list',formula1='"Acquis,Promis,À chercher"');s.add_data_validation(dv)
for i,n in enumerate(['Notre propre argent','Famille et diaspora','Associés','Église, ONG, fondations','Entreprises','Prêt','Autre']):
    r=5+i;c(s,f'A{r}',n);inp(s,f'B{r}');inp(s,f'C{r}',nf='@',al='center');dv.add(f'C{r}');inp(s,f'D{r}',nf='@',al='center')
for r,n,f in((12,'Total de toutes les sources','=SUM(B5:B11)'),(13,'Dont acquis','=SUMIF(C5:C11,"Acquis",B5:B11)'),(14,'Dont promis','=SUMIF(C5:C11,"Promis",B5:B11)'),(16,'À trouver pour l’étape 1',"='2 Construire'!C37"),(17,'Il manque, argent acquis seulement','=MAX(0,B16-B13)'),(18,'Il manque, étapes 1 et 2',"=MAX(0,B16+'2 Construire'!D37-B13)")):
    c(s,f'A{r}',n);c(s,f'B{r}',f,nf=N,al='right')
for r in(12,17,18):tot(s,r,1,4)
wb.save(OUT);print(OUT)
