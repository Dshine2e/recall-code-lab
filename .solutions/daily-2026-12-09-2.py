import sys

def main():
    data = sys.stdin.read().split()
    n, k = int(data[0]), int(data[1])
    vals = list(map(int, data[2:2 + n * n]))
    calls = list(map(int, data[2 + n * n:2 + 2 * n * n]))
    pos = {}
    for i in range(n):
        for j in range(n):
            pos[vals[i * n + j]] = (i, j)
    marked = [[False] * n for _ in range(n)]
    for t, x in enumerate(calls, 1):
        r, c = pos[x]
        marked[r][c] = True
        lines = 0
        for i in range(n):
            if all(marked[i][j] for j in range(n)):
                lines += 1
        for j in range(n):
            if all(marked[i][j] for i in range(n)):
                lines += 1
        if all(marked[i][i] for i in range(n)):
            lines += 1
        if all(marked[i][n - 1 - i] for i in range(n)):
            lines += 1
        if lines >= k:
            print(t)
            print(lines)
            return

main()
