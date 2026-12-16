import random

random.seed(2026121606)
r = c = 500
rows = []
for y in range(r):
    rows.append("".join("#" if random.random() < 0.55 else "." for _ in range(c)))
print(r, c)
print("\n".join(rows))
