#!/usr/bin/env bash
cd /mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu || exit 1
grep -n 'Status' sources/shared/python/soc_ai_labs/litex_contract.py
echo '--- nano_chat_runtime imports ---'
head -20 sources/shared/python/soc_ai_labs/nano_chat_runtime.py
echo '--- all files in soc_ai_labs ---'
ls sources/shared/python/soc_ai_labs
