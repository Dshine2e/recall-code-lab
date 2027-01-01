import random

random.seed(2027010210)
r = c = 100
k = 30
g = [[random.choice('.' + '*' * 11) for _ in range(c)] for _ in range(r)]
for i in range(r):
    for j in range(c):
        if random.random() < 0.12:
            g[i][j] = '#'
g[0][0] = 'S'
g[r - 1][c - 1] = 'T'
print(r, c, k)
for row in g:
    print(''.join(row))
