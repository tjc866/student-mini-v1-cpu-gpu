#!/usr/bin/env bash
python3 - <<'PY'
try:
    import zstandard
    print('have zstandard')
except Exception as e:
    print('no zstandard:', e)
PY
python3 -m pip install --user --break-system-packages zstandard 2>&1 | tail -1
