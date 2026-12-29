import random

random.seed(202612296)
n = 200000
L = 1000000
k = 800
print(n, k, L)
out = []
for _ in range(n):
    s = random.randint(0, L - 1)
    e = random.randint(s + 1, min(L, s + random.randint(1, 15000)))
    out.append(f"{s} {e}")
print("\n".join(out))
