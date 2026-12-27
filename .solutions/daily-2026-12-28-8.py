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
    shelters = sorted(int(x) for x in data[pos:pos + k])
    dist = [-1] * (n + 1)
    owner = [0] * (n + 1)
    dq = deque()
    for s in shelters:
        dist[s] = 0
        owner[s] = s
        dq.append(s)
    while dq:
        u = dq.popleft()
        for v in adj[u]:
            if dist[v] == -1:
                dist[v] = dist[u] + 1
                owner[v] = owner[u]
                dq.append(v)
    out = []
    for i in range(1, n + 1):
        out.append("-1" if dist[i] == -1 else f"{dist[i]} {owner[i]}")
    sys.stdout.write("\n".join(out) + "\n")

main()
