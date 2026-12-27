import random

random.seed(2026122810)
n = 200000
m = 200000
edges = []
for v in range(2, n + 1):
    edges.append((random.randint(1, v - 1), v))
while len(edges) < m:
    u, v = random.randint(1, n), random.randint(1, n)
    if u != v:
        edges.append((u, v))
random.shuffle(edges)
perm = list(range(1, n + 1))
random.shuffle(perm)
print(n, m)
print("\n".join(f"{perm[u - 1]} {perm[v - 1]} {random.choice([10**9, random.randint(1, 10**9), random.randint(1, 5)])} {random.randint(0, 1)}" for u, v in edges))
