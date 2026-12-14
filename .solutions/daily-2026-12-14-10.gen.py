import random

random.seed(2026121410)
n = 200000
k = 1000
print(n, k)
print(" ".join(str(random.randint(-10**9, 10**9)) for _ in range(n)))
