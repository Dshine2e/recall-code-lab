import sys

data = sys.stdin.read().split()
r, c = int(data[0]), int(data[1])
h = [[int(data[2 + i * c + j]) for j in range(c)] for i in range(r)]

peaks = []
for i in range(r):
    for j in range(c):
        ok = True
        for di, dj in ((-1, 0), (1, 0), (0, -1), (0, 1)):
            ni, nj = i + di, j + dj
            if 0 <= ni < r and 0 <= nj < c and h[ni][nj] >= h[i][j]:
                ok = False
        if ok:
            peaks.append((i + 1, j + 1, h[i][j]))

print(len(peaks))
for p in peaks:
    print(*p)
