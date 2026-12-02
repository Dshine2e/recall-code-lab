import random

random.seed(8202612)
N = Q = 200000
a = []
cur = -10**9
for _ in range(N):
    cur = max(-10**9, min(10**9, cur + random.randint(-9000, 11000)))
    a.append(cur)
qs = [random.randint(-10**9, 10**9) for _ in range(Q)]
print(N, Q)
print(" ".join(map(str, a)))
print("\n".join(map(str, qs)))
