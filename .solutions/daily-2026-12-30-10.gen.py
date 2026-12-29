import random

random.seed(10302026)
n = 200000
a = [random.randint(-10**9, 10**9) for _ in range(n)]
k = 30 * 10**9
print(n, k)
print(" ".join(map(str, a)))
