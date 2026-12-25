import sys

def main():
    data = sys.stdin.buffer.read().split()
    pos = 0
    n = int(data[pos]); pos += 1
    d = []
    for i in range(n + 1):
        d.append([int(x) for x in data[pos:pos + n + 1]])
        pos += n + 1
    pre = [0] * n
    for i in range(n):
        k = int(data[pos]); pos += 1
        for _ in range(k):
            pre[i] |= 1 << (int(data[pos]) - 1)
            pos += 1
    full = (1 << n) - 1
    INF = float('inf')
    size = 1 << n
    cost = [[INF] * n for _ in range(size)]
    ways = [[0] * n for _ in range(size)]
    for i in range(n):
        if pre[i] == 0:
            cost[1 << i][i] = d[0][i + 1]
            ways[1 << i][i] = 1
    dd = [row[1:] for row in d[1:]]
    for mask in range(1, size):
        cm = cost[mask]
        wm = ways[mask]
        cand = [j for j in range(n) if not (mask >> j) & 1 and pre[j] & mask == pre[j]]
        if not cand:
            continue
        for last in range(n):
            c = cm[last]
            if c == INF:
                continue
            w = wm[last]
            row = dd[last]
            for j in cand:
                nm = mask | (1 << j)
                nc = c + row[j]
                cj = cost[nm]
                if nc < cj[j]:
                    cj[j] = nc
                    ways[nm][j] = w
                elif nc == cj[j]:
                    ways[nm][j] += w
    best = INF
    cnt = 0
    for last in range(n):
        c = cost[full][last]
        if c == INF:
            continue
        c += d[last + 1][0]
        if c < best:
            best, cnt = c, ways[full][last]
        elif c == best:
            cnt += ways[full][last]
    if best == INF:
        print(-1)
    else:
        print(best, cnt)

main()
