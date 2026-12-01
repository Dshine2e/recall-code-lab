import sys
from collections import deque

def main():
    data = sys.stdin.buffer.read().split()
    n, m, k = int(data[0]), int(data[1]), int(data[2])
    adj = [[] for _ in range(n + 1)]
    pos = 3
    for _ in range(m):
        u, v = int(data[pos]), int(data[pos + 1])
        pos += 2
        adj[u].append(v)
        adj[v].append(u)
    stations = sorted(set(int(x) for x in data[pos:pos + k]))
    dist = [-1] * (n + 1)
    owner = [-1] * (n + 1)
    q = deque()
    for s in stations:
        dist[s] = 0
        owner[s] = s
        q.append(s)
    while q:
        u = q.popleft()
        for v in adj[u]:
            if dist[v] == -1:
                dist[v] = dist[u] + 1
                owner[v] = owner[u]
                q.append(v)
            elif dist[v] == dist[u] + 1 and owner[u] < owner[v]:
                owner[v] = owner[u]
    sys.stdout.write("\n".join(f"{owner[i]} {dist[i]}" for i in range(1, n + 1)) + "\n")

main()
