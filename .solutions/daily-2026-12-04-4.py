import sys


def main():
    data = sys.stdin.buffer.read().split()
    n = int(data[0])
    w = [0] + [int(x) for x in data[1:1 + n]]
    adj = [[] for _ in range(n + 1)]
    p = 1 + n
    for _ in range(n - 1):
        a, b = int(data[p]), int(data[p + 1])
        p += 2
        adj[a].append(b)
        adj[b].append(a)
    parent = [0] * (n + 1)
    order = []
    seen = [False] * (n + 1)
    seen[1] = True
    stack = [1]
    while stack:
        u = stack.pop()
        order.append(u)
        for v in adj[u]:
            if not seen[v]:
                seen[v] = True
                parent[v] = u
                stack.append(v)
    sub = w[:]
    for u in reversed(order):
        if u != 1:
            sub[parent[u]] += sub[u]
    total = sub[1]
    best = None
    cnt = 0
    for u in range(2, n + 1):
        d = abs(total - 2 * sub[u])
        if best is None or d < best:
            best, cnt = d, 1
        elif d == best:
            cnt += 1
    print(best, cnt)


main()
