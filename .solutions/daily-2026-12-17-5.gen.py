import random
random.seed(1217)
n = k = 200000
print(n, k)
print(" ".join(str(random.randint(1, 10**9)) for _ in range(n)))
