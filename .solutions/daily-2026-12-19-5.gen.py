import random
random.seed(2026121905)
h = w = 500
print(h, w)
for i in range(h):
    print(" ".join(str(random.randint(0, 10000)) for _ in range(w)))
q = 100000
print(q)
lines = []
for _ in range(q):
    r = random.randint(1, 30)
    c = random.randint(1, 30)
    s = random.choice([random.randint(0, 10**10), random.randint(0, 10**9), random.randint(0, 2 * 10**8), 10**10])
    lines.append(f"{r} {c} {s}")
print("\n".join(lines))
