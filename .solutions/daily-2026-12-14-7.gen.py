import random

random.seed(2026121407)
n = 200000
m = 7
print(n, m)
print(" ".join(str(random.choice([7, 14, 10**9 - 6, random.randint(1, 10**9)])) for _ in range(n)))
