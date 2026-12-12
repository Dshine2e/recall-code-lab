import sys


def main():
    data = sys.stdin.buffer.read().split()
    n = int(data[0])
    adj = [[] for _ in range(n + 1)]
    idx = 1
    for _ in range(n - 1):
        a, b = int(data[idx]), int(data[idx + 1])
        idx += 2
        adj[a].append(b)
        adj[b].append(a)
    # 반복 DFS 로 방문 순번(tin), 깊이, 부모 구하기
    tin = [0] * (n + 1)
    depth = [0] * (n + 1)
    parent = [0] * (n + 1)
    order = []
    stack = [1]
    seen = [False] * (n + 1)
    seen[1] = True
    while stack:
        v = stack.pop()
        tin[v] = len(order)
        order.append(v)
        for w in adj[v]:
            if not seen[w]:
                seen[w] = True
                parent[w] = v
                depth[w] = depth[v] + 1
                stack.append(w)
    # base[i] = order[i] 의 부모의 순번. 순번 u<v 이면 LCA 의 순번은 base[tin u + 1 .. tin v] 의 최솟값
    base = [0] * n
    for i in range(1, n):
        base[i] = tin[parent[order[i]]]
    sp = [base]
    k = 1
    while 2 * k <= n:
        prev = sp[-1]
        sp.append([x if x < y else y for x, y in zip(prev, prev[k:])])
        k *= 2

    def lca(u, v):
        if u == v:
            return u
        a, b = tin[u], tin[v]
        if a > b:
            a, b = b, a
        a += 1
        j = (b - a + 1).bit_length() - 1
        row = sp[j]
        x, y = row[a], row[b - (1 << j) + 1]
        return order[x if x < y else y]

    q = int(data[idx]); idx += 1
    out = []
    for _ in range(q):
        a, b, c, d = int(data[idx]), int(data[idx + 1]), int(data[idx + 2]), int(data[idx + 3])
        idx += 4
        top = max(depth[lca(a, b)], depth[lca(c, d)])
        cand = sorted((lca(a, c), lca(a, d), lca(b, c), lca(b, d)), key=lambda v: depth[v])
        u, v = cand[3], cand[2]
        if depth[v] < top and depth[u] < top:
            out.append(0)
            continue
        if depth[v] < top:
            v = u
        w = lca(u, v)
        out.append(depth[u] + depth[v] - 2 * depth[w] + 1)
    sys.stdout.write("\n".join(map(str, out)) + "\n")


main()
