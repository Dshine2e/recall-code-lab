import sys
from bisect import bisect_right


def main():
    data = sys.stdin.buffer.read().split()
    n = int(data[0])
    rec = {}
    p = 1
    for _ in range(n):
        name, t, v = data[p], int(data[p + 1]), data[p + 2]
        p += 3
        rec.setdefault(name, []).append((t, v))
    times = {}
    vals = {}
    for name, lst in rec.items():
        lst.sort()
        times[name] = [t for t, _ in lst]
        vals[name] = [v for _, v in lst]
    q = int(data[p])
    p += 1
    out = []
    for _ in range(q):
        name, t = data[p], int(data[p + 1])
        p += 2
        ts = times.get(name)
        if ts is None:
            out.append("NONE")
            continue
        k = bisect_right(ts, t)
        out.append(vals[name][k - 1].decode() if k else "NONE")
    sys.stdout.write("\n".join(out) + "\n")


main()
