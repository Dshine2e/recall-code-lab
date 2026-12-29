import sys

data = sys.stdin.buffer.read().split()
n, m, r = int(data[0]), int(data[1]), int(data[2])
t = int(data[3])
vals = data[4:]
P = [[0] * (m + 1) for _ in range(n + 1)]
for i in range(n):
    row = P[i + 1]
    up = P[i]
    run = 0
    base = i * m
    for j in range(m):
        run += int(vals[base + j])
        row[j + 1] = up[j + 1] + run
cnt = 0
best = -1
bi = bj = 0
for i in range(n):
    r1 = max(0, i - r)
    r2 = min(n, i + r + 1)
    top = P[r1]
    bot = P[r2]
    for j in range(m):
        c1 = j - r if j > r else 0
        c2 = j + r + 1 if j + r + 1 < m else m
        s = bot[c2] - bot[c1] - top[c2] + top[c1]
        if s >= t:
            cnt += 1
        if s > best:
            best = s
            bi, bj = i, j
print(cnt)
print(best, bi + 1, bj + 1)
