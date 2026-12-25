#!/bin/bash
# 3D figures (trial): Blender as a Python module + MPFB (MakeHuman people, GPL tool, CC0 assets) into $B3D_HOME (default ~/.b3d). ~600 MB.
set -e; H=${B3D_HOME:-$HOME/.b3d}; mkdir -p $H/dl; pip install -q bpy==5.3.1; cd $H/dl
[ -f mpfb.zip ] || { u=$(curl -s https://extensions.blender.org/api/v1/extensions/ | python3 -Ic "import json,sys;print([x['archive_url'] for x in json.load(sys.stdin)['data'] if x['id']=='mpfb'][0])"); curl -sL -o mpfb.zip "$u"; }
export BLENDER_USER_RESOURCES=$H/blhome; python3 -c "import bpy; bpy.ops.extensions.package_install_files(filepath='$H/dl/mpfb.zip', repo='user_default', enable_on_install=True); bpy.ops.wm.save_userpref()"
D=$H/blhome/extensions/.user/user_default/mpfb/data; mkdir -p $D; F=https://files.makehumancommunity.org
for u in asset_packs/makehuman_system_assets/makehuman_system_assets_cc0.zip functional/faceunits01.zip; do curl -sL -o $(basename $u) $F/$u; unzip -qo $(basename $u) -d $D; done; echo ready: $H
# realistic finish (real.py): CC0 studio light (Poly Haven) + body normal map (MakeHuman community skins02)
mkdir -p $H/real; for n in studio_small_09 brown_photostudio_02; do [ -f $H/real/$n.hdr ] || curl -sL -o $H/real/$n.hdr "$(curl -s https://api.polyhaven.com/files/$n | python3 -Ic "import json,sys;print(json.load(sys.stdin)['hdri']['1k']['hdr']['url'])")"; done
[ -f $H/real/skin_male_african_middleage_NRM.png ] || { curl -sL -o skins02.zip $F/asset_packs/skins02/skins02_cc0.zip; unzip -qjo skins02.zip '*mindfront_skin_male_african_middleage/*NRM.png' -d $H/real; }
# the photograph (look3.py): stone-hall light and cloth scans from Poly Haven, all CC0
P=https://dl.polyhaven.org/file/ph-assets; [ -f $H/real/bellapais_abbey_cloister_4k.hdr ] || curl -sfL -o $H/real/bellapais_abbey_cloister_4k.hdr $P/HDRIs/hdr/4k/bellapais_abbey_cloister_4k.hdr
for t in velour_velvet_diff quatrefoil_jacquard_fabric_rough floral_jacquard_diff; do [ -f $H/real/$t.jpg ] || curl -sfL -o $H/real/$t.jpg $P/Textures/jpg/2k/${t%_*}/${t}_2k.jpg; done
# speech (speak.py): mouth shapes for 13 sounds (MakeHuman community, CC0); smooth motion (cut3.py --smooth): the RIFE 4.9 in-between-frame network (MIT; the page of this conversion names no licence of its own)
[ -d $D/targets/visemes ] || { curl -sfL -o visemes02.zip $F/functional/visemes02.zip; unzip -qo visemes02.zip -d $D; }
[ -f $H/real/rife49.onnx ] || curl -sfL -o $H/real/rife49.onnx https://huggingface.co/yuvraj108c/rife-onnx/resolve/main/rife49_ensemble_True_scale_1_sim.onnx; pip install -q onnxruntime
[ -f $H/set/belfast_sunset_puresky.hdr ] || { mkdir -p $H/set; python3 -I "$(dirname "$0")/set_textures.py" $H/set; }   # surfaces and skies for sets3.py
