#!/bin/bash
cd /workspace/ai-learning-atlas; PY=/workspace/qa-venv/bin/python
for q in qa12 qa13 qa14 qa15 qa16 qa17 qa18 qa19 qa20 qa21; do echo "== $q"; timeout 600 $PY scripts/qa/$q.py 2>&1 | tail -6; echo "exit=${PIPESTATUS[0]}"; done
echo "== validate_content"; python3 scripts/qa/validate_content.py 2>&1 | tail -3; echo "exit=${PIPESTATUS[0]}"
echo "== test_snippets"; $PY scripts/v9/test_snippets.py 2>&1 | python3 -c "import sys,json;d=json.load(sys.stdin);print({k:(v if not isinstance(v,list) else len(v)) for k,v in d.items()}, 'failures', d['failures'])"; 
echo "== chk21"; (cd scripts/v21 && for g in g21a g21b g21c; do python3 chk21.py $g | rg -v OK; done; echo chk21 done)
echo "== qa9 --full"; timeout 1500 $PY scripts/qa/qa9.py --full 2>&1 | tail -8
echo "== linkcheck"; timeout 2400 python3 scripts/linkcheck.py 2>&1 | tail -8
echo ALLDONE
