import random

random.seed(202612288)
n = 200000
m = 200000
k = 50
edges = []
for v in range(2, n + 1):
    if len(edges) < m - 20000:
        edges.append((random.randint(max(1, v - 50), v - 1), v))
while len(edges) < m:
    u = random.randint(1, n)
    v = random.randint(1, n)
    if u != v:
        edges.append((u, v))
random.shuffle(edges)
sh = random.sample(range(1, n + 1), k)
print(n, m, k)
print("\n".join(f"{u} {v}" for u, v in edges))
print(" ".join(map(str, sh)))
