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
# lignes des reponses de la feuille 1
K=dict(ver=6,mon=7,mat=8,fon=9,marge=10,insc=11,scol=12,mois=13,autres=14,imp=15,msal=16,hausse=17,frais=18)
V="'1 Choix'!";X=lambda k:f"{V}$B${K[k]}"
R=[('Version du plan','Avec étage',None,'Choisir dans la liste : Avec étage ou Sans étage.'),('Monnaie','Gourdes',None,'La même partout. Les familles paient en gourdes : c’est la loi.'),
('Élèves par classe de maternelle',25,N,'Consigne du ministère : 25 au plus pour 50 m². Notre classe : 51,3 m².'),('Élèves par classe de fondamental',26,N,'Notre plan : 26 à 30. Le ministère accepte 40 au plus pour 50 m².'),
('Marge de sécurité',1.5,'0.0','Notre choix : chercher 1,5 fois le coût.'),('Prix de l’inscription, par enfant',None,N,f'=IF(AND(B12>0,B11>2*B12),"Trop haut : 2 mois de scolarité au plus en maternelle, 3 en fondamental.","Une fois par an. La loi : 2 mois de scolarité au plus en maternelle, 3 en fondamental.")'),
('Prix de la scolarité, par mois et par enfant',None,N,'À choisir après avoir regardé les écoles voisines.'),('Mois payés par les familles',None,N,'Combien de mois par an ?'),('Autres gains, par enfant et par an',None,N,'Uniformes, livres : seulement ce qui reste après l’achat.'),
('Part des familles qui ne paient pas',None,P,'Exemple : si 1 famille sur 10 ne paie pas, écrire 10%.'),('Mois de salaire par an',None,N,'12, ou 13 avec un mois de prime.'),('Hausse des dépenses, par an',None,P,'À demander à un comptable.'),('Hausse des prix en année 5',None,P,'La loi : pas avant quatre ans, et 10 % au plus.')]
for i,(a,v,nf,e) in enumerate(R):
    r=6+i;c(s,f'A{r}',a);inp(s,f'B{r}',v,nf or '@');c(s,f'C{r}',e,col='5F5850',wrap=True)
d=DataValidation(type='list',formula1='"Avec étage,Sans étage"',allow_blank=False);d.showErrorMessage=True;d.error='Choisissez dans la liste.';s.add_data_validation(d);d.add('B6')
d=DataValidation(type='list',formula1='"Gourdes,Dollars"');s.add_data_validation(d);d.add('B7')
d=DataValidation(type='decimal',operator='between',formula1='0',formula2='0.1',allow_blank=True);d.showErrorMessage=True;d.error='La loi limite la hausse à 10 %.';s.add_data_validation(d);d.add('B18')
head(s,20,['Le résultat','','Ce que cela veut dire'])
S4="'4 Six ans'!"
Z=[('Montant à trouver pour l’étape 1',"='2 Construire'!C36",N,'=IF(B21=0,"Remplir la feuille 2 Construire.","Marge de sécurité comprise.")'),('Montant à trouver pour l’étape 2',"='2 Construire'!E36",N,'=IF(B6="Sans étage","Pas d’étape 2 sans étage.","L’étage, s’il est construit plus tard.")'),
('Argent acquis qui manque pour l’étape 1',"='6 Sources'!B17",N,'=IF(B21=0,"",IF(B23<=0,"L’argent de l’étape 1 est là.","On ne commence pas encore le chantier."))'),
('Élèves au minimum, année 1',f"=IF({S4}B20=0,0,{S4}B21)",N,f'=IF({S4}B20=0,"Remplir les feuilles 1, 3 et 4.",IF(B24<={S4}B8,"Il y a assez de places : "&{S4}B8&".","Trop d’élèves pour "&{S4}B8&" places : monter le prix, baisser les dépenses ou trouver une aide."))'),
('Gain ou perte, année 1',f"={S4}B19",N,f'=IF(AND({S4}B14=0,{S4}B18=0),"",IF(B25>=0,"L’école paie ses dépenses.","L’école perd de l’argent cette année-là."))'),
('Caisse la plus basse, année 1',"='5 Caisse'!B11",N,'=IF(B26<0,"Des mois sans argent : prévoir une réserve plus grande.","")')]
for i,(a,f,nf,e) in enumerate(Z):
    r=21+i;c(s,f'A{r}',a,1);c(s,f'B{r}',f,1,nf=nf,al='right',fill=G);c(s,f'C{r}',e,wrap=True)
c(s,'A28','Exemple de réponse bien écrite (nombre inventé) :',1);c(s,'A29','Prix de la scolarité, par mois et par enfant');c(s,'B29',1500,nf=N,al='right',it=True);c(s,'C29','Nombre seul, dans la monnaie choisie.',it=True,col='5F5850')
for r in range(5,30):s[f'C{r}'].alignment=Alignment(horizontal='left',vertical='center',wrap_text=True,indent=1)
for r in (11,):s.row_dimensions[r].height=30
# ------------------------------------------------ 2 Construire
s=sheet('2 Construire',[44,30,17,26,17,12]);tit(s,'Combien coûte l’école avant l’ouverture ?','Les quantités viennent du plan. Étape 1 : le rez-de-chaussée (ou l’école sans étage). Étape 2 : l’étage. D = devis, P = promis, E = estimé.')
AV=V+'$B$6="Avec étage"'
def q(a,b):return f'=IF({AV},"{a}","{b}")'
def o(a):return f'=IF({AV},"{a}","")'
head(s,4,['Ce qu’il faut payer','Quantité, étape 1','Prix, étape 1','Quantité, étape 2','Prix, étape 2','D, P ou E'])
BL=[('A. Études et papiers',[('Étude de sol','',''),('Plans et calculs de l’ingénieur',q('305 m² bâtis','250 m² bâtis'),o('305 m² bâtis')),('Permis de construire','',''),('Autorisations du ministère','','')]),
('B. Construction',[('Préparation et fondations',q('305 m² au sol','250 m² au sol'),''),('Poteaux, poutres et dalles',q('375 m² de dalle','379 m² de dalle'),o('374 m² de dalle')),('Murs et crépissage',q('354 m² (une face)','305 m² (une face)'),o('303 m² (une face)')),('Étanchéité du toit',q('selon la date de l’étage','379 m²'),o('374 m²')),('Escaliers et garde-corps',q('2 escaliers, 31 m','aucun'),o('25 m, hauteur 1,30 m')),('Portes et fenêtres',q('13 portes, 20 fenêtres','11 portes, 17 fenêtres'),o('11 portes, 19 fenêtres')),('Eau et toilettes','7 WC, 3 urinoirs, 7 lavabos',o('5 WC, 3 urinoirs, 6 lavabos')),('Robinets à boire, citerne, fosse','',''),('Électricité','',''),('Carrelage et peinture',q('276 m² de sol','225 m² de sol'),o('276 m² de sol')),('Mur de clôture et portails','104 m',''),('Cour, jeux, évacuation de la pluie','environ 300 m²','')]),
('C. Meubles et matériel',[('Tables et chaises d’élèves',q('4 classes','3 classes'),o('5 classes')),('Tableaux, rangements, bureaux',q('4 classes','3 classes'),o('5 classes')),('Livres et jeux','',''),('Direction, attente et réunion','3 pièces',''),('Premiers secours et entretien','','')]),
('D. Préparer l’ouverture',[('Recrutement et formation','',''),('Annonces aux familles','',''),('Réserve pour les premiers mois','','')])]
r=5;T=[]
dv=DataValidation(type='list',formula1='"D,P,E"');s.add_data_validation(dv)
for t,rows in BL:
    c(s,f'A{r}',t,1);r+=1;a=r
    for n,q1,q2 in rows:
        c(s,f'A{r}',n);c(s,f'B{r}',q1,col='5F5850',al='right');inp(s,f'C{r}');c(s,f'D{r}',q2,col='5F5850',al='right');inp(s,f'E{r}');inp(s,f'F{r}',nf='@',al='center');dv.add(f'F{r}');r+=1
    T.append((a,r-1))
su=lambda k:'='+'+'.join(f'SUM({k}{a}:{k}{b})' for a,b in T)
r=34;assert T[-1][1]<r,T
for i,(n,f1,f2) in enumerate([('Total : A + B + C + D',su('C'),f'=IF({AV},{su("E")[1:]},0)'),('Marge de sécurité',f'=C34*({X("marge")}-1)',f'=E34*({X("marge")}-1)'),('MONTANT À TROUVER','=C34+C35','=E34+E35')]):
    c(s,f'A{r+i}',n);c(s,f'C{r+i}',f1,nf=N,al='right');c(s,f'E{r+i}',f2,nf=N,al='right');tot(s,r+i,1,6)
c(s,'A37','Si on construit tout en une fois : les deux étapes');c(s,'C37','=C36+E36',nf=N,al='right')
s.page_setup.orientation='portrait'
s.freeze_panes='A5'
# ------------------------------------------------ 3 Chaque mois
s=sheet('3 Chaque mois',[36,18,11,11,11,11,11,11]);tit(s,'Combien dépense-t-elle chaque mois ?','Écrire le salaire d’une personne, puis le nombre de personnes chaque année.')
head(s,4,['Poste','Salaire par mois']+[f'Année {i}' for i in range(1,7)])
for i,n in enumerate(['Direction','Professeurs','Aides de maternelle','Secrétaire et caisse','Entretien','Gardien']):
    r=5+i;c(s,f'A{r}',n);inp(s,f'B{r}')
    for y in range(6):inp(s,f'{L(3+y)}{r}')
c(s,'A11','Personnes');c(s,'A12','Salaires par mois')
for y in range(6):
    k=L(3+y);c(s,f'{k}11',f'=SUM({k}5:{k}10)',nf=N,al='right');c(s,f'{k}12',f'=SUMPRODUCT($B$5:$B$10,{k}5:{k}10)',nf=N,al='right')
tot(s,11,1,8);tot(s,12,1,8)
c(s,'A13','Salaire minimum dans les écoles privées depuis mai 2026 : 1 000 gourdes par jour, soit 26 000 pour 26 jours. À confirmer.',col='5F5850')
head(s,15,['Autres dépenses','Par mois'])
for i,n in enumerate(['Électricité, carburant','Eau','Téléphone et internet','Fournitures de classe','Produits de ménage','Petites réparations','Assurance, taxes, banque','Remboursement du prêt']):
    c(s,f'A{16+i}',n);inp(s,f'B{16+i}')
c(s,'A24','Total des autres dépenses');c(s,'B24','=SUM(B16:B23)',nf=N,al='right');tot(s,24,1,2)
c(s,'A25','Ces montants sont ceux de l’année 1. La hausse choisie en feuille 1 s’applique ensuite, sauf au prêt.',col='5F5850')
# ------------------------------------------------ 4 Six ans
s=sheet('4 Six ans',[42]+[15]*6);tit(s,'Les six premières années','Cases jaunes : les classes que vous voulez ouvrir et les élèves que vous attendez.')
head(s,4,['']+[f'Année {i}' for i in range(1,7)])
lab={5:'Classes de maternelle ouvertes',6:'Classes de fondamental ouvertes',7:'Salles disponibles sans l’étage',8:'Places dans les classes ouvertes',9:'Élèves attendus',10:'Terrain par élève (m²)',11:'Inscriptions',12:'Scolarité',13:'Autres gains',14:'Entrées, après les impayés',16:'Salaires sur l’année',17:'Autres dépenses sur l’année',18:'Dépenses de l’année',19:'GAIN OU PERTE',20:'Ce qu’un élève rapporte vraiment',21:'Élèves au minimum',22:'Gain ou perte cumulé',24:'À vérifier'}
for r,n in lab.items():c(s,f'A{r}',n)
d=DataValidation(type='whole',operator='between',formula1='0',formula2='3',allow_blank=True);d.showErrorMessage=True;d.error='Le plan a 3 classes de maternelle.';s.add_data_validation(d);d.add('B5:G5')
d=DataValidation(type='whole',operator='between',formula1='0',formula2='6',allow_blank=True);d.showErrorMessage=True;d.error='6 classes au plus.';s.add_data_validation(d);d.add('B6:G6')
for y in range(6):
    k=L(2+y);m=L(3+y)
    hf=f'IF({y+1}>=5,1+{X("frais")},1)';hd=f'(1+{X("hausse")})^{y}'
    f={7:f'=IF({AV},4,3)',8:f'={k}5*{X("mat")}+{k}6*{X("fon")}',10:f'=IF({k}9=0,0,660/{k}9)',11:f'={k}9*{X("insc")}*{hf}',12:f'={k}9*{X("scol")}*{X("mois")}*{hf}',13:f'={k}9*{X("autres")}',14:f'=SUM({k}11:{k}13)*(1-{X("imp")})',
    16:f"='3 Chaque mois'!{m}12*{X('msal')}*{hd}",17:f"=(SUM('3 Chaque mois'!$B$16:$B$22)*{hd}+'3 Chaque mois'!$B$23)*12",18:f'={k}16+{k}17',19:f'={k}14-{k}18',20:f'=IF({k}9=0,0,{k}14/{k}9)',21:f'=IF({k}20=0,0,ROUNDUP({k}18/{k}20,0))',22:f'={k}19' if y==0 else f'={L(1+y)}22+{k}19',
    24:f'=IF({k}9>{k}8,"Plus d’élèves que de places",IF(AND({V}$B$6="Sans étage",{k}5+{k}6>3),"Pas assez de salles",IF({k}9>153,"Accord du ministère",IF({k}5+{k}6>{k}7,"L’étage doit être prêt",""))))'}
    for r,v in f.items():c(s,f'{k}{r}',v,nf='0.0' if r==10 else N,al='right',wrap=r==24)
    for r in(5,6,9):inp(s,f'{k}{r}')
s.row_dimensions[24].height=46
for r in(9,14,18,19,21):
    tot(s,r,1,7)
for y in range(6):s[f'{L(2+y)}9'].fill=J;s[f'{L(2+y)}9'].font=Font(name=F,color='0000FF',bold=True)
red=Font(name=F,color='C00000',bold=True)
for z in('B19:G19','B22:G22'):s.conditional_formatting.add(z,CellIsRule(operator='lessThan',formula=['0'],font=red))
for y in range(6):s[f'{L(2+y)}24'].font=red
c(s,'A26','Consigne du ministère : 4,3 m² de terrain par élève, soit 153 élèves sur 660 m². Au-delà, demander son accord.',col='5F5850')
c(s,'A27','Si « Élèves au minimum » dépasse les places, l’école ne peut pas payer ses dépenses avec les frais seuls.',col='5F5850')
c(s,'A28','La construction n’est pas comptée ici : elle est payée avec l’argent des feuilles 2 et 6.',col='5F5850')
# ------------------------------------------------ 5 Caisse
s=sheet('5 Caisse',[34]+[11.5]*12);tit(s,'La caisse, mois par mois, la première année','Les familles paient l’inscription en septembre, puis la scolarité chaque mois payé.')
M=['Sept','Oct','Nov','Déc','Janv','Févr','Mars','Avr','Mai','Juin','Juil','Août'];head(s,4,['']+M)
c(s,'A5','Argent qui entre');c(s,'A6','Argent qui sort');c(s,'A7','Reste du mois');c(s,'A8','DANS LA CAISSE');c(s,'A10','Réserve au départ');c(s,'A11','Caisse la plus basse')
inp(s,'B10');c(s,'D10','Écrire la réserve prévue en feuille 2, partie D.',col='5F5850')
for i in range(12):
    k=L(2+i)
    a=f"('4 Six ans'!$B$11+'4 Six ans'!$B$13)" if i==0 else '0'
    c(s,f'{k}5',f"=({a}+IF({i+1}<={X('mois')},'4 Six ans'!$B$9*{X('scol')},0))*(1-{X('imp')})",nf=N,al='right')
    c(s,f'{k}6',"='4 Six ans'!$B$18/12",nf=N,al='right');c(s,f'{k}7',f'={k}5-{k}6',nf=N,al='right');c(s,f'{k}8',(f'=$B$10+{k}7' if i==0 else f'={L(1+i)}8+{k}7'),nf=N,al='right')
tot(s,8,1,13);c(s,'B11','=MIN(B8:M8)',1,nf=N,al='right',fill=G)
s.conditional_formatting.add('B8:M8',CellIsRule(operator='lessThan',formula=['0'],font=red));s.conditional_formatting.add('B11',CellIsRule(operator='lessThan',formula=['0'],font=red))
# ------------------------------------------------ 6 Sources
s=sheet('6 Sources',[44,20,18,20]);tit(s,'D’où vient l’argent ?','On commence un chantier avec de l’argent acquis, pas seulement promis.')
head(s,4,['Source','Montant','Où en est-on ?','Pour quand ?']);dv=DataValidation(type='list',formula1='"Acquis,Promis,À chercher"');s.add_data_validation(dv)
for i,n in enumerate(['Notre propre argent','Famille et diaspora','Associés','Église, ONG, fondations','Entreprises','Prêt','Autre']):
    r=5+i;c(s,f'A{r}',n);inp(s,f'B{r}');inp(s,f'C{r}',nf='@',al='center');dv.add(f'C{r}');inp(s,f'D{r}',nf='@',al='center')
for r,n,f in((12,'Total de toutes les sources','=SUM(B5:B11)'),(13,'Dont acquis','=SUMIF(C5:C11,"Acquis",B5:B11)'),(14,'Dont promis','=SUMIF(C5:C11,"Promis",B5:B11)'),(16,'À trouver pour l’étape 1',"='2 Construire'!C36"),(17,'Il manque, argent acquis seulement','=MAX(0,B16-B13)'),(18,'Il manque, étapes 1 et 2',"=MAX(0,B16+'2 Construire'!E36-B13)")):
    c(s,f'A{r}',n);c(s,f'B{r}',f,nf=N,al='right')
for r in(12,17,18):tot(s,r,1,4)
wb.save(OUT);print(OUT)
