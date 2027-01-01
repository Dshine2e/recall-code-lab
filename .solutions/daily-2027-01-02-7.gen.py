import random

random.seed(2027010207)
n = 200000
q = 200000
print(n, q)
print(' '.join(str(random.randint(1, 10 ** 9)) for _ in range(n)))
bs = []
for i in range(q):
    if i % 4 == 0:
        bs.append(random.randint(0, 10 ** 14))
    elif i % 4 == 1:
        bs.append(random.randint(0, 10 ** 9))
    else:
        bs.append(random.randint(0, 2 * 10 ** 14))
print('\n'.join(map(str, bs)))
