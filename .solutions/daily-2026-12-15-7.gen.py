import random

random.seed(2026121507)
n = 200000
k = 3000
s = "".join("X" if random.random() < 0.1 else "O" for _ in range(n))
print(n, k)
print(s)
