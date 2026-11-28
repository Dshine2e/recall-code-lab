import random
random.seed(202611299)
n, m = 150, 10000
rows = []
for i in range(m):
    u, v = random.sample(range(1, n + 1), 2)
    w = random.randint(1, 30) if i % 2 else random.randint(1, 1000000)
    rows.append(f"{u} {v} {w}")
print(n, m)
print("\n".join(rows))
