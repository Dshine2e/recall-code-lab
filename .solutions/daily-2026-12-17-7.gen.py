import random
random.seed(7177)
n = q = 200000
print(n, q)
lines = []
for _ in range(n):
    s = random.randint(0, 10**9 - 1)
    e = random.randint(s + 1, min(10**9, s + random.choice([10, 10**5, 10**8])))
    lines.append(f"{s} {e}")
print("\n".join(lines))
print(" ".join(str(random.randint(0, 10**9)) for _ in range(q)))
