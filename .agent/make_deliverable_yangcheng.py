# -*- coding: utf-8 -*-
# Build a slim, rubric-oriented copy of the deliverables on the Desktop: ...\Desktop\yangcheng
import os, shutil, glob, re, sys
ROOT = '/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu/'
DST = '/mnt/c/Users/田家臣/Desktop/yangcheng/'
if os.path.isdir(DST):
    shutil.rmtree(DST)
os.makedirs(DST, exist_ok=True)

stats = {'files': 0, 'bytes': 0}
def ignore_factory(skip_dirs=()):
    def _ig(dirname, names):
        out = []
        for n in names:
            if n in skip_dirs or n == '__pycache__' or n.endswith('.pyc') or n.startswith('obj_dir'):
                out.append(n)
        return out
    return _ig

def copy_file(rel):
    s = os.path.join(ROOT, rel)
    if not os.path.exists(s):
        print('MISSING', rel); return
    d = os.path.join(DST, rel)
    os.makedirs(os.path.dirname(d), exist_ok=True)
    shutil.copy2(s, d)
    stats['files'] += 1; stats['bytes'] += os.path.getsize(s)

def copy_dir(rel, skip_dirs=()):
    s = os.path.join(ROOT, rel)
    if not os.path.isdir(s):
        print('MISSING DIR', rel); return
    d = os.path.join(DST, rel)
    os.makedirs(d, exist_ok=True)
    ign = ignore_factory(skip_dirs)
    for dirpath, dirnames, filenames in os.walk(s):
        dirnames[:] = [x for x in dirnames if x not in skip_dirs and x != '__pycache__' and not x.startswith('obj_dir')]
        for fn in filenames:
            if fn.endswith('.pyc'):
                continue
            sp = os.path.join(dirpath, fn)
            rp = os.path.relpath(sp, ROOT)
            dp = os.path.join(DST, rp)
            os.makedirs(os.path.dirname(dp), exist_ok=True)
            shutil.copy2(sp, dp)
            stats['files'] += 1; stats['bytes'] += os.path.getsize(sp)

# ---- top-level docs / verification ----
for f in ['交付说明.md', '优化最终报告-技术交底书.md', 'SPEC.json', 'README.md', 'verify_all.sh',
          'verify_release.py', 'MANIFEST.sha256', 'release.json', 'evidence-index.json']:
    copy_file(f)
copy_file('cpu/REPORT.md')
shutil.copy2(os.path.join(DST, 'cpu/REPORT.md'), os.path.join(DST, 'REPORT-完整版.md'))
stats['files'] += 1; stats['bytes'] += os.path.getsize(os.path.join(ROOT, 'cpu/REPORT.md'))

# ---- cpu / gpu / data ----
for d in ['cpu/fw', 'cpu/vectors', 'cpu/model', 'cpu/tools', 'cpu/rtl', 'cpu/q412_rtl', 'cpu/figures',
          'cpu/evidence', 'gpu', 'data']:
    copy_dir(d)
# .agent: only the small build/verification scripts (skip the handoff notes, which carry self-score remarks)
for f in glob.glob(os.path.join(ROOT, '.agent/*.py')) + glob.glob(os.path.join(ROOT, '.agent/*.sh')):
    if os.path.isfile(f):
        copy_file(os.path.relpath(f, ROOT))
# skip the 711MB Verilator build dir inside cpu/evidence (copy_dir already ran; remove it)
big = os.path.join(DST, 'cpu/evidence/w8a8-first-case')
if os.path.isdir(big):
    for dirpath, dirnames, filenames in os.walk(big):
        for fn in filenames:
            stats['files'] -= 1; stats['bytes'] -= os.path.getsize(os.path.join(dirpath, fn))
    shutil.rmtree(big)
for f in ['cpu/README.md', 'cpu/答辩提纲.md', 'cpu/答辩讲稿.md']:
    copy_file(f)
for f in glob.glob(os.path.join(ROOT, 'cpu/*.sh')):
    copy_file(os.path.relpath(f, ROOT))

# ---- sources ----
for d in ['sources/shared', 'sources/software', 'sources/integration', 'sources/scripts', 'sources/tools',
          'sources/tests', 'sources/grading', 'sources/ppa', 'sources/exercises']:
    copy_dir(d)
for f in ['sources/task.md', 'sources/pyproject.toml', 'sources/requirements.txt', 'sources/requirements-lock.txt',
          'sources/requirements-bootstrap-lock.txt', 'sources/sbom.spdx.json',
          'sources/third_party/src/vortex/hw/rtl/core/w8a8_lane.sv',
          'sources/third_party/src/vortex/hw/rtl/core/VX_alu_muldiv.sv',
          'sources/third_party/src/vortex/sim/rtlsim/rtlsim_shim.sv']:
    copy_file(f)

# ---- gate ----
for d in ['gate/models', 'gate/work/program-opt', 'gate/work/program-nano', 'gate/work/program-soc-pnr',
          'gate/unit-program-gpu-eni']:
    copy_dir(d)
copy_file('gate/unit-tb/out/window.saif')
copy_file('gate/variants/w8a8_lane_pipe.v')
# gate top-level files (<= 2MB)
for f in glob.glob(os.path.join(ROOT, 'gate/*')):
    if os.path.isfile(f) and os.path.getsize(f) <= 2 * 1024 * 1024:
        copy_file(os.path.relpath(f, ROOT))
# gate/soc: netlists + traces + small text files (skip *_clean.v duplicates and rtl_778f)
for f in glob.glob(os.path.join(ROOT, 'gate/soc/*')):
    if not os.path.isfile(f):
        continue
    n = os.path.basename(f)
    if n.endswith('_clean.v'):
        continue
    copy_file(os.path.relpath(f, ROOT))
# gate/pnr: signoff reports + tcl + unit netlists
for f in glob.glob(os.path.join(ROOT, 'gate/pnr/*')):
    n = os.path.basename(f)
    if not os.path.isfile(f):
        continue
    if n.endswith('.rpt') or n.endswith('.tcl'):
        copy_file(os.path.relpath(f, ROOT))
    elif n.startswith('unit_') and n.endswith('.v') and n != 'unit_placed.v':
        copy_file(os.path.relpath(f, ROOT))
# gate/logs: all small logs (<= 3MB) ; skip the giant traces / dumps
for f in glob.glob(os.path.join(ROOT, 'gate/logs/*')):
    if os.path.isfile(f) and os.path.getsize(f) <= 3 * 1024 * 1024:
        copy_file(os.path.relpath(f, ROOT))
# gatesim result JSONs of every out-* dir + the big unit-tb SAIF already copied
for f in glob.glob(os.path.join(ROOT, 'gate/out-*/gatesim.json')):
    copy_file(os.path.relpath(f, ROOT))
for f in glob.glob(os.path.join(ROOT, 'gate/out-*/summary.json')):
    copy_file(os.path.relpath(f, ROOT))
# one cited physical file
copy_file('physical/cpu/top/6_final.v.gz')

print('copied files: %d, total %.1f MB' % (stats['files'], stats['bytes'] / 1e6))
