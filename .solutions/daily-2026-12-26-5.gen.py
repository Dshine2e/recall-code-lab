# 1000 x 1000 뱀 모양 미로: 경로가 길어지도록 벽 줄에 번갈아 구멍을 뚫는다
R = C = 1000
g = [['.'] * C for _ in range(R)]
for i in range(1, R, 2):
    for j in range(C):
        g[i][j] = '#'
    hole = C - 1 if (i // 2) % 2 == 0 else 0
    g[i][hole] = '.'
    if (i // 2) % 7 == 3:
        g[i][C // 2] = '.'
g[0][0] = 'S'
g[R - 1][C - 1] = 'E'
print(R, C)
print("\n".join("".join(row) for row in g))
