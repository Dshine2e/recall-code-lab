import sys
from collections import deque


def main():
    data = sys.stdin.read().split()
    r, c, cap = int(data[0]), int(data[1]), int(data[2])
    grid = data[3:3 + r]
    k = cap + 1
    s = e = -1
    for i in range(r):
        for j in range(c):
            if grid[i][j] == "S":
                s = i * c + j
            elif grid[i][j] == "E":
                e = i * c + j
    cell = "".join(grid)
    dist = [-1] * (r * c * k)
    start = s * k + cap
    dist[start] = 0
    q = deque([start])
    while q:
        st = q.popleft()
        p, o = divmod(st, k)
        if p == e:
            print(dist[st])
            return
        d = dist[st] + 1
        i, j = divmod(p, c)
        for ni, nj in ((i - 1, j), (i + 1, j), (i, j - 1), (i, j + 1)):
            if not (0 <= ni < r and 0 <= nj < c):
                continue
            np = ni * c + nj
            ch = cell[np]
            if ch == "#":
                continue
            if ch == "~":
                if o == 0:
                    continue
                no = o - 1
            else:
                no = cap
            ns = np * k + no
            if dist[ns] < 0:
                dist[ns] = d
                q.append(ns)
    print(-1)


main()
