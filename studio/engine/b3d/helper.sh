#!/bin/bash
# a helper machine renders some cuts of a 3D film: helper.sh <folder in the masters repo> <module> <reel dir> <cut,cut,...> [name of a new frames folder]    (kit made with farm3.py kit + send <kit.tar> <folder>/kit.tar)
set -e; D=$(cd "$(dirname "$0")" && pwd); export B3D_HOME=${B3D_HOME:-$HOME/b3d_farm/b3}; T=$(dirname $B3D_HOME); mkdir -p $T; cd $T
pip install -q bpy==5.3.1 numpy opencv-python-headless scipy pillow huggingface_hub requests onnxruntime
[ -d $B3D_HOME/blhome ] || { python3 $D/farm3.py get $T/kit.tar $1/kit.tar; tar xf $T/kit.tar; rm $T/kit.tar; }
mkdir -p $3/audio/proc; cp $T/audio/* $3/audio/proc/; exec python3 $D/farm3.py $2 $T/${5:-frames} $4 --push $1
