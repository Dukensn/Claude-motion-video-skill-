import json,subprocess,os
from concurrent.futures import ThreadPoolExecutor as T
def j(k): return json.loads(subprocess.run(['curl','-s','--retry','3','https://api.polyhaven.com/files/'+k],capture_output=True).stdout)
jobs=[]
def add(u,p): 
    if not os.path.exists(p): os.makedirs(os.path.dirname(p),exist_ok=True); jobs.append((u,p))
for k,r in {'tree_small_02':'2k','jacaranda_tree':'1k','island_tree_02':'1k','searsia_lucida':'1k','didelta_spinosa':'1k','shrub_04':'1k','fern_02':'1k','anthurium_botany_01':'1k','calathea_orbifolia_01':'1k','periwinkle_plant':'1k','weed_plant_02':'1k','grass_medium_01':'1k','pachira_aquatica_01':'1k'}.items():
    b=j(k)['blend'][r]['blend']; add(b['url'],f'A/{k}/{k}.blend')
    for p,i in b.get('include',{}).items(): add(i['url'],f'A/{k}/{p}')
for k in ['white_stucco','concrete_wall_008','concrete_pavement_02','rectangular_paving','rubberized_track','clean_asphalt','brushed_concrete','leafy_grass','oak_wood_planks','large_floor_tiles_02','wood_plank_wall']:
    d=j(k)
    for m,n in (('Diffuse','diff'),('nor_gl','nor'),('Rough','rough')):
        if m in d: add(d[m]['2k']['jpg']['url'],f'A/tex/{k}_{n}.jpg')
        else: print('miss',k,m)
add(j('kloofendal_48d_partly_cloudy_puresky')['hdri']['4k']['hdr']['url'],'A/sky.hdr')
def g(x): return subprocess.run(['curl','-sf','--retry','3','-o',x[1],x[0]]).returncode,x
with T(8) as t:
    for c,x in t.map(g,jobs):
        if c: print('FAIL',c,x)
print(len(jobs))
