import sys

data = sys.stdin.buffer.read().split()
n, m, K = int(data[0]), int(data[1]), int(data[2])
g = [list(map(int, data[3 + i * m:3 + (i + 1) * m])) for i in range(n)]
NEG = float("-inf")
# dp[k][i][j]: (i, j) 에 도착했고 건너뛰기를 정확히 k 번 썼을 때 최대 합
dp = [[[NEG] * m for _ in range(n)] for _ in range(K + 1)]
dp[0][0][0] = g[0][0]
for i in range(n):
    for j in range(m):
        gij = g[i][j]
        for k in range(K + 1):
            best = dp[k][i][j]
            cur = dp[k]
            if i > 0 and cur[i - 1][j] > best:
                best = cur[i - 1][j]
            if j > 0 and cur[i][j - 1] > best:
                best = cur[i][j - 1]
            if k > 0:
                prv = dp[k - 1]
                if i > 1 and prv[i - 2][j] > best:
                    best = prv[i - 2][j]
                if j > 1 and prv[i][j - 2] > best:
                    best = prv[i][j - 2]
            if (i, j) != (0, 0) and best != NEG:
                cur[i][j] = best + gij
print(max(dp[k][n - 1][m - 1] for k in range(K + 1)))
