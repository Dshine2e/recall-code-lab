import sys


def main():
    data = sys.stdin.read().split()
    n = int(data[0])
    s = data[1]
    # dp[i][j]: i..j 칸을 목표대로 만드는 최소 칠 횟수 (i > j 이면 0)
    dp = [[0] * (n + 1) for _ in range(n + 1)]
    for i in range(n - 1, -1, -1):
        row = dp[i]
        row[i] = 1
        for j in range(i + 1, n):
            best = row[j - 1] + 1
            cj = s[j]
            # j 칸을 앞쪽의 같은 색 k 칸을 칠할 때 함께 칠한다
            for k in range(i, j):
                if s[k] == cj:
                    v = row[k] + dp[k + 1][j - 1]
                    if v < best:
                        best = v
            row[j] = best
    print(dp[0][n - 1])


main()
