#!/usr/bin/env bash
cd /mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu || exit 1
git add -u
git add -f gate/out-syn-pre/gatesim.json gate/out-syn-routed/gatesim.json 2>/dev/null
git add -f gate/logs/gatesim-syn-pre.log gate/logs/gatesim-syn-routed.log gate/logs/gpu-nano-porttrace-syn.log 2>/dev/null
git add -f .agent/gpu_nano_port_trace_syn.sh .agent/replay_syn_trace.sh .agent/short_syn_test.sh \
  .agent/medium_syn_test.sh .agent/update_reports_c31.py .agent/update_delivery_notes2.py \
  .agent/check_trace_syn_size.sh .agent/show_dpram_ifdefs.py .agent/untracked_size.py \
  .agent/make_deliverable_yangcheng.py .agent/collect_cited_paths.py .agent/cited_summary.py \
  .agent/git_audit.sh .agent/add_evidence_to_git.sh .agent/add_small_out_logs.sh \
  .agent/rezip_yangcheng.sh .agent/check_replay_proc.sh 2>/dev/null
echo "staged: $(git diff --cached --name-only | wc -l)"
git diff --cached --stat | tail -1
git commit -q -m "A3.5 GPU 补齐: 整颗 Vortex 布线后网表上 NanoChat tokens 复现 (15,682,686 拍 0 失配; 根因=RTL 仿真需用 -DSYNTHESIS 的综合配置); §C.31 + 交底书/交付说明"
git log --oneline -1
echo "unpushed: $(git log --oneline origin/main..HEAD | wc -l)"
