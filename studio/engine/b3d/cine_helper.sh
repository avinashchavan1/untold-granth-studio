#!/bin/bash
# one machine's share of a film-camera scene: PART=2/5 bash cine_helper.sh <folder in the masters repo> <module> <reel dir> <frames folder name> <actor,actor>     (kit first: helper.sh / farm3.py kit). No repo folder ("-") = keep the frames here.
D=$(cd "$(dirname "$0")" && pwd); export B3D_HOME=${B3D_HOME:-$HOME/b3d_farm/b3}; T=$(dirname $B3D_HOME); O=${OUT:-$T}/$4; mkdir -p $O; ART=$(dirname $(ls $D/../../series/*/art/b3d/$2.py)); export PYTHONPATH=$D:$ART
python3 -c 'import bpy, cv2, scipy' 2>/dev/null || pip install -q bpy==5.3.1 numpy opencv-python-headless scipy pillow huggingface_hub requests onnxruntime
[ -d $B3D_HOME/blhome ] || { mkdir -p $T; (cd $T && python3 $D/farm3.py get $T/kit.tar $1/kit.tar && tar xf kit.tar && rm kit.tar); }
[ -n "$AUDIO" ] && { mkdir -p $3/audio/proc; python3 $D/farm3.py get $T/audio_new.tar $1/$AUDIO && tar xf $T/audio_new.tar -C $3/audio/proc; }   # the voices and their letter timings
[ -d $T/audio ] && { mkdir -p $3/audio/proc; cp -n $T/audio/* $3/audio/proc/; }
[ "$1" != "-" ] && python3 $D/farm3.py back $O $1/$4${TAG}_part${PART%/*}_ mine   # what this machine had finished before a pause
K=${PART%/*}; go() { for k in 1 2 3; do nice -n 5 python3 $D/"$@" && return; echo "again: $*"; find $O -name '*.lock' -path "*$L*" -mmin +12 -delete; done; }
# LANES="karna;karna;brahmana surya set karna": each lane is one process that works through its list; two lanes on the same person share the pictures through the .lock files
if [ -n "$LANES" ]; then n=0; IFS=';' read -ra LA <<< "$LANES"; for l in "${LA[@]}"; do n=$((n+1)); (for w in $l; do L=_$w; if [ $w = set ]; then go cine_set.py $2 $O $SHOTS; else go cine3.py $2 $w $O $SHOTS; fi; done > $O/lane$n.log 2>&1) & done
else for w in ${5//,/ }; do L=_$w go cine3.py $2 $w $O > $O/$w.log 2>&1 & done; L=_set go cine_set.py $2 $O > $O/set.log 2>&1 & fi
n=0; while [ -n "$(jobs -rp)" ]; do sleep 60; n=$((n+1)); echo "$(TZ=Asia/Kolkata date +%H:%M) frames $(find $O -name '????.png' | wc -l)"; [ "$1" != "-" ] && [ $((n%10)) = 0 ] && python3 $D/farm3.py keep $O $1/$4${TAG}_part$K; done; wait
[ "$1" != "-" ] && sleep 6 && python3 $D/farm3.py keep $O $1/$4${TAG}_part$K; echo ALL DONE part $K
