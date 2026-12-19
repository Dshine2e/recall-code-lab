import random

random.seed(20261208)
n = 200000
pool = [random.randint(-1000000000, 1000000000) for _ in range(120000)]
a = [random.choice(pool) for _ in range(n)]
print(n)
print(" ".join(map(str, a)))
