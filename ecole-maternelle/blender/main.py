import sys;t0=__import__('time').time()
from core import *
VV=__import__('os').environ.get('VERS','etage')
import bat,terrain,veg
ob=flush()
sky=S.world=bpy.data.worlds.new('w');sky.use_nodes=True;nt=sky.node_tree;e=nt.nodes.new('ShaderNodeTexEnvironment');e.image=bpy.data.images.load(f'{HERE}/A/sky.hdr')
mp=nt.nodes.new('ShaderNodeMapping');tc=nt.nodes.new('ShaderNodeTexCoord');nt.links.new(tc.outputs[0],mp.inputs[0]);nt.links.new(mp.outputs[0],e.inputs[0]);nt.links.new(e.outputs[0],nt.nodes['Background'].inputs[0])
mp.name='ROT'
# ciel visible : degrade bleu propre (la lumiere vient toujours du HDRI)
bg=nt.nodes['Background'];b2=nt.nodes.new('ShaderNodeBackground');b2.name='CIEL';sx=nt.nodes.new('ShaderNodeSeparateXYZ');rp=nt.nodes.new('ShaderNodeValToRGB');lp=nt.nodes.new('ShaderNodeLightPath');mx=nt.nodes.new('ShaderNodeMixShader')
nt.links.new(tc.outputs[0],sx.inputs[0]);nt.links.new(sx.outputs[2],rp.inputs[0]);nt.links.new(rp.outputs[0],b2.inputs[0]);nt.links.new(lp.outputs[0],mx.inputs[0]);nt.links.new(bg.outputs[0],mx.inputs[1]);nt.links.new(b2.outputs[0],mx.inputs[2]);nt.links.new(mx.outputs[0],nt.nodes['World Output'].inputs[0])
rp.color_ramp.elements[0].color=(.62,.78,.92,1);rp.color_ramp.elements[1].color=(.10,.27,.62,1);rp.color_ramp.elements[1].position=.75
bpy.ops.wm.save_as_mainfile(filepath=f'{HERE}/{VV}.blend')
print('faces',sum(len(o.data.polygons) for o in ob.values()),'objets',len(bpy.data.objects),__import__('time').time()-t0)
import core,json;json.dump(core.DOORS,open(f'{HERE}/doors_{VV}.json','w'))
