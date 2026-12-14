import random

random.seed(2026121406)
n = m = 200000
print(n, m)
print("".join(random.choice("01") for _ in range(n)))
out = []
for _ in range(m):
    l = random.randint(1, n)
    r = random.randint(l, min(n, l + random.choice([0, 5, 100, 5000, n])))
    out.append(f"{l} {r}")
print("\n".join(out))
