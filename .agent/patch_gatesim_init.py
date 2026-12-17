from pathlib import Path
p = Path('/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu/sources/tools/gatesim/gatesim.cpp')
t = p.read_text()
if 'init_ones' in t:
    print('already patched')
else:
    t = t.replace('  int nets = 0, const0 = -1, const1 = -1;\n',
                  '  int nets = 0, const0 = -1, const1 = -1;\n  std::vector<int> init_ones;  /* S <net>: initial value 1 */\n', 1)
    t = t.replace('    } else if (tag == "M") {',
                  '    } else if (tag == "S") {\n      int n; s >> n; init_ones.push_back(n);\n    } else if (tag == "M") {', 1)
    t = t.replace('  if (const1 >= 0) val[const1] = 1;\n',
                  '  if (const1 >= 0) val[const1] = 1;\n  for (int n : init_ones) if (n >= 0 && n < nets) val[n] = 1;\n', 1)
    p.write_text(t)
    print('gatesim.cpp patched')
