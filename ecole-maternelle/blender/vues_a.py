# vues supplementaires : quatre coins, dessus, quatre facades, interieurs
import sys,os
src=open('vues_n.py').read().split("if __name__")[0]
exec(src)
from math import *
B=lambda x,y,z:(x+.5,y-1,z)
H=['coupe0','coupe1']
c=tuple(np.load(f'{HERE}/cam2.npy')[:3])
V.update({
'ext2':((41,-13,15),(15.5,10,1.5),1150,H),'ext3':((43,36,17),(14,11,1.5),1150,H),'ext4':((-13,36,17),(14,11,1.5),1150,H),
'entree':((12.7,.9,1.8),(8.6,9,1.9),620,H),'esc1':((16.5,3.0,1.9),(11.4,10.6,2.5),720,H),'cour3':((27.6,1.6,1.9),(12,11,1.9),700,H),
'direction':(B(3.45,7.7,1.95),B(1.1,5.1,.95),560,H),'attente':(B(7.05,7.7,1.95),B(4.6,4.9,.95),560,H),'reunion':(B(.5,8.3,2.0),B(3.6,10.9,.75),540,H),
'wcprof':(B(5.25,8.25,1.95),B(6.7,11.0,.9),520,H),'toilettes':(B(5.02,12.95,1.85),B(2.2,12.45,1.0),520,H),
'classe2':(B(14.15,21.8,1.95),B(9.2,15.6,1.0),600,H),'classe3':(B(6.95,4.55,5.4),B(1.4,10.6,4.4),600,H)})
for k in('direction','attente','reunion','wcprof','toilettes','classe2','classe3'):EX[k]=1.5
FA={'dessus':None,'rue':((15,-20),0,1.6,33),'droite':((50,11),pi/2,-3,26),'arriere':((15,42),pi,-3,33),'gauche':((-20,11),-pi/2,-3,26)}
if __name__=='__main__':
    spp=int(sys.argv[1]);k=KK=float(sys.argv[2]);out=sys.argv[3];S=setup(int(1344*k),int(756*k),spp,file=VV+'.blend')
    for n in sys.argv[4:]:
        if n in FA:
            if n=='dessus':
                S.render.resolution_x,S.render.resolution_y=int(1360*k),int(1040*k);o=cam(S,(15,11,60),0,-pi/2,1000);o.location=(15,11,60);o.rotation_euler=(0,0,0);o.data.ortho_scale=34
            else:
                (x,y),r,m,w=FA[n];S.render.resolution_x,S.render.resolution_y=int(1344*k),int(560*k);o=cam(S,(x,y,4),0,0,1000)
                o.location=(x,y,4.0);o.rotation_euler=(pi/2,0,r);o.data.ortho_scale=w;o.data.clip_start=20+m
            o.data.type='ORTHO';o.data.shift_x=o.data.shift_y=0;o.data.clip_end=300
            for q in bpy.data.collections:q.hide_render=q.name in H or (n in('droite','gauche','arriere') and q.name=='site')
            S.view_settings.exposure=.35
        else:
            S.render.resolution_x,S.render.resolution_y=int(1344*k),int(756*k);look(S,n)
        S.render.filepath=f'{HERE}/{out}/{VV}_{n}.png';bpy.ops.render.render(write_still=True)
