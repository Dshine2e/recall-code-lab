import random

random.seed(2026121509)
n, k = 14, 14
c = [[0] * n for _ in range(n)]
for i in range(n):
    for j in range(i + 1, n):
        c[i][j] = c[j][i] = random.randint(-1000, 1000)
print(n, k)
for row in c:
    print(" ".join(map(str, row)))
