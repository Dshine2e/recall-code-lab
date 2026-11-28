import random
random.seed(2026112910)
R, C, P = 100, 100, 10
g = [[random.choice("0123456789") if random.random() < 0.7 else "." for _ in range(C)] for _ in range(R)]
# serpentine walls make the path long
for i in range(2, R, 4):
    for j in range(C):
        g[i][j] = "#"
    g[i][C - 1 if (i // 4) % 2 == 0 else 0] = "."
g[0][0] = "S"
g[R - 1][C - 1] = "E"
print(R, C, P)
print("\n".join("".join(row) for row in g))
