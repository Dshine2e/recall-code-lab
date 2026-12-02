import random

random.seed(7202612)
N = 200000
h = [random.randint(1, 10**9) for _ in range(N)]
print(N)
print(" ".join(map(str, h)))
