import random

random.seed(2026123110)
n, L = 100000, 1000000000
ps = [random.randint(0, L) for _ in range(n)]
print(n, L, 12345)
print(" ".join(map(str, ps)))
