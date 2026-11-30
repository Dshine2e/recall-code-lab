import random
random.seed(2026113008)
r = c = 1000
rows = []
for i in range(r):
    rows.append("".join('#' if random.random() < 0.002 else '.' for _ in range(c)))
print(r, c)
print("\n".join(rows))
