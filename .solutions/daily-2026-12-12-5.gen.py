import random

random.seed(12125)
n = 200000
out = [str(n)]
for _ in range(n):
    s = random.randint(0, 10**9 - 1)
    length = random.randint(1, 3 * 10**7) if random.random() < 0.5 else random.randint(1, 1000)
    e = min(10**9, s + length)
    out.append(f"{s} {e}")
print("\n".join(out))
