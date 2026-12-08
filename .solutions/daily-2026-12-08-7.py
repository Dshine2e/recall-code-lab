import sys
from bisect import bisect_left

def main():
    data = sys.stdin.buffer.read().split()
    n, m = int(data[0]), int(data[1])
    st = sorted(map(int, data[2:2 + n]))
    out = []
    for k in range(m):
        x = int(data[2 + n + k])
        i = bisect_left(st, x)
        best = None
        if i > 0:
            best = st[i - 1]
        if i < n and (best is None or st[i] - x < x - best):
            best = st[i]
        out.append(f"{best} {abs(best - x)}")
    sys.stdout.write("\n".join(out) + "\n")

main()
