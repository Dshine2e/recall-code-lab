import sys
from collections import deque

def main():
    data = sys.stdin.buffer.read().split()
    n, m = int(data[0]), int(data[1])
    adj = [[] for _ in range(n + 1)]
    idx = 2
    for _ in range(m):
        a, b = int(data[idx]), int(data[idx + 1])
        idx += 2
        adj[a].append(b)
        adj[b].append(a)
    dist = [-1] * (n + 1)
    dist[n] = 0
    q = deque([n])
    while q:
        u = q.popleft()
        for v in adj[u]:
            if dist[v] < 0:
                dist[v] = dist[u] + 1
                q.append(v)
    if dist[1] < 0:
        print(-1)
        return
    path = [1]
    cur = 1
    while cur != n:
        best = n + 1
        want = dist[cur] - 1
        for v in adj[cur]:
            if dist[v] == want and v < best:
                best = v
        cur = best
        path.append(cur)
    print(dist[1])
    print(" ".join(map(str, path)))

main()
