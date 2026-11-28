import sys
from bisect import bisect_left
from itertools import compress

def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    n = data[0]
    rects = [data[1 + 4 * i: 5 + 4 * i] for i in range(n)]
    xs = sorted(set(v for r in rects for v in (r[0], r[2])))
    ys = sorted(set(v for r in rects for v in (r[1], r[3])))
    W, H = len(xs) - 1, len(ys) - 1
    grid = [bytearray(H) for _ in range(W)]
    for x1, y1, x2, y2 in rects:
        a, b = bisect_left(xs, x1), bisect_left(xs, x2)
        c, d = bisect_left(ys, y1), bisect_left(ys, y2)
        fill = b"\x01" * (d - c)
        for i in range(a, b):
            grid[i][c:d] = fill
    dys = [ys[j + 1] - ys[j] for j in range(H)]
    total = 0
    for i in range(W):
        total += (xs[i + 1] - xs[i]) * sum(compress(dys, grid[i]))
    print(total)

main()
