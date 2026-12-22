import sys


def main():
    data = sys.stdin.buffer.read().split()
    n, m = int(data[0]), int(data[1])
    INF = float("inf")
    d = [[INF] * n for _ in range(n)]  # 대각선도 INF: 간선을 하나 이상 지나 돌아오는 길만 센다
    pos = 2
    for _ in range(m):
        u, v, w = int(data[pos]) - 1, int(data[pos + 1]) - 1, int(data[pos + 2])
        pos += 3
        if w < d[u][v]:
            d[u][v] = w
    for k in range(n):
        dk = d[k]
        for i in range(n):
            dik = d[i][k]
            if dik == INF:
                continue
            di = d[i]
            d[i] = [a if a <= dik + b else dik + b for a, b in zip(di, dk)]
    cyc = [d[v][v] for v in range(n)]
    best = min(cyc)
    print(-1 if best == INF else best)
    print(" ".join("-1" if c == INF else str(c) for c in cyc))


main()
