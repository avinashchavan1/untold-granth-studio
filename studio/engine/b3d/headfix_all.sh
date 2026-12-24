#!/bin/bash
# several headfix lists one after the other on this machine: PART=2/5 bash headfix_all.sh <folder in the masters repo or -> <module>   ->  H60 (heads, 30 a second), M60k and M60b (lips and chin, 60 a second)
D=$(cd "$(dirname "$0")" && pwd); A=$(dirname $(ls $D/../../series/*/art/b3d/$2.py))
bash $D/headfix.sh $1 $2 karna $A/$2_heads.txt H60
N60=1 HEADBOX=mouth bash $D/headfix.sh $1 $2 karna $A/$2_mouth_karna.txt M60k
N60=1 HEADBOX=mouth bash $D/headfix.sh $1 $2 brahmana $A/$2_mouth_brahmana.txt M60b; echo EVERYTHING DONE
