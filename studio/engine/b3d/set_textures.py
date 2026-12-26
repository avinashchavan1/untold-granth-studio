"""Downloads the free (CC0) Poly Haven surfaces and skies that sets3.py uses: python3 -I set_textures.py $B3D_HOME/set"""
import sys, json, os, urllib.request as U
from concurrent.futures import ThreadPoolExecutor
D = sys.argv[1]; H = {'User-Agent': 'reel-studio/1.0'}
def g(u): return U.urlopen(U.Request(u, headers=H), timeout=60).read()
jobs = []
for t in 'large_sandstone_blocks_01 red_sandstone_pavement seaworn_stone_tiles marble_01 velour_velvet crepe_satin rosewood_veneer1 quatrefoil_jacquard_fabric old_sandstone_02 white_sandstone_blocks_02 dry_ground_01'.split():
    j = json.loads(g('https://api.polyhaven.com/files/' + t)); n = {'Diffuse': 'diff', 'Rough': 'rough', 'Displacement': 'disp', 'Bump': 'disp'}
    for k, v in n.items():
        if k in j and 'jpg' in j[k]['2k']: jobs.append((j[k]['2k']['jpg']['url'], '%s_%s.jpg' % (t, v)))
for h in 'kloofendal_48d_partly_cloudy_puresky belfast_sunset_puresky cloud_layers furry_clouds citrus_orchard_puresky evening_road_01_puresky'.split():
    j = json.loads(g('https://api.polyhaven.com/files/' + h)); jobs.append((j['hdri']['4k']['hdr']['url'], h + '.hdr')); jobs.append(('https://cdn.polyhaven.com/asset_img/primary/%s.png?height=300' % h, h + '.thumb.png'))
def one(x):
    f = os.path.join(D, x[1])
    if not os.path.exists(f): b = g(x[0]); open(f + '.p', 'wb').write(b); os.rename(f + '.p', f)
    return x[1], os.path.getsize(f) // 1024
print(list(ThreadPoolExecutor(8).map(one, jobs)))
