import random

random.seed(202612095)
n, m, q = 500, 500, 100000
print(n, m, q)
for _ in range(n):
    print("".join(random.choice("BCP") for _ in range(m)))
lines = []
for _ in range(q):
    r1, r2 = sorted(random.randint(1, n) for _ in range(2))
    c1, c2 = sorted(random.randint(1, m) for _ in range(2))
    lines.append(f"{r1} {c1} {r2} {c2}")
lines[0] = f"1 1 {n} {m}"
print("\n".join(lines))
