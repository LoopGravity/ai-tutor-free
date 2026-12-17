#!/bin/bash
cd /workspace/aafs/run
for m in phases/*/*/code/main.py; do
  d=$(dirname $m); s=$(date +%s.%N)
  (cd $d && timeout 90 python3 main.py > /workspace/aafs/outs/$(echo $d | tr '/' '_').out 2>&1 < /dev/null); rc=$?
  echo "$rc $(printf '%.1f' $(echo "$(date +%s.%N)-$s"|bc)) $d"
done
