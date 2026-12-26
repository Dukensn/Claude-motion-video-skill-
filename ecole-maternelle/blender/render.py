import bpy,sys,numpy as np,json,os
from math import *
HERE=os.path.dirname(os.path.abspath(__file__))
def setup(w,h,spp,sunaz=8,exp=.25,strength=1.0,file='ecole.blend'):
    bpy.ops.wm.open_mainfile(filepath=f'{HERE}/{file}');S=bpy.context.scene
    S.render.engine='CYCLES';c=S.cycles;c.device='CPU';c.samples=spp;S.render.threads_mode='FIXED';S.render.threads=4;c.use_adaptive_sampling=True;c.adaptive_threshold=.03;c.use_denoising=True;c.denoiser='OPENIMAGEDENOISE'
    c.max_bounces=7;c.transparent_max_bounces=24;c.sample_clamp_indirect=6;c.caustics_reflective=c.caustics_refractive=False
    S.render.resolution_x=w;S.render.resolution_y=h;S.render.resolution_percentage=100
    S.view_settings.view_transform='AgX';S.view_settings.look='AgX - Medium High Contrast';S.view_settings.exposure=exp
    u=json.load(open(f'{HERE}/sun.json'))
    n=S.world.node_tree.nodes;n['ROT'].inputs['Rotation'].default_value[2]=u-radians(sunaz);n['Background'].inputs[1].default_value=strength
    l=bpy.data.lights.new('soleil','SUN');l.energy=3.6;l.color=(1,.90,.76);l.angle=.009;o=bpy.data.objects.new('soleil',l);S.collection.objects.link(o)
    from mathutils import Vector
    a=radians(sunaz);e=radians(45);o.rotation_euler=Vector((cos(a)*cos(e),sin(a)*cos(e),sin(e))).to_track_quat('Z','Y').to_euler()
    return S
def cam(S,pos,yaw,pitch,fpx,W=1344):
    d=bpy.data.cameras.new('c');o=bpy.data.objects.new('c',d);S.collection.objects.link(o);o.location=pos;o.rotation_euler=(pi/2+pitch,0,yaw);d.sensor_width=36;d.lens=fpx*36/W;d.clip_end=2000;S.camera=o;return o
if __name__=='__main__':
    spp=int(sys.argv[1]);k=float(sys.argv[2]);out=sys.argv[3]
    S=setup(int(1344*k),int(756*k),spp);p=np.load(f'{HERE}/cam2.npy');cam(S,p[:3],p[3],p[4],p[5]);
    for q in('coupe0','coupe1'):bpy.data.collections[q].hide_render=True
    S.render.filepath=out;bpy.ops.render.render(write_still=True)
