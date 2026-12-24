#!/bin/bash
# one machine's share of heads to do again: PART=2/5 bash headfix.sh <folder in the masters repo or -> <module> <who> <list file> <frames folder name>   (N60=1: the list counts 60 pictures a second; HEADBOX=mouth: only lips and chin) (needs the kit: cine_helper.sh put it there)
D=$(cd "$(dirname "$0")" && pwd); export B3D_HOME=${B3D_HOME:-$HOME/b3d_farm/b3}; T=$(dirname $B3D_HOME); O=${OUT:-$T}/$5; mkdir -p $O; export PYTHONPATH=$D:$(dirname $(ls $D/../../series/*/art/b3d/$2.py)); [ -n "$N60" ] && export FPS60=1 || unset FPS60; K=${PART%/*}
for n in 1 2 3; do (for k in 1 2 3; do nice -n 5 python3 $D/headfix.py make $2 $3 $O $4 && break; echo again; done > $O/lane$n.log 2>&1) & sleep 5; done
while [ -n "$(jobs -rp)" ]; do sleep 60; echo "$(TZ=Asia/Kolkata date +%H:%M) heads $(find $O -name '????.png' | wc -l)"; done; wait
grep -h "Error\|Traceback" $O/lane*.log | sort | uniq -c
[ "$1" = "-" ] || { cd $O; find . -name '????.png' -o -name box.txt | sort > list; tar cf part$K.tar -T list; python3 $D/farm3.py send $O/part$K.tar $1/$5_part$K.tar; }; echo ALL DONE heads $K: $(find $O -name '????.png' | wc -l)
