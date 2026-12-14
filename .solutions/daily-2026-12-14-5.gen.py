import random

random.seed(2026121405)
n = m = 500
q = 200000
out = [f"{n} {m}"]
for i in range(n):
    out.append(" ".join(str(random.randint(0, 10**9)) for _ in range(m)))
out.append(str(q))
for _ in range(q):
    r1 = random.randint(1, n)
    r2 = random.randint(r1, n)
    c1 = random.randint(1, m)
    c2 = random.randint(1, m)
    out.append(f"{r1} {r2} {c1} {c2}")
print("\n".join(out))
