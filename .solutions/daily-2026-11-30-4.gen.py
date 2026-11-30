import random
random.seed(2026113004)
r, c, q = 1000, 1000, 200000
lines = [f"{r} {c} {q}"]
for _ in range(q):
    if random.random() < 0.5:
        lines.append(f"1 {random.randint(1, r * c)}")
    else:
        lines.append(f"2 {random.randint(1, r)} {random.randint(1, c)}")
print("\n".join(lines))
