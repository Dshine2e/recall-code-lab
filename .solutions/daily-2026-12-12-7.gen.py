import random

random.seed(12127)
n = 200000
limit = 3 * 10**12
out = [f"{n} {limit}"]
for _ in range(n):
    s = random.randint(0, 10**9 - 1)
    e = min(10**9, s + random.randint(1, 2 * 10**8))
    out.append(f"{s} {e} {random.randint(1, 10**9)}")
print("\n".join(out))
