import random
random.seed(2026121906)
h = w = 500
m = 200000
k = 50000
print(h, w, m, k)
lines = []
for _ in range(m):
    r1 = random.randint(1, h); r2 = random.randint(r1, h)
    c1 = random.randint(1, w); c2 = random.randint(c1, w)
    lines.append(f"{r1} {c1} {r2} {c2} {random.randint(1, 1000)}")
print("\n".join(lines))
