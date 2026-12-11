import random

random.seed(1010)
N = M = 200
g = [[random.choice("....................#ABCabc") for _ in range(M)] for _ in range(N)]
g[0][0] = "S"
# 도착점을 벽으로 막아 도달할 수 있는 모든 상태를 다 돌게 하는 가장 무거운 입력
g[N - 1][M - 1] = "E"
g[N - 2][M - 1] = "#"
g[N - 1][M - 2] = "#"
print(N, M)
for row in g:
    print("".join(row))
