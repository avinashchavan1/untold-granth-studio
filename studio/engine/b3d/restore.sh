#!/bin/bash
# The 3D reel system on a fresh machine, in one step (~1.1 GB): bash studio/engine/b3d/restore.sh        (then: export B3D_HOME=$HOME/.b3d)
# Fetches the saved kit from the private masters repo (3d/kit.tar): Blender people + face shapes, skins, cloth and stone scans, skies, baked skins, in-between-frame network, sound effects.
# No kit there? setup.sh downloads everything again from the free sources (the sound effects are only in the kit).      Save a new kit: bash restore.sh save
set -e; D=$(cd "$(dirname "$0")" && pwd); export B3D_HOME=${B3D_HOME:-$HOME/.b3d}; mkdir -p $B3D_HOME; T=$(mktemp -d)
if [ "$1" = save ]; then cd $B3D_HOME; tar cf $T/kit.tar $(ls -d blhome cache real set sfx mocap people guests 2>/dev/null); python3 $D/farm3.py send $T/kit.tar 3d/kit.tar; rm $T/kit.tar; exit; fi
python3 -c 'import bpy, cv2, scipy' 2>/dev/null || pip install -q bpy==5.3.1 numpy opencv-python-headless scipy pillow huggingface_hub requests onnxruntime
if python3 $D/farm3.py get $T/kit.tar 3d/kit.tar; then tar xf $T/kit.tar -C $B3D_HOME; rm $T/kit.tar; else bash $D/setup.sh; fi; [ -d $B3D_HOME/mocap ] || { python3 $D/farm3.py get $T/mocap.tar 3d/mocap.tar && tar xf $T/mocap.tar -C $B3D_HOME; }   # recorded human movement (mocap3.py)
python3 $D/farm3.py get $T/skins.tar 3d/skins.tar && tar xf $T/skins.tar -C $B3D_HOME && rm $T/skins.tar || echo "no extra skins: they are made again on first use"   # finished skins newer than the kit (Karna, Dec 23 2026)
ls $B3D_HOME; echo "ready: export B3D_HOME=$B3D_HOME"
