import random

random.seed(8120612)
n = 200000
ps = []
for i in range(n):
    if i % 2 == 0:
        ps.append(1)
    else:
        ps.append(1000000000 - random.randint(0, 3))
print(n, 0)
print(" ".join(map(str, ps)))
