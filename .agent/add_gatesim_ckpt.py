# -*- coding: utf-8 -*-
# Add --ckpt FILE / --ckpt-every N checkpoint+resume support to gatesim.
# State saved (binary, little-endian): all net state + macro memories + counters
# + trace stream position, so a killed run (e.g. WSL restart) can resume.
import io, sys

p = '/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu/sources/tools/gatesim/gatesim.cpp'
src = io.open(p, encoding='utf-8').read()
orig = src

# ---- 1. option declarations ----
old = '  std::string qualify_path;\n  FILE *mlog = nullptr;\n'
new = '  std::string qualify_path, ckpt_path;\n  long ckpt_every = 0;\n  FILE *mlog = nullptr;\n'
assert src.count(old) == 1, src.count(old)
src = src.replace(old, new)

# ---- 2. option parsing ----
old = '    } else { std::fprintf(stderr, "unknown option %s\\n", a.c_str()); return 2; }\n'
new = ('    } else if (a == "--ckpt" && i + 1 < argc) ckpt_path = argv[++i];\n'
       '    else if (a == "--ckpt-every" && i + 1 < argc) ckpt_every = std::atol(argv[++i]);\n'
       '    else { std::fprintf(stderr, "unknown option %s\\n", a.c_str()); return 2; }\n')
assert src.count(old) == 1, src.count(old)
src = src.replace(old, new)

# ---- 3. header pre-read + checkpoint load + save, inserted before the main loop ----
old = ('  long cursor = 0, last_selected = selected.empty() ? -1 : *selected.rbegin();\n'
       '  bool stopped = false;\n'
       '  while (std::getline(stim, line)) {\n')
assert src.count(old) == 1, src.count(old)

block = r'''  long cursor = 0, last_selected = selected.empty() ? -1 : *selected.rbegin();
  long last_ckpt = 0;
  bool stopped = false;

  // ---- pre-read the trace header (L lines) so a resume can seek mid-file ----
  {
    std::streampos hpos = stim.tellg();
    while (std::getline(stim, line)) {
      if (line.empty()) { hpos = stim.tellg(); continue; }
      std::istringstream s(line); s >> tag;
      if (tag != "L") { stim.clear(); stim.seekg(hpos); break; }
      std::string dir, port; int w; s >> dir >> port >> w;
      if (dir == "I") expand(port, w, in_nets);
      else if (dir == "O") expand(port, w, out_nets);
      else if (dir == "C") clock_net = ports.at(port)[0];
      hpos = stim.tellg();
    }
  }

  auto save_ckpt = [&]() {
    if (ckpt_path.empty()) return;
    std::string tmp = ckpt_path + ".tmp";
    FILE *f = std::fopen(tmp.c_str(), "wb");
    if (!f) { std::fprintf(stderr, "checkpoint write failed: %s\n", tmp.c_str()); return; }
    auto wraw = [&](const void *q, size_t n) { if (n) std::fwrite(q, 1, n, f); };
    auto w64 = [&](uint64_t v) { wraw(&v, 8); };
    auto wlong = [&](long v) { wraw(&v, sizeof(long)); };
    wraw("GSIMCKPT1", 10);
    w64(uint64_t(nets));
    wraw(val.data(), nets);
    wraw(tc.data(), size_t(nets) * 8);
    wraw(t1.data(), size_t(nets) * 8);
    wraw(last_t.data(), size_t(nets) * 8);
    wraw(changed_epoch.data(), size_t(nets) * 4);
    w64(epoch); w64(now); w64(races); w64(conflicts);
    wlong(cycles); wlong(checked); wlong(mismatched); wlong(first_mismatch);
    w64(first_detail.size()); wraw(first_detail.data(), first_detail.size());
    wraw(flop_dirty.data(), flops.size());
    w64(groups.size());
    for (auto &g : groups) { w64(g.dirty.size()); wraw(g.dirty.data(), g.dirty.size() * sizeof(int)); }
    w64(macros.size());
    for (auto &m : macros) {
      w64(uint64_t(m.dw)); w64(uint64_t(m.aw)); w64(uint64_t(m.nwm));
      w64(uint64_t(m.csb0_r)); w64(uint64_t(m.csb1_r));
      w64(uint64_t(m.addr0_r)); w64(uint64_t(m.addr1_r));
      wraw(m.wmask0_r.data(), m.wmask0_r.size());
      wraw(m.din0_r.data(), m.din0_r.size());
      wraw(m.mem.data(), m.mem.size());
      w64(m.reads); w64(m.writes);
    }
    wlong(cursor);
    long long sp = (long long)(std::streamoff)stim.tellg();
    wraw(&sp, 8);
    w64(inputs_now.size()); wraw(inputs_now.data(), inputs_now.size());
    w64(cur_out.size()); wraw(cur_out.data(), cur_out.size());
    w64(uint64_t(current.index)); wlong(current.begin); wlong(current.end);
    wlong(current.checked); wlong(current.mismatched);
    w64(current.base_reads.size()); wraw(current.base_reads.data(), current.base_reads.size() * 8);
    w64(current.base_writes.size()); wraw(current.base_writes.data(), current.base_writes.size() * 8);
    w64(current.base_tc.size()); wraw(current.base_tc.data(), current.base_tc.size() * 8);
    w64(current.base_t1.size()); wraw(current.base_t1.data(), current.base_t1.size() * 8);
    w64(active == &current ? 1 : 0);
    wlong(mismatch_log);
    w64(0xFFFFFFFFULL);
    std::fclose(f);
    std::rename(tmp.c_str(), ckpt_path.c_str());
    std::fprintf(stderr, "CKPT cursor=%ld cycles=%ld checked=%ld mismatched=%ld\n", cursor, cycles, checked, mismatched);
  };

  if (!ckpt_path.empty()) {
    std::ifstream cf(ckpt_path, std::ios::binary);
    if (cf) {
      char magic[10]; cf.read(magic, 10);
      if (cf.gcount() != 10 || std::memcmp(magic, "GSIMCKPT1", 10) != 0) { std::fprintf(stderr, "bad checkpoint %s\n", ckpt_path.c_str()); return 9; }
      auto rraw = [&](void *q, size_t n) { if (n) cf.read((char *)q, n); };
      auto r64 = [&]() { uint64_t v = 0; cf.read((char *)&v, 8); return v; };
      auto rlong = [&]() { long v = 0; cf.read((char *)&v, sizeof(long)); return v; };
      long cn = (long)r64();
      if (cn != nets) { std::fprintf(stderr, "checkpoint nets %ld != %d\n", cn, nets); return 9; }
      rraw(val.data(), nets);
      rraw(tc.data(), size_t(nets) * 8);
      rraw(t1.data(), size_t(nets) * 8);
      rraw(last_t.data(), size_t(nets) * 8);
      rraw(changed_epoch.data(), size_t(nets) * 4);
      epoch = (uint32_t)r64();
      now = r64(); races = r64(); conflicts = r64();
      cycles = rlong(); checked = rlong(); mismatched = rlong(); first_mismatch = rlong();
      size_t dl = (size_t)r64(); first_detail.assign(dl, '\0'); rraw(&first_detail[0], dl);
      rraw(flop_dirty.data(), flops.size());
      size_t ng = (size_t)r64();
      if (ng != groups.size()) { std::fprintf(stderr, "checkpoint groups %zu != %zu\n", ng, groups.size()); return 9; }
      for (auto &g : groups) { size_t n = (size_t)r64(); g.dirty.assign(n, 0); rraw(g.dirty.data(), n * sizeof(int)); }
      size_t nm = (size_t)r64();
      if (nm != macros.size()) { std::fprintf(stderr, "checkpoint macros %zu != %zu\n", nm, macros.size()); return 9; }
      for (auto &m : macros) {
        (void)r64(); (void)r64(); (void)r64();
        m.csb0_r = int(r64()); m.csb1_r = int(r64());
        m.addr0_r = uint32_t(r64()); m.addr1_r = uint32_t(r64());
        rraw(m.wmask0_r.data(), m.wmask0_r.size());
        rraw(m.din0_r.data(), m.din0_r.size());
        rraw(m.mem.data(), m.mem.size());
        m.reads = r64(); m.writes = r64();
      }
      cursor = rlong();
      long long sp = 0;
      rraw(&sp, 8);
      size_t ni = (size_t)r64();
      if (ni != in_nets.size()) { std::fprintf(stderr, "checkpoint input width mismatch\n"); return 9; }
      inputs_now.assign(ni, 0); rraw(inputs_now.data(), ni);
      size_t no = (size_t)r64();
      if (no != out_nets.size()) { std::fprintf(stderr, "checkpoint output width mismatch\n"); return 9; }
      cur_out.assign(no, 0); rraw(cur_out.data(), no);
      current.index = (long)r64(); current.begin = rlong(); current.end = rlong();
      current.checked = rlong(); current.mismatched = rlong();
      {
        size_t n = (size_t)r64(); current.base_reads.assign(n, 0); rraw(current.base_reads.data(), n * 8);
        n = (size_t)r64(); current.base_writes.assign(n, 0); rraw(current.base_writes.data(), n * 8);
        n = (size_t)r64(); current.base_tc.assign(n, 0); rraw(current.base_tc.data(), n * 8);
        n = (size_t)r64(); current.base_t1.assign(n, 0); rraw(current.base_t1.data(), n * 8);
      }
      active = r64() ? &current : nullptr;
      mismatch_log = rlong();
      uint64_t endm = r64();
      if (endm != 0xFFFFFFFFULL) { std::fprintf(stderr, "checkpoint truncated\n"); return 9; }
      stim.clear(); stim.seekg((std::streamoff)sp);
      last_ckpt = cursor;
      { FILE *fx = std::fopen((out_dir + "/mismatch.log").c_str(), "a"); if (fx) { mlog = fx; } }
      std::fprintf(stderr, "RESUME cursor=%ld cycles=%ld checked=%ld mismatched=%ld\n", cursor, cycles, checked, mismatched);
    }
  }

  while (std::getline(stim, line)) {
'''

src = src.replace(old, block)

# ---- 4. periodic checkpoint trigger at the end of the loop body ----
old = '    } else if (tag == "E") { end_cycle = k; break; }\n  }\n'
new = ('    } else if (tag == "E") { end_cycle = k; break; }\n'
       '    if (ckpt_every > 0 && !ckpt_path.empty() && cursor - last_ckpt >= ckpt_every) { last_ckpt = cursor; save_ckpt(); }\n'
       '  }\n')
assert src.count(old) == 1, src.count(old)
src = src.replace(old, new)

if src == orig:
    print('NOTHING CHANGED')
    sys.exit(1)

io.open(p, 'w', encoding='utf-8', newline='').write(src)
print('patched', p, len(orig), '->', len(src))
