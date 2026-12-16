import random

random.seed(2026121605)
r = c = 500
g = [["#" if random.random() < 0.3 else "." for _ in range(c)] for _ in range(r)]
cells = random.sample([(y, x) for y in range(r) for x in range(c) if (y, x) not in ((0, 0), (r - 1, c - 1))], 52)
for i in range(26):
    for y, x in cells[2 * i: 2 * i + 2]:
        g[y][x] = chr(97 + i)
g[0][0] = "S"
g[r - 1][c - 1] = "E"
print(r, c)
print("\n".join("".join(row) for row in g))
