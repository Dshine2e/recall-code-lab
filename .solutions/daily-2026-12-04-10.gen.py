import random

random.seed(10120426)
N, W, V = 100, 100, 100
print(N, W, V)
for _ in range(N):
    print(random.randint(1, 30), random.randint(1, 30), random.randint(1, 10**9))
