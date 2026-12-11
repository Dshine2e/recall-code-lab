import sys
from collections import deque


def bfs(grid, n, m, start):
    dist = [-1] * (n * m)
    dist[start] = 0
    q = deque([start])
    while q:
        cur = q.popleft()
        r, c = divmod(cur, m)
        nd = dist[cur] + 1
        if r > 0:
            nx = cur - m
            if dist[nx] < 0 and grid[nx] != "#":
                dist[nx] = nd
                q.append(nx)
        if r < n - 1:
            nx = cur + m
            if dist[nx] < 0 and grid[nx] != "#":
                dist[nx] = nd
                q.append(nx)
        if c > 0:
            nx = cur - 1
            if dist[nx] < 0 and grid[nx] != "#":
                dist[nx] = nd
                q.append(nx)
        if c < m - 1:
            nx = cur + 1
            if dist[nx] < 0 and grid[nx] != "#":
                dist[nx] = nd
                q.append(nx)
    return dist


def main():
    data = sys.stdin.read().split()
    n, m = int(data[0]), int(data[1])
    grid = "".join(data[2:2 + n])
    da = bfs(grid, n, m, grid.index("A"))
    db = bfs(grid, n, m, grid.index("B"))
    best, cnt = -1, 0
    for x, y in zip(da, db):
        if x < 0 or y < 0:
            continue
        t = x if x > y else y
        if best < 0 or t < best:
            best, cnt = t, 1
        elif t == best:
            cnt += 1
    if best < 0:
        print(-1)
    else:
        print(best, cnt)


main()
