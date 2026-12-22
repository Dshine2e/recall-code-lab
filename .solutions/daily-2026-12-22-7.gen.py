import random

random.seed(202612227)
n = q = 200000
lines = [f"{n} {q}"]
for _ in range(n):
    l = random.randint(0, 1000000000)
    r = min(1000000000, l + random.randint(0, 3000))
    lines.append(f"{l} {r}")
lines += [str(random.randint(0, 1000000000)) for _ in range(q)]
print("\n".join(lines))
