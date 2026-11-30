import random
random.seed(2026113005)
r, c = 500, 500
# 뱀처럼 꺾인 긴 통로: 짝수 행은 모두 열려 있고, 홀수 행은 한쪽 끝만 열린다
g = [['.'] * c for _ in range(r)]
for i in range(1, r, 2):
    for j in range(c):
        g[i][j] = '#'
    g[i][c - 1 if (i // 2) % 2 == 0 else 0] = '.'
# 체크포인트를 양 끝에 번갈아 두어 매번 거의 전체를 훑게 한다
g[0][0] = 'S'
g[r - 1][c - 1 if ((r - 1) // 2) % 2 == 1 else 0] = '1'
g[0][c - 1] = '2'
g[r - 1][0 if ((r - 1) // 2) % 2 == 1 else c - 1] = '3'
g[0][1] = '4'
g[r - 2 + 1][c // 2] = '5'
print(r, c)
print("\n".join("".join(row) for row in g))
