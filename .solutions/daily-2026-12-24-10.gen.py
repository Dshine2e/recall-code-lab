import random
random.seed(1010)
N = 36
M = 999999937
print(N, M)
print(' '.join(str(random.randint(1, 10**9)) for _ in range(N)))
