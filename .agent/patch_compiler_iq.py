from pathlib import Path
p = Path('/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu/sources/scripts/student_mini_gatesim.py')
t = p.read_text()
if 'q_to_iq' in t:
    print('already patched')
else:
    # 1) create the map near the other collections
    t = t.replace("    elements, flops, macros = [], [], []\n",
                  "    elements, flops, macros = [], [], []\n    q_to_iq = {}\n", 1)
    # 2) record Q net -> iq net when a flop is built
    t = t.replace("""                    flops.append(dict(clk=pin_net[clk_pin], pol=pol, iq=iq, ns=fn(ff['next_state']), clr=fn(ff['clear']), pre=fn(ff['preset'])))""",
                  """                    flops.append(dict(clk=pin_net[clk_pin], pol=pol, iq=iq, ns=fn(ff['next_state']), clr=fn(ff['clear']), pre=fn(ff['preset'])))
                    if 'Q' in pin_net:
                        q_to_iq[pin_net['Q']] = iq""", 1)
    # 3) in the init handling, redirect Q net ids to their iq net id
    t = t.replace("""                    if bits[width - 1 - k] == '1' and bname in id_of:
                        p.write(f"S {id_of[bname]}\\n")""",
                  """                    if bits[width - 1 - k] == '1' and bname in id_of:
                        nid = id_of[bname]
                        p.write(f"S {q_to_iq.get(nid, nid)}\\n")""", 1)
    p.write_text(t)
    print('compiler patched for q->iq init')
