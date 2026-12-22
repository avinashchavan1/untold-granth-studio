#!/bin/bash
# 3D figures (trial): Blender as a Python module + MPFB (MakeHuman people, GPL tool, CC0 assets) into $B3D_HOME (default ~/.b3d). ~600 MB.
set -e; H=${B3D_HOME:-$HOME/.b3d}; mkdir -p $H/dl; pip install -q bpy==5.3.1; cd $H/dl
[ -f mpfb.zip ] || { u=$(curl -s https://extensions.blender.org/api/v1/extensions/ | python3 -Ic "import json,sys;print([x['archive_url'] for x in json.load(sys.stdin)['data'] if x['id']=='mpfb'][0])"); curl -sL -o mpfb.zip "$u"; }
export BLENDER_USER_RESOURCES=$H/blhome; python3 -c "import bpy; bpy.ops.extensions.package_install_files(filepath='$H/dl/mpfb.zip', repo='user_default', enable_on_install=True); bpy.ops.wm.save_userpref()"
D=$H/blhome/extensions/.user/user_default/mpfb/data; mkdir -p $D; F=https://files.makehumancommunity.org
for u in asset_packs/makehuman_system_assets/makehuman_system_assets_cc0.zip functional/faceunits01.zip; do curl -sL -o $(basename $u) $F/$u; unzip -qo $(basename $u) -d $D; done; echo ready: $H
