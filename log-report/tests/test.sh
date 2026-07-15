#!/usr/bin/env bash
set -u

mkdir -p /logs/verifier

python3 -m pytest /tests/test_outputs.py \
    -rA \
    --ctrf=/logs/verifier/ctrf.json
pytest_status=$?

if [[ $pytest_status -eq 0 ]]; then
    printf '1\n' > /logs/verifier/reward.txt
else
    printf '0\n' > /logs/verifier/reward.txt
fi

# Harbor reads reward.txt; keep the verifier process itself successful so the
# recorded reward, rather than the shell exit status, determines the result.
exit 0
