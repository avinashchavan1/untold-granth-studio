#!/bin/bash
# One machine's share of the river scene with recorded movement (60 fps): PART=1/5 bash studio/engine/b3d/share.sh <film module> <frames folder name>      (kit, voices and the movement clips come by themselves)
cd "$(dirname "$0")/../../.."; export B3D_HOME=${B3D_HOME:-$HOME/b3d_farm/b3} FPS60=1; T=$(dirname $B3D_HOME); mkdir -p $T
[ -d $B3D_HOME/blhome ] || (cd $T && python3 $OLDPWD/studio/engine/b3d/farm3.py get $T/kit.tar tmp/M22R/kit.tar && tar xf kit.tar && rm kit.tar)
[ -d $B3D_HOME/mocap ] || { python3 studio/engine/b3d/farm3.py get $T/mocap_clips.tar tmp/M22R/mocap_clips.tar && tar xf $T/mocap_clips.tar -C $B3D_HOME; }
export LANES="${LANES:-karna;karna;brahmana set karna}"   # a repair: LANES="karna;karna" SHOTS=R1 FRAMES=64-185 PART=1/3 bash share.sh m22s S3
bash studio/engine/b3d/cine_helper.sh ${TO:-tmp/M22R} $1 $PWD/studio/series/untold-mahabharata/reels/M22R $2 karna,brahmana
