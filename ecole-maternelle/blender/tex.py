# prepare les textures : couleur finale directement dans l'image
from PIL import Image,ImageFilter,ImageDraw
import numpy as np, os
os.makedirs('T',exist_ok=True)
def adj(k,mean,sat,con,out,size=2048):
    a=np.asarray(Image.open(f'A/tex/{k}_diff.jpg').convert('RGB').resize((size,size),3)).astype(float)/255
    g=a.mean(2,keepdims=True); a=g+(a-g)*sat
    m=a.mean((0,1)); a=(a-m)*con+np.array(mean); Image.fromarray((a.clip(0,1)*255).astype('uint8')).save(f'T/{out}.jpg',quality=92)
adj('white_stucco',(.90,.895,.88),.3,.7,'stucco')
adj('concrete_wall_008',(.66,.655,.64),.25,.9,'beton')
adj('brushed_concrete',(.62,.615,.60),.15,.5,'dalle')
adj('concrete_pavement_02',(.60,.58,.54),.4,1.0,'trottoir')
adj('rectangular_paving',(.66,.60,.53),.7,1.15,'paves')
adj('clean_asphalt',(.40,.39,.375),.2,1.5,'asphalte')
adj('leafy_grass',(.30,.36,.15),.9,.9,'herbe')
adj('oak_wood_planks',(.80,.62,.42),.8,.6,'chene')
adj('wood_plank_wall',(.66,.49,.315),.6,.9,'bardage')
adj('large_floor_tiles_02',(.78,.76,.72),.4,.6,'carrelage')

adj('leafy_grass',(.47,.50,.33),.45,.6,'pre')
