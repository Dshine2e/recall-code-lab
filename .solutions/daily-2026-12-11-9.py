import sys


def main():
    data = sys.stdin.buffer.read().split()
    pos = 0
    n, m = int(data[0]), int(data[1])
    pos = 2
    INF = float("inf")
    d = [[INF] * n for _ in range(n)]
    for i in range(n):
        d[i][i] = 0
    for _ in range(m):
        a, b, w = int(data[pos]) - 1, int(data[pos + 1]) - 1, int(data[pos + 2])
        pos += 3
        if w < d[a][b]:
            d[a][b] = d[b][a] = w
    # 플로이드 워셜: 경유 도시 k 를 바깥 반복에
    for k in range(n):
        dk = d[k]
        for i in range(n):
            row = d[i]
            dik = row[k]
            if dik == INF:
                continue
            d[i] = [x if x <= dik + y else dik + y for x, y in zip(row, dk)]
    q = int(data[pos])
    pos += 1
    out = []
    for _ in range(q):
        u, v, w = int(data[pos]) - 1, int(data[pos + 1]) - 1, int(data[pos + 2])
        pos += 3
        if w < d[u][v]:
            du = d[u][:]
            dv = d[v][:]
            for i in range(n):
                a = du[i] + w  # i → u → v
                b = dv[i] + w  # i → v → u
                row = d[i]
                d[i] = [min(x, a + y, b + z) for x, y, z in zip(row, dv, du)]
        total = 0
        for i in range(n):
            total += sum(d[i][i + 1:])
        out.append(str(total))
    print("\n".join(out))


main()
