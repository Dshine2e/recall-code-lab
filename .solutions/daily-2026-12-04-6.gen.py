import random

random.seed(6120426)
N = M = 500
A, B = 37, 211
print(N, M, A, B)
for _ in range(N):
    print(" ".join(str(random.randint(-1000, 1000)) for _ in range(M)))
