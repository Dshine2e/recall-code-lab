import sys


def main():
    data = sys.stdin.buffer.read().split()
    n = int(data[0])
    adj = [[] for _ in range(n + 1)]
    p = 1
    for _ in range(n - 1):
        u, v, w = int(data[p]), int(data[p + 1]), int(data[p + 2])
        p += 3
        adj[u].append((v, w))
        adj[v].append((u, w))
    depth = [0] * (n + 1)
    dist = [0] * (n + 1)
    first = [0] * (n + 1)
    euler = []
    SH = 20
    # 반복 DFS 로 오일러 경로(들어갈 때와 자식에서 돌아올 때마다 기록)
    visited = [False] * (n + 1)
    visited[1] = True
    stack = [(1, 0)]
    first[1] = 0
    euler.append(1)
    it = [0] * (n + 1)
    while stack:
        u, par = stack[-1]
        if it[u] < len(adj[u]):
            v, w = adj[u][it[u]]
            it[u] += 1
            if v == par:
                continue
            depth[v] = depth[u] + 1
            dist[v] = dist[u] + w
            first[v] = len(euler)
            euler.append((depth[v] << SH) | v)
            stack.append((v, u))
        else:
            stack.pop()
            if stack:
                pu = stack[-1][0]
                euler.append((depth[pu] << SH) | pu)
    euler[0] = (0 << SH) | 1
    table = [euler]
    k = 1
    m = len(euler)
    while 2 * k <= m:
        prev = table[-1]
        table.append([a if a < b else b for a, b in zip(prev, prev[k:])])
        k *= 2
    mask = (1 << SH) - 1

    def lca(a, b):
        x, y = first[a], first[b]
        if x > y:
            x, y = y, x
        j = (y - x + 1).bit_length() - 1
        row = table[j]
        s, t = row[x], row[y - (1 << j) + 1]
        return (s if s < t else t) & mask

    q = int(data[p])
    p += 1
    out = []
    for _ in range(q):
        a, b, c = int(data[p]), int(data[p + 1]), int(data[p + 2])
        p += 3
        x, y, z = lca(a, b), lca(b, c), lca(a, c)
        mid = x
        if depth[y] > depth[mid]:
            mid = y
        if depth[z] > depth[mid]:
            mid = z
        total = dist[a] + dist[b] + dist[c] - dist[x] - dist[y] - dist[z]
        out.append(f"{mid} {total}")
    sys.stdout.write("\n".join(out) + "\n")


main()
