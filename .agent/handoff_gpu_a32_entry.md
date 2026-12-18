
## 追加：A3.2 GPU 开放问题 12/12 一致（2026-12-19 00:10）

- 8 个验证题 + 4 个词表外题在 Vortex NanoChat rtlsim 上全跑完（`.agent/gpu_a32_open_questions.sh`）：
  - 手搓 image：`.agent/make_question_image.py`（改 `user.utf8` + `prompt.tokens.u32` 段与头文件 #define；
    由 base image `0a7fb585` 复制并改 prompt；tokenizer 来自 native-nano `inputs.json`）→ `gate/logs/nano-q/qN/`
  - 跑：`.agent/gpu_run_image.sh`（换 image.bin/header → touch 3 个源文件 → `make -C ./tests/regression/nano run-rtlsim`）
  - 对照 C 参考答案（REPORT §C.9）：**12/12 token 一致**（8 验证题 + 4 词表外题都答出与 C 模型相同的 token：
    问候→23 52 109 4、身份→67 73 58 30 68 8 4、天气→67 69 84 …、算术→92 16 15 8 4、UNK→天气串）
- 证据：`gate/logs/gpu-nano-open-questions.txt`（各题 tokens）、`gate/logs/gpu-nano-open-compare.txt`、
  `gate/logs/gpu-q-qN.log`、`gate/logs/nano-q-build-N.log`
- 对照：`.agent/gpu_a32_compare.py`
