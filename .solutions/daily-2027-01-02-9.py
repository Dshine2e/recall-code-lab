import sys
data = sys.stdin.buffer.read().split()
n, m = int(data[0]), int(data[1])
INF = 1 << 62
SCALE = 1000  # 거리 * SCALE + 도로 수 (도로 수는 늘 SCALE 보다 작다)
d = [[INF] * n for _ in range(n)]
idx = 2
for _ in range(m):
    u, v, w = int(data[idx]) - 1, int(data[idx + 1]) - 1, int(data[idx + 2])
    idx += 3
    c = w * SCALE + 1
    if c < d[u][v]:
        d[u][v] = c
for k in range(n):
    dk = d[k]
    for i in range(n):
        dik = d[i][k]
        if dik >= INF:
            continue
        row = d[i]
        d[i] = [x if x <= dik + y else dik + y for x, y in zip(row, dk)]
out = []
best = INF
for i in range(n):
    c = d[i][i]
    if c >= INF:
        out.append("-1")
    else:
        out.append(f"{c // SCALE} {c % SCALE}")
        best = min(best, c)
out.append("-1" if best >= INF else f"{best // SCALE} {best % SCALE}")
print('\n'.join(out))
