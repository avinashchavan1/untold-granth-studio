#!/bin/bash
# the lips share of a machine that has no time for it: PART=4/20 bash headfix_rest.sh <folder in the masters repo> <module>   (4, 9, 14, 19 of 20 together = 4 of 5)
D=$(cd "$(dirname "$0")" && pwd); A=$(dirname $(ls $D/../../series/*/art/b3d/$2.py)); export N60=1 HEADBOX=mouth
bash $D/headfix.sh $1 $2 karna $A/$2_mouth_karna.txt M60kx
bash $D/headfix.sh $1 $2 brahmana $A/$2_mouth_brahmana.txt M60bx; echo EVERYTHING DONE
