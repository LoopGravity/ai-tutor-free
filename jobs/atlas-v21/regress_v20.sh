#!/bin/bash
cd /workspace/ai-learning-atlas; PY=/workspace/qa-venv/bin/python
for q in qa12 qa13 qa14 qa15 qa16 qa17 qa18 qa19 qa20; do echo "== $q"; timeout 600 $PY scripts/qa/$q.py 2>&1 | tail -6; echo "exit=${PIPESTATUS[0]}"; done
echo "== qa9 --full"; timeout 1500 $PY scripts/qa/qa9.py --full 2>&1 | tail -8
echo "== linkcheck"; timeout 2400 python3 scripts/linkcheck.py 2>&1 | tail -8
echo ALLDONE
