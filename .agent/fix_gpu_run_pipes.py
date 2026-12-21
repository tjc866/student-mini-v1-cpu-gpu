from pathlib import Path
p = Path('/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu/gpu/run.sh')
t = p.read_text()
if 'vortex/hw/rtl/core/int32_scale_to_q5_11_pipe.sv' not in t:
    t = t.replace('"$RTL/int32_scale_to_q5_11_pipe.sv"',
                  '"$ROOT/sources/third_party/src/vortex/hw/rtl/core/int32_scale_to_q5_11_pipe.sv"')
    t = t.replace('"$RTL/q22_requantize_int8_pipe.sv"',
                  '"$ROOT/sources/third_party/src/vortex/hw/rtl/core/q22_requantize_int8_pipe.sv"')
    p.write_text(t)
    print('updated')
