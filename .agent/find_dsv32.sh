#!/usr/bin/env bash
cd /mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu || exit 1
echo "--- deepseek_v32 ---"
find . -name 'deepseek_v32*' -not -path './sources/third_party/*' -not -path './sources/.venv/*' 2>/dev/null | head -5
echo "--- soc_ai_labs dirs ---"
find . -type d -name 'soc_ai_labs' -not -path './sources/third_party/*' -not -path './sources/.venv/*' 2>/dev/null | head -5
echo "--- litex_contract imports ---"
head -20 sources/shared/python/soc_ai_labs/litex_contract.py
