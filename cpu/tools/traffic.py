"""统计两次 1000 题运行的访存流量，用于报告 §5 的数字核对。"""
import re
from pathlib import Path

PAT = re.compile(r"STUDENT_CPU ordinal=(\d+) .*?ibus_bytes=(\d+):(\d+) dbus_bytes=(\d+):(\d+)")


def totions(p):
    ib = db = n = 0
    for line in Path(p).read_text(encoding="utf-8", errors="replace").splitlines():
        m = PAT.search(line)
        if m:
            ib += (int(m.group(2)) << 32) | int(m.group(3))
            db += (int(m.group(4)) << 32) | int(m.group(5))
            n += 1
    return n, ib, db


def main():
    base = Path("sources/build/student-mini/cpu/fe398d1a4c184f65ee2136b244e984af3754947c54bb4fd1ddd75bc2f555707c/console.log")
    opt = Path("sources/build/student-mini/cpu/dc2ccfbd694e98562aabb83a0c4323cd39ccef13b8c944ffea7f26862c3448fe/console.log")
    n1, ib1, db1 = totions(base)
    n2, ib2, db2 = totions(opt)
    print("基线: %d 条  ibus=%d  dbus=%d" % (n1, ib1, db1))
    print("优化: %d 条  ibus=%d  dbus=%d" % (n2, ib2, db2))
    print("ibus 变化: %+.1f%%   dbus 变化: %+.1f%%" % ((ib2 - ib1) / ib1 * 100, (db2 - db1) / db1 * 100))


if __name__ == "__main__":
    main()
