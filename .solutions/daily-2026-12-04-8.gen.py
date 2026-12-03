import random

random.seed(8120426)
N = 200000
L = 1234
print(N, L)
print(" ".join(str(random.randint(-10**9, 10**9) + (5 * 10**8 if 60000 <= i < 150000 else 0)) for i in range(N)))
