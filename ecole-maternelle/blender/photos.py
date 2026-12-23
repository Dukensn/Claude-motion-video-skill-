from PIL import Image
import shutil,glob,zipfile,os
D='/home/user/Claude-motion-video-skill-/ecole-maternelle/public/';N='../nouveau/'
for s,o in dict(etage_gal='avec-etage-6-galerie',etage_esc2='avec-etage-7-deuxieme-escalier',etage_coursive='avec-etage-8-coursive',etage_cl4='avec-etage-9-classe',plain_preau='sans-etage-4-preau',plain_cou2='sans-etage-5-cour',plain_cl4='sans-etage-6-classe').items():
    if os.path.exists(f'hd/{s}.png'):Image.open(f'hd/{s}.png').convert('RGB').save(N+o+'.jpg',quality=92)
    else:print('manque',s)
for f in sorted(glob.glob(N+'*-etage-*.jpg')):
    im=Image.open(f);im.save(D+'photos/'+os.path.basename(f),quality=82,progressive=True,optimize=True);print(os.path.basename(f),im.size)
