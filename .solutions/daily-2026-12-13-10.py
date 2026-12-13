import sys
from bisect import bisect_right

def sums(items):
    ws, vs = [0], [0]
    for w, v in items:
        ws += [x + w for x in ws]
        vs += [x + v for x in vs]
    return ws, vs

def main():
    data = sys.stdin.buffer.read().split()
    n, cap = int(data[0]), int(data[1])
    items = [(int(data[2 + 2 * i]), int(data[3 + 2 * i])) for i in range(n)]
    aw, av = sums(items[: n // 2])
    bw, bv = sums(items[n // 2:])
    order = sorted(range(len(bw)), key=bw.__getitem__)
    sw = [bw[i] for i in order]
    best_v = []
    cur = -1
    for i in order:
        if bv[i] > cur:
            cur = bv[i]
        best_v.append(cur)
    ans = 0
    for w, v in zip(aw, av):
        if w > cap:
            continue
        j = bisect_right(sw, cap - w) - 1
        if v + best_v[j] > ans:
            ans = v + best_v[j]
    print(ans)

main()
