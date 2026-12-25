#!/bin/bash
# progress.sh <frames folder> <folder in the masters repo> <helper number>: every 8 minutes sends "time, pictures per person" as one small file, so the main session can report without asking
D=$(cd "$(dirname "$0")" && pwd)
for i in $(seq 1 24); do
  (TZ=Asia/Kolkata date +%H:%M; for w in karna brahmana surya set; do echo "$w $(find $1 -path "*_$w/????.png" | wc -l)"; done; echo "errors $(cat $1/lane*.log | grep -c Traceback)") > $1/progress$3.txt
  python3 $D/farm3.py send $1/progress$3.txt $2/progress$3.txt >/dev/null 2>&1; sleep 480
done
