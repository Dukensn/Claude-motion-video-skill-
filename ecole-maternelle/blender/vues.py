import sys,os
VV=os.environ.get('VERS','etage')
from render import *
from mathutils import Vector
import bpy
V={ # pos, cible, focale px (base 1344), collections masquees
'ext':(tuple(np.load(f'{HERE}/cam2.npy')[:3]),None,1067,['coupe0','coupe1']),
'ec1':((50,-33,40),(15.2,8.6,1.6),1980,['toit','coupe0']),
'ec0':((50,-33,40),(15.2,8.6,.6),1980,['toit','r1','dalle1','coupe1']),
'wcp':((14.5,2.5,15),(5.0,9.6,.6),1500,['toit','r1','dalle1','coupe1']),
'esc2':((20.5,2.2,4.6),(27.4,10.2,2.2),760,['coupe0','coupe1']),
'cl4':((20.6,14.4,1.75),(16.4,19.9,1.0),620,['coupe0','coupe1']),
'sec':((14.9,-26,17),(14.9,9,2.6),1500,['coupe0','coupe1']),
'preau':((24.0,8.2,1.7),(26.0,17,1.6),640,['coupe0','coupe1']),
'cou2':((9.9,2.6,1.7),(21,12.5,1.5),700,['coupe0','coupe1']),
'pl0':(0,'plan',0,['toit','r1','dalle1','coupe1','fond']),
'pl1':(0,'plan',0,['toit','coupe0','fond']),
'gal':((10.6,3.2,1.75),(7.6,9.6,1.35),760,['coupe0','coupe1']),
'cour':((27.9,2.0,3.0),(11.5,12,3.3),800,['coupe0','coupe1']),
'classe':((9.3,14.1,5.25),(14.2,19.6,4.45),620,['coupe0','coupe1']),
'coursive':((28.4,13.0,5.25),(9.0,12.3,4.3),700,['coupe0','coupe1']),
'dir':((4.6,6.6,1.7),(2.5,3.6,1.0),600,['coupe0','coupe1']),
}
EX={'cl4':1.5,'preau':.5,'classe':1.5,'dir':1.5}
def look(S,n):
    p,t,f,h=V[n];
    if t=='plan':
        S.render.resolution_x,S.render.resolution_y=int(1360*KK),int(1040*KK);o=cam(S,(15,11,60),0,-pi/2,1000);o.data.type='ORTHO';o.data.ortho_scale=34;o.data.shift_x=o.data.shift_y=0;o.location=(15,11,60);o.rotation_euler=(0,0,0);o.data.clip_end=200
        for c in bpy.data.collections:c.hide_render=c.name in h
        S.view_settings.exposure=.35;return
    if t is None:
        q=np.load(f'{HERE}/cam2.npy');cam(S,q[:3],q[3],q[4],q[5])
        for c in bpy.data.collections:c.hide_render=c.name in h
        S.view_settings.exposure=.25;return
    d=Vector(t)-Vector(p);yaw=atan2(-d.x,d.y);pit=atan2(d.z,hypot(d.x,d.y));cam(S,p,yaw,pit,f)
    for c in bpy.data.collections:c.hide_render=c.name in h
    S.view_settings.exposure=EX.get(n,.25)
if __name__=='__main__':
    spp=int(sys.argv[1]);k=KK=float(sys.argv[2]);S=setup(int(1344*k),int(756*k),spp,file=VV+'.blend')
    for n in sys.argv[3:]:
        S.render.resolution_x,S.render.resolution_y=int(1344*k),int(756*k)
        look(S,n);S.render.filepath=f'{HERE}/{VV}_{n}.png';bpy.ops.render.render(write_still=True)
