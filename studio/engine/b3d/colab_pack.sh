#!/bin/bash
# The <work folder> of colabfarm.py, made in a cloud session: bash colab_pack.sh <work folder> <series> <reel ID>       (again after a code change: only code.tar is made anew)
# parts/k.a? = 3d/kit.tar, parts/m.a? = 3d/skins.tar (+ mocap), both from the private masters repo in pieces of 90 MB; code.tar = engine + the series' people and film files + this reel's voices; setup.sh = colab_setup.sh
set -e; D=$(cd "$(dirname "$0")" && pwd); R=$(cd $D/../../.. && pwd); W=$(mkdir -p "$1" && cd "$1" && pwd); S=studio/series/$2; mkdir -p $W/parts $W/extra; cp $D/colab_setup.sh $W/setup.sh
if [ ! -f $W/parts/k.aa ]; then python3 $D/farm3.py get $W/kit.tar 3d/kit.tar; tar tf $W/kit.tar > $W/kit.list; split -b 90m $W/kit.tar $W/parts/k.; rm $W/kit.tar; fi
if [ ! -f $W/parts/m.aa ]; then python3 $D/farm3.py get $W/skins.tar 3d/skins.tar; grep -q '^mocap/' $W/kit.list || { python3 $D/farm3.py get $W/mocap.tar 3d/mocap.tar; tar Af $W/skins.tar $W/mocap.tar; rm $W/mocap.tar; }; split -b 90m $W/skins.tar $W/parts/m.; rm $W/skins.tar; fi
for t in dry_ground_01_diff.jpg belfast_sunset_puresky.hdr citrus_orchard_puresky.hdr kloofendal_48d_partly_cloudy_puresky.hdr; do grep -q "set/$t" $W/kit.list || echo "!! NOT IN THE KIT: set/$t"; done   # two of these were missing on the Mac, Jan 1 2027
cd $R; tar cf $W/code.tar --exclude=__pycache__ --exclude=node_modules channel.json studio/engine $S/art $S/cast $S/series.json $S/reels/$3 $(ls -d $S/reels/M22R/src $S/reels/M24/src $S/reels/M25/src $S/reels/M26/src 2>/dev/null); ls -la $W $W/parts; du -sh $W
