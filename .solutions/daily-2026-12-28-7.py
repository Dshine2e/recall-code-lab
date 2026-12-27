import sys
from bisect import bisect_left

def main():
    data = sys.stdin.buffer.read().split()
    n, q = int(data[0]), int(data[1])
    st = sorted((int(data[2 + i]), i + 1) for i in range(n))
    xs = [p for p, _ in st]
    out = []
    for j in range(q):
        h = int(data[2 + n + j])
        i = bisect_left(xs, h)
        best = None
        if i < n:
            best = (xs[i] - h, xs[i], st[i][1])
        if i > 0:
            cand = (h - xs[i - 1], xs[i - 1], st[i - 1][1])
            if best is None or cand < best:
                best = cand
        out.append(f"{best[2]} {best[0]}")
    sys.stdout.write("\n".join(out) + "\n")

main()
