import random

random.seed(2026121310)
n = 36
cap = 10**13
items = [(random.randint(10**11, 10**12), random.randint(1, 10**9)) for _ in range(n)]
print(n, cap)
print("\n".join(f"{w} {v}" for w, v in items))
