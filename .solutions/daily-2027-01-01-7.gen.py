import random

random.seed(2027010107)
n = 200000
print(n)
out = []
for _ in range(n):
    s = random.randint(0, 10 ** 9 - 1)
    e = min(10 ** 9, s + random.randint(1, 5 * 10 ** 7))
    out.append(f"{s} {e}")
print("\n".join(out))
