import random
random.seed(202612257)
N = 200000
K = 123457
a = [random.randint(-1000000000, 1000000000) for _ in range(N)]
print(N, K, 0)
print(" ".join(map(str, a)))
