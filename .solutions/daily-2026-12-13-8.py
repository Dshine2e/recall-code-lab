import sys
from collections import deque

def bfs(adj, n, src):
    d = [-1] * (n + 1)
    d[src] = 0
    dq = deque([src])
    while dq:
        u = dq.popleft()
        for v in adj[u]:
            if d[v] < 0:
                d[v] = d[u] + 1
                dq.append(v)
    return d

def main():
    data = sys.stdin.buffer.read().split()
    n, m, s, t = int(data[0]), int(data[1]), int(data[2]), int(data[3])
    adj = [[] for _ in range(n + 1)]
    idx = 4
    for _ in range(m):
        u, v = int(data[idx]), int(data[idx + 1])
        idx += 2
        adj[u].append(v)
        adj[v].append(u)
    ds = bfs(adj, n, s)
    if ds[t] < 0:
        print(-1)
        return
    dt = bfs(adj, n, t)
    D = ds[t]
    layer = [0] * (D + 1)
    on = []
    for v in range(1, n + 1):
        if ds[v] >= 0 and dt[v] >= 0 and ds[v] + dt[v] == D:
            on.append(v)
            layer[ds[v]] += 1
    must = [v for v in on if layer[ds[v]] == 1]
    print(D)
    print(len(on))
    print(" ".join(map(str, must)))

main()
