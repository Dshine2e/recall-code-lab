import random

random.seed(2027010204)
n = 200000
print(n)
vals = []
for i in range(n):
    if i % 3 == 0:
        vals.append(random.randint(1, 10 ** 9))
    else:
        vals.append(random.randint(1, 60000))
print(' '.join(map(str, vals)))
