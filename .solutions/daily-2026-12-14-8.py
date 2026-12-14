import sys
from collections import deque


def main():
    data = sys.stdin.buffer.read().split()
    n = int(data[0])
    adj = [[] for _ in range(n + 1)]
    pos = 1
    for _ in range(n - 1):
        u, v = int(data[pos]), int(data[pos + 1])
        pos += 2
        adj[u].append(v)
        adj[v].append(u)
    parent = [0] * (n + 1)
    depth = [-1] * (n + 1)
    kids = [0] * (n + 1)
    depth[1] = 0
    dq = deque([1])
    while dq:
        u = dq.popleft()
        for v in adj[u]:
            if depth[v] < 0:
                depth[v] = depth[u] + 1
                parent[v] = u
                kids[u] += 1
                dq.append(v)
    level = [0] * (n + 1)
    for v in range(1, n + 1):
        level[depth[v]] += 1
    q = int(data[pos])
    pos += 1
    out = []
    for _ in range(q):
        x = int(data[pos])
        pos += 1
        if x == 1:
            out.append("0 0")
        else:
            out.append(f"{depth[x]} {level[depth[x]] - kids[parent[x]]}")
    sys.stdout.write("\n".join(out) + "\n")


main()
