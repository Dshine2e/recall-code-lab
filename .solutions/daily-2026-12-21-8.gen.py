import random

random.seed(8)
n = 200000
a = [random.randint(500000000, 1000000000) for _ in range(n)]
for i in range(0, n, 1000):
    a[i] = -1000000000
print(n)
print(" ".join(map(str, a)))
