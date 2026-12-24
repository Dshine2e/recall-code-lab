import sys


def main():
    data = sys.stdin.buffer.read().split()
    n, h = int(data[0]), int(data[1])
    f = [0] * (n + 1); c = [0] * (n + 1); d = [0] * (n + 1)
    for i in range(1, n + 1):
        f[i] = int(data[2 + 3 * (i - 1)])
        c[i] = int(data[3 + 3 * (i - 1)])
        d[i] = int(data[4 + 3 * (i - 1)])
    SH = 4096                      # 비용 × SH + 주문 횟수 하나로 비교
    INF = float("inf")
    best = [INF] * (n + 1)         # best[i] = 1~i일 수요를 채우고 i일 밤 재고 0 일 때
    best[0] = 0
    for j in range(1, n + 1):
        if d[j - 1] == 0 and j - 1 >= 1 and best[j - 2] < best[j - 1]:
            best[j - 1] = best[j - 2]
        if f[j] < 0 or best[j - 1] == INF:
            continue
        base = best[j - 1] + (f[j] * SH + 1)
        cj = c[j]
        acc = 0
        for i in range(j, n + 1):
            acc += d[i] * (cj + h * (i - j))
            v = base + acc * SH
            if v < best[i]:
                best[i] = v
    if n >= 1 and d[n] == 0 and best[n - 1] < best[n]:
        best[n] = best[n - 1]
    print(best[n] // SH, best[n] % SH)


main()
