import random

random.seed(202612087)
n, m = 200000, 200000
print(n, m)
print(" ".join(str(random.randint(-10**9, 10**9)) for _ in range(n)))
print(" ".join(str(random.randint(-10**9, 10**9)) for _ in range(m)))
