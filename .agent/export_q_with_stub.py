# -*- coding: utf-8 -*-
# Wrapper: export a NanoChat native image for an arbitrary question.
# Injects the missing soc_ai_labs.deepseek_v32 module (same stub as .agent/open_q_nano2.py).
import sys, types, runpy
ROOT = '/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu'
stub = types.ModuleType('soc_ai_labs.deepseek_v32')
class _Status: pass
stub.Status = _Status
sys.modules.setdefault('soc_ai_labs.deepseek_v32', stub)
CAND = ROOT + '/sources/build/student-mini/native-nano/876398eac822028468e275044f350988a847429d5c3a2f3aed2be1e74ca47572/candidate.json'
sys.argv = [ROOT + '/sources/scripts/export_student_mini_native_image.py', '--candidate', CAND, '--question', sys.argv[1]]
runpy.run_path(ROOT + '/sources/scripts/export_student_mini_native_image.py', run_name='__main__')
