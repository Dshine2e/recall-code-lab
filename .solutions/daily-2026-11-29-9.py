import sys

def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    n, m = data[0], data[1]
    INF = float("inf")
    d = [[INF] * n for _ in range(n)]
    for i in range(n):
        d[i][i] = 0
    edges = []
    same = {}
    for e in range(m):
        u, v, w = data[2 + 3 * e] - 1, data[3 + 3 * e] - 1, data[4 + 3 * e]
        edges.append((u, v, w))
        if w < d[u][v]:
            d[u][v] = d[v][u] = w
        key = (min(u, v), max(u, v), w)
        same[key] = same.get(key, 0) + 1
    for k in range(n):
        dk = d[k]
        for i in range(n):
            dik = d[i][k]
            if dik == INF:
                continue
            row = d[i]
            d[i] = [a if a <= dik + b else dik + b for a, b in zip(row, dk)]
    ans = []
    for idx, (u, v, w) in enumerate(edges):
        if w > d[u][v] or same[(min(u, v), max(u, v), w)] >= 2:
            ans.append(idx + 1)
            continue
        du, dv = d[u], d[v]
        for k in range(n):
            if k != u and k != v and du[k] + dv[k] == w:
                ans.append(idx + 1)
                break
    print(len(ans))
    if ans:
        print(" ".join(map(str, ans)))

main()
