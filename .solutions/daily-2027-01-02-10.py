import sys
from collections import deque
data = sys.stdin.read().split()
r, c, k = int(data[0]), int(data[1]), int(data[2])
g = data[3:3 + r]
K1 = k + 1
dist = [-1] * (r * c * K1)
seen_cell = [False] * (r * c)
sr = sc = tr = tc = 0
for i in range(r):
    for j in range(c):
        if g[i][j] == 'S':
            sr, sc = i, j
        elif g[i][j] == 'T':
            tr, tc = i, j
start = (sr * c + sc) * K1
dist[start] = 0
seen_cell[sr * c + sc] = True
q = deque([(sr, sc, 0)])
ans = -1
while q:
    x, y, u = q.popleft()
    d = dist[(x * c + y) * K1 + u]
    if x == tr and y == tc and ans == -1:
        ans = d
    for nx, ny in ((x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1)):
        if 0 <= nx < r and 0 <= ny < c:
            ch = g[nx][ny]
            if ch == '#':
                continue
            if ch == '*':
                nu = u + 1
                if nu > k:
                    continue
            else:
                nu = 0
            s = (nx * c + ny) * K1 + nu
            if dist[s] == -1:
                dist[s] = d + 1
                seen_cell[nx * c + ny] = True
                q.append((nx, ny, nu))
print(ans)
print(sum(seen_cell))
