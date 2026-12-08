import sys

def main():
    data = sys.stdin.buffer.read().split()
    n = int(data[0])
    p = [0] + [int(x) for x in data[1:1 + n]]
    adj = [[] for _ in range(n + 1)]
    pos = 1 + n
    for _ in range(n - 1):
        a, b, w = int(data[pos]), int(data[pos + 1]), int(data[pos + 2])
        pos += 3
        adj[a].append((b, w))
        adj[b].append((a, w))
    parent = [0] * (n + 1)
    pw = [0] * (n + 1)
    order = []
    seen = [False] * (n + 1)
    seen[1] = True
    stack = [1]
    while stack:
        u = stack.pop()
        order.append(u)
        for v, w in adj[u]:
            if not seen[v]:
                seen[v] = True
                parent[v] = u
                pw[v] = w
                stack.append(v)
    sub = p[:]
    down = [0] * (n + 1)
    for u in reversed(order):
        if u != 1:
            par = parent[u]
            sub[par] += sub[u]
            down[par] += down[u] + sub[u] * pw[u]
    total = sub[1]
    cost = [0] * (n + 1)
    cost[1] = down[1]
    for u in order:
        if u != 1:
            cost[u] = cost[parent[u]] + pw[u] * (total - 2 * sub[u])
    best = 1
    for v in range(2, n + 1):
        if cost[v] < cost[best]:
            best = v
    sys.stdout.write(f"{cost[best]} {best}\n" + " ".join(map(str, cost[1:])) + "\n")

main()
