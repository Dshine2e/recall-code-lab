import random
random.seed(2026121810)
n = q = 200000
pool = [random.randint(1, 10**9) for _ in range(50000)]
a = [random.choice(pool) for _ in range(n)]
lines = [str(n), " ".join(map(str, a)), str(q)]
for _ in range(q):
    l = random.randint(1, n)
    r = random.randint(l, n)
    lines.append(f"{l} {r}")
print("\n".join(lines))
