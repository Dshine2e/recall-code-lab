import sys
from bisect import bisect_left

def main():
    data = sys.stdin.buffer.read().split()
    n, q = int(data[0]), int(data[1])
    pm = []
    cur = None
    for i in range(n):
        x = int(data[2 + i])
        if cur is None or x > cur:
            cur = x
        pm.append(cur)
    out = []
    for k in range(q):
        h = int(data[2 + n + k])
        p = bisect_left(pm, h)
        out.append(str(p + 1) if p < n else "-1")
    sys.stdout.write("\n".join(out) + "\n")

main()
