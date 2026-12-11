import random

random.seed(1211)
N = M = 500
g = [["."] * M for _ in range(N)]
# 네 줄마다 한쪽 끝만 뚫린 가로벽을 놓아 길을 길게 만들고, 벽 사이 가운데 줄에만 드문드문 시설(길이 끊기지 않게)
for r in range(3, N, 4):
    gap = M - 1 if (r // 4) % 2 == 0 else 0
    for c in range(M):
        if c != gap:
            g[r][c] = "#"
for r in range(1, N, 4):
    for c in range(1, M - 1):
        if random.random() < 0.1:
            g[r][c] = "#"
g[0][0] = "A"
g[N - 1][M - 1] = "B"
print(N, M)
for row in g:
    print("".join(row))
