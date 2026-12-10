import random
random.seed(101210)
n = m = 500
k = 500
rows = []
for i in range(n):
    rows.append(''.join('#' if random.random() < 0.03 else '.' for _ in range(m)))
rows[0] = '.' + rows[0][1:]
rows[-1] = rows[-1][:-1] + '.'
print(n, m, k)
print('\n'.join(rows))
