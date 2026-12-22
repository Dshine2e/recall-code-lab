import random

random.seed(2026122210)
r = c = 100
cap = 50
g = [["." if random.random() < 0.05 else "~" for _ in range(c)] for _ in range(r)]
g[0][0] = "S"
# 도착점을 벽으로 둘러싸 갈 수 있는 상태를 모두 돌게 만든다
g[98][98] = "E"
for di, dj in ((-1, 0), (1, 0), (0, -1), (0, 1)):
    g[98 + di][98 + dj] = "#"
print(r, c, cap)
print("\n".join("".join(row) for row in g))
