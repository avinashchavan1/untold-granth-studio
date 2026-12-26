#!/bin/bash
# One machine's share of the river scene with recorded movement (60 fps): PART=1/5 bash studio/engine/b3d/share.sh <film module> <frames folder name>      (kit, voices and the movement clips come by themselves)
cd "$(dirname "$0")/../../.."; export B3D_HOME=${B3D_HOME:-$HOME/b3d_farm/b3} FPS60=1; T=$(dirname $B3D_HOME); mkdir -p $T
[ -d $B3D_HOME/blhome ] && [ -d $B3D_HOME/mocap ] || bash studio/engine/b3d/restore.sh   # the permanent kit (3d/), never a film's temporary folder: that one is deleted once the film is approved
export LANES="${LANES:-karna;karna;brahmana set karna}"   # a repair: LANES="karna;karna" SHOTS=R1 FRAMES=64-185 PART=1/3 bash share.sh m22s S3
bash studio/engine/b3d/cine_helper.sh ${TO:-tmp/M22R} $1 $PWD/studio/series/untold-mahabharata/reels/M22R $2 karna,brahmana
