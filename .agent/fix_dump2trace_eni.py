from pathlib import Path
p = Path('/mnt/d/Tjc/yangchengshi/student-mini-v1-cpu-gpu/gate/unit-tb-gpu/dump2trace_gpu.py')
t = p.read_text()
if 'en_i' not in t:
    t = t.replace(
        'INPUTS = [("rst_ni", 1), ("in_valid_i", 1), ("in_op_i", 2), ("in_value_i", 64), ("in_scale_i", 32)]',
        'INPUTS = [("rst_ni", 1), ("en_i", 1), ("in_valid_i", 1), ("in_op_i", 2), ("in_value_i", 64), ("in_scale_i", 32)]')
    t = t.replace(
        '''            v = {"rst_ni": rst, "in_valid_i": iv, "in_op_i": op,
                 "in_value_i": val, "in_scale_i": sc}[name]''',
        '''            v = {"rst_ni": rst, "en_i": 1, "in_valid_i": iv, "in_op_i": op,
                 "in_value_i": val, "in_scale_i": sc}[name]''')
    p.write_text(t)
    print('dump2trace_gpu.py: added en_i (constant 1)')
else:
    print('already')
