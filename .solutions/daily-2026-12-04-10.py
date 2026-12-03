import sys


def main():
    data = sys.stdin.buffer.read().split()
    n, W, V = int(data[0]), int(data[1]), int(data[2])
    dp = [[0] * (V + 1) for _ in range(W + 1)]
    p = 3
    for _ in range(n):
        w, v, c = int(data[p]), int(data[p + 1]), int(data[p + 2])
        p += 3
        if w > W or v > V:
            continue
        for a in range(W, w - 1, -1):
            row = dp[a]
            src = dp[a - w]
            for b in range(V, v - 1, -1):
                t = src[b - v] + c
                if t > row[b]:
                    row[b] = t
    print(dp[W][V])


main()
