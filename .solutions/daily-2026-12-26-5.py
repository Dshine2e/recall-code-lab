import sys
from collections import deque

def main():
    data = sys.stdin.buffer.read().split()
    r, c = int(data[0]), int(data[1])
    W = c + 2
    grid = bytearray(b'#' * (W * (r + 2)))
    s = e = -1
    for i in range(r):
        row = data[2 + i]
        base = (i + 1) * W + 1
        grid[base:base + c] = row
        j = row.find(b'S')
        if j >= 0:
            s = base + j
        j = row.find(b'E')
        if j >= 0:
            e = base + j
    wall = 35
    dist = [-1] * len(grid)
    dist[e] = 0
    q = deque([e])
    steps = (W, -1, 1, -W)
    while q:
        v = q.popleft()
        nd = dist[v] + 1
        for d in steps:
            u = v + d
            if dist[u] < 0 and grid[u] != wall:
                dist[u] = nd
                q.append(u)
    if dist[s] < 0:
        print(-1)
        return
    moves = ((W, 'D'), (-1, 'L'), (1, 'R'), (-W, 'U'))
    path = []
    v = s
    while v != e:
        want = dist[v] - 1
        for d, ch in moves:
            u = v + d
            if dist[u] == want and grid[u] != wall:
                path.append(ch)
                v = u
                break
    print(len(path))
    print("".join(path))

main()
