import random

random.seed(5120612)
R = C = 500
g = [['#' if random.random() < 0.08 else '.' for _ in range(C)] for _ in range(R)]
g[0][0] = 'S'
g[R - 1][C - 2] = 'E'
g[R - 1][C - 1] = '#'
print(R, C)
print("\n".join("".join(row) for row in g))
