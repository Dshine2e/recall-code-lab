import random
random.seed(2026122510)
N = 2000
H = 1
lines = [f"{N} {H}"]
for i in range(N):
    if i > 0 and random.random() < 0.1:
        f = -1
    else:
        f = random.randint(500000, 1000000000)
    c = random.randint(1, 1000)
    d = random.choice([0, random.randint(0, 1000), 1000])
    lines.append(f"{f} {c} {d}")
print("\n".join(lines))
