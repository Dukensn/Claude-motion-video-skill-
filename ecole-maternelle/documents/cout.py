"""Modele du cout : prix (gourdes), ouvrages, quantites. Sert au PDF, a Excel et au site (public/cout.json)."""
import json,os
DOLLAR=130.8 # taux de reference BRH, fin decembre 2026
# cle : (libelle, unite, bas, haut, famille, origine) ; origine T = trouve, C = calcule depuis un prix trouve, H = hypothese a remplacer
PRIX=dict(
ciment=('Ciment, sac de 42,5 kg','sac',1500,1750,'mat','T'),
fer=('Fer à béton livré','kg',130,185,'mat','C'),
sable=('Sable de rivière livré','m³',3000,4500,'mat','C'),
gravier=('Gravier livré','m³',3500,5500,'mat','H'),
bloc=('Bloc de 20 cm','bloc',95,140,'mat','H'),
remblai=('Remblai livré (tuf)','m³',1500,2800,'mat','H'),
bois=('Bois et contreplaqué de coffrage','m³ de béton',2500,4500,'mat','H'),
panneau=('Coffrage de dalle','m² de dalle',400,700,'mat','H'),
carreau=('Carreaux','m²',1300,2100,'mat','H'),
peinture=('Peinture, deux couches','m²',150,260,'mat','H'),
etanche=('Produit d’étanchéité du toit','m²',650,1300,'mat','H'),
fenetre=('Fenêtre avec grille, posée','m²',11000,18000,'mat','H'),
porte=('Porte posée','porte',26000,45000,'mat','H'),
garde=('Garde-corps en métal, posé','mètre',6500,12000,'mat','H'),
sanitaire=('WC, urinoir ou lavabo, avec tuyaux','pièce',28000,55000,'mat','H'),
elec=('Électricité, posée','m² bâti',1500,2900,'mat','H'),
boss=('Boss (maçon, ferrailleur, carreleur)','jour',2000,3000,'main','H'),
ouvrier=('Ouvrier','jour',1000,1500,'main','C'),
machine=('Bétonnière et vibreur, avec carburant','jour',8000,14000,'outil','H'),
etai=('Location des étais','m² de dalle',200,400,'outil','H'),
eau=('Eau du chantier','m³',600,1300,'outil','H'),
outils=('Outils, échafaudage, dépôt, gardien','étape',200000,450000,'outil','H'),
frais=('Frais et gain de l’entrepreneur','%',12,20,'entr','H'))
POSTES=['Étude de sol','Plans et calculs de l’ingénieur','Permis de construire','Autorisations du ministère','Préparation et fondations','Poteaux, poutres et dalles','Murs et crépissage','Étanchéité du toit','Escaliers et garde-corps','Portes et fenêtres','Eau et toilettes','Robinets à boire, citerne, fosse','Électricité','Carrelage et peinture','Mur de clôture et portails','Cour, jeux, évacuation de la pluie','Tables et chaises d’élèves','Tableaux, rangements, bureaux','Livres et jeux','Direction, attente et réunion','Premiers secours et entretien','Recrutement et formation','Annonces aux familles','Réserve pour les premiers mois']
BET=lambda fer:dict(ciment=8.5,sable=.5,gravier=.85,fer=fer,bois=1,boss=2,ouvrier=4.5,machine=.17,eau=.6)
MUR=dict(bloc=13,ciment=.35,sable=.04,fer=2,boss=.15,ouvrier=.2,eau=.02)
END=dict(ciment=.15,sable=.02,boss=.08,ouvrier=.08,eau=.01)
PEI=dict(peinture=1,boss=.05,ouvrier=.03)
# (poste, ouvrage, unite, (rdc, etage, sans), recette) ; recette = quantites par unite, ou (bas, haut, famille) pour un forfait
O=[
(0,'Étude de sol','forfait',(1,0,1),(200000,450000,'etude')),
(1,'Plans et calculs','m²',(305,305,250),(900,1800,'etude')),
(1,'Suivi du chantier par l’ingénieur','mois',(4,3,4),(80000,150000,'etude')),
(2,'Permis','forfait',(1,1,1),(50000,200000,'etude')),
(3,'Autorisations','forfait',(1,0,1),(15000,60000,'etude')),
(4,'Installation, outils et gardien','étape',(1,0,1),dict(outils=1)),
(5,'Installation et outils pour l’étage','étape',(0,.6,0),dict(outils=1)),
(4,'Creuser à la main','m³',(180,0,108),dict(ouvrier=.6)),
(4,'Remblai tassé','m³',(73,0,73),dict(remblai=1,ouvrier=.4)),
(4,'Béton des fondations','m³',(50,0,32),BET(85)),
(4,'Murs sous le sol','m²',(120,0,76),MUR),
(4,'Dallage du sol','m³',(36.5,0,36.6),dict(ciment=7.5,sable=.5,gravier=.85,fer=30,boss=.5,ouvrier=3,machine=.17,eau=.6)),
(5,'Béton des poteaux, poutres et dalles','m³',(91,81,79),BET(115)),
(5,'Coffrage et étais des dalles','m²',(375,374,379),dict(panneau=1,etai=1)),
(6,'Murs en blocs','m²',(354,303,305),MUR),
(6,'Crépissage des murs et plafonds','m²',(1083,980,989),END),
(7,'Étanchéité','m²',(0,374,379),dict(etanche=1,boss=.06,ouvrier=.08)),
(7,'Protection provisoire du toit','m²',(375,0,0),dict(etanche=.35,ouvrier=.05)),
(8,'Béton des escaliers','m³',(6,0,0),BET(110)),
(8,'Garde-corps','mètre',(31,25,0),dict(garde=1)),
(9,'Portes','porte',(14,11,12),dict(porte=1)),
(9,'Fenêtres','m²',(74,73,60),dict(fenetre=1)),
(10,'WC, urinoirs et lavabos','pièce',(17,14,17),dict(sanitaire=1)),
(11,'Citerne et pompe','forfait',(1,0,1),(330000,650000,'mat')),
(11,'Fosse septique et puisard','forfait',(1,.4,1),(390000,780000,'mat')),
(11,'Robinets à boire','forfait',(1,.5,1),(40000,90000,'mat')),
(12,'Électricité','m²',(305,305,250),dict(elec=1)),
(13,'Carrelage et chape','m²',(336,336,338),dict(carreau=1.05,ciment=.35,sable=.06,boss=.15,ouvrier=.12)),
(13,'Peinture','m²',(1083,980,989),PEI),
(14,'Béton du mur de clôture','m³',(20,0,20),BET(75)),
(14,'Blocs du mur de clôture','m²',(200,0,200),MUR),
(14,'Crépi et peinture du mur','m²',(400,0,400),{**END,'peinture':1,'boss':.13,'ouvrier':.11}),
(14,'Portails','forfait',(1,0,1),(200000,400000,'mat')),
(15,'Sol de la cour et pluie','m²',(300,0,300),(1000,2300,'mat')),
(15,'Jeux de la cour','forfait',(1,0,1),(200000,520000,'mat')),
(16,'5 tables et 26 chaises','classe',(4,5,3),(80000,145000,'meuble')),
(17,'Tableau, 2 rangements, bureau','classe',(4,5,3),(40000,85000,'meuble')),
(18,'Livres et jeux','classe',(4,5,3),(26000,52000,'meuble')),
(19,'Direction, attente et réunion','forfait',(1,0,1),(160000,370000,'meuble')),
(20,'Premiers secours et entretien','forfait',(1,.5,1),(40000,90000,'meuble')),
(21,'Recrutement et formation','forfait',(1,.7,1),(65000,200000,'meuble')),
(22,'Annonces aux familles','forfait',(1,0,1),(25000,80000,'meuble')),
]
HORS=(0,1,2,3,16,17,18,19,20,21,22,23) # sans les frais de l'entrepreneur
V=['rdc','etage','sans']
def calc(prix=None):
    p={k:(v[2],v[3]) for k,v in PRIX.items()}
    for k,x in (prix or {}).items():p[k]=(x,x)
    pos=[[[0,0] for _ in V] for _ in POSTES];fam=[{} for _ in V]
    for po,_,_,q,r in O:
        for h in (0,1):
            c={r[2]:r[h]} if isinstance(r,tuple) else {}
            if isinstance(r,dict):
                for k,n in r.items():c[PRIX[k][4]]=c.get(PRIX[k][4],0)+n*p[k][h]
            if po not in HORS:c['entr']=sum(c.values())*p['frais'][h]/100
            for i in range(3):
                pos[po][i][h]+=q[i]*sum(c.values())
                for f,x in c.items():fam[i].setdefault(f,[0,0])[h]+=q[i]*x
    return pos,fam
def besoin(cle):
    return [sum(q[i]*r.get(cle,0) for _,_,_,q,r in O if isinstance(r,dict)) for i in range(3)]
ETAPES=[('Études et papiers',range(0,4)),('Fondations',range(4,5)),('Murs, dalle et toit',range(5,9)),('Portes, eau, électricité, finitions',range(9,14)),('Clôture et cour',range(14,16)),('Meubles et ouverture',range(16,24))]
FAM=[('mat','Matériaux et équipements'),('main','Main-d’œuvre'),('outil','Matériel de chantier'),('entr','Entrepreneur'),('etude','Études et papiers'),('meuble','Meubles et ouverture')]
MODES=[('sans','Sans étage',(2,),75,3,250),('rdc','Rez-de-chaussée seul',(0,),101,4,305),('tout','Avec étage, complet',(0,1),231,9,610)]
ORIG=dict(T='trouvé',C='calculé',H='à vérifier')
def mode(m,prix=None):
    pos,_=calc(prix);i=next(x[2] for x in MODES if x[0]==m)
    return [[sum(x[j][h] for j in i) for h in (0,1)] for x in pos]
def mens(m,taux,n):r=taux/12;return m*r/(1-(1+r)**-n)
fr=lambda x,d=0:f"{x:,.{d}f}".replace(",","\u00a0").replace(".",",")
def donnees():return dict(dollar=DOLLAR,prix={k:v for k,v in PRIX.items()},postes=POSTES,ouvrages=[[a,b,c,q,r] for a,b,c,q,r in O],hors=HORS,etapes=[(n,list(r)) for n,r in ETAPES],fam=FAM,modes=MODES)
if __name__=='__main__':
    pos,fam=calc()
    for i,n in enumerate(V):
        t=[sum(x[i][h] for x in pos) for h in (0,1)];print(n,[round(x) for x in t],[round(x/DOLLAR) for x in t],{k:[round(y/DOLLAR) for y in v] for k,v in fam[i].items()})
    for x,n in zip(pos,POSTES):print(f'{n:40}',*[f'{a/DOLLAR:8.0f}-{b/DOLLAR:<8.0f}' for a,b in x])
    for k in ('ciment','fer','sable','gravier','bloc','boss','ouvrier'):print(k,[round(x) for x in besoin(k)])
