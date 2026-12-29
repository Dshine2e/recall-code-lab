import random

random.seed(202612295)
n = m = 500
r = 37
t = 3 * 10**12
print(n, m, r, t)
for i in range(n):
    print(" ".join(str(random.randint(0, 10**9) if random.random() < 0.6 else 0) for _ in range(m)))
