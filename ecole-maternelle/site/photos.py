"""Range les rendus Blender (vues_a.py) dans public/photos et cree les petites images.
Usage : python3 site/photos.py <dossier des rendus> [brouillon]"""
import sys,os,glob
from PIL import Image
P=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','public','photos');src=sys.argv[1];br=len(sys.argv)>2
E=dict(rue='14-facade-rue',droite='15-facade-droite',arriere='16-facade-arriere',gauche='17-facade-gauche',dessus='10-vue-du-ciel',ext2='11-coin-droit',ext3='12-arriere-droite',ext4='13-arriere-gauche',entree='18-entree',cour3='19-cour',esc1='20-premier-escalier',classe2='21-classe-autre-angle',classe3='22-classe-etage',direction='23-direction',attente='24-salle-attente',reunion='25-salle-reunion',toilettes='26-toilettes-enfants',wcprof='27-toilettes-professeurs')
N=dict(rue='11-facade-rue',droite='12-facade-droite',arriere='13-facade-arriere',gauche='14-facade-gauche',dessus='7-vue-du-ciel',ext2='8-coin-droit',ext3='9-arriere-droite',ext4='10-arriere-gauche',entree='15-entree',cour3='16-cour-autre-angle')
for v,p,D in(('etage','avec-etage-',E),('plain','sans-etage-',N)):
    for k,n in D.items():
        f=f'{src}/{v}_{k}.png'
        if br and not os.path.exists(f):f=f'{src}/../ta/etage_{k}.png'
        Image.open(f).convert('RGB').save(f'{P}/{p}{n}.jpg',quality=86,optimize=True,progressive=True)
for f in sorted(glob.glob(P+'/*.jpg')):
    i=Image.open(f);i.thumbnail((900,900),Image.LANCZOS);i.save(P+'/petit/'+os.path.basename(f),quality=80,optimize=True,progressive=True)
print(len(glob.glob(P+'/*.jpg')))
