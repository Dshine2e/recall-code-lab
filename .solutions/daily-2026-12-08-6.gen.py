import random

random.seed(202612086)
n = 200000
print(n, 700000000, 1900000000)
print(" ".join(str(random.randint(1, 10**9)) for _ in range(n)))
