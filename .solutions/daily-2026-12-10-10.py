import sys

MOD = 1_000_000_007


def main():
    data = sys.stdin.read().split()
    n, m, k = int(data[0]), int(data[1]), int(data[2])
    g = data[3:3 + n]
    if n == 1 and m == 1:
        print(1)
        return
    # down[i][j]: (i, j) 에 아래로 내려와 도착한 경로 수, right[i][j]: 오른쪽으로 와서 도착한 경로 수
    # 출발 칸은 두 방향 모두의 '출발점'이 되도록 1로 둔다.
    down = [[0] * m for _ in range(n)]
    right = [[0] * m for _ in range(n)]
    down[0][0] = right[0][0] = 1
    # colpre[j][i]: 열 j 에서 right[0..i-1][j] 의 합, colblock[j]: 열 j 에서 마지막으로 본 벽의 행
    colpre = [[0] * (n + 1) for _ in range(m)]
    colblock = [-1] * m
    for i in range(n):
        row = g[i]
        rowpre = [0] * (m + 1)
        rowblock = -1
        di, ri = down[i], right[i]
        for j in range(m):
            if row[j] == '#':
                rowblock = j
                colblock[j] = i
                rowpre[j + 1] = rowpre[j]
                colpre[j][i + 1] = colpre[j][i]
                continue
            if i or j:
                lo = max(j - k, rowblock + 1)  # 같은 줄에서 출발할 수 있는 가장 왼쪽 칸
                ri[j] = (rowpre[j] - rowpre[lo]) % MOD if lo < j else 0
                lo = max(i - k, colblock[j] + 1)
                cp = colpre[j]
                di[j] = (cp[i] - cp[lo]) % MOD if lo < i else 0
            rowpre[j + 1] = (rowpre[j] + di[j]) % MOD
            colpre[j][i + 1] = (colpre[j][i] + ri[j]) % MOD
    print((down[n - 1][m - 1] + right[n - 1][m - 1]) % MOD)


main()
