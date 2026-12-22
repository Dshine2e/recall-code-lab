import random

random.seed(202612229)
n = 200
edges = [(u, v, random.randint(1, 1000000)) for u in range(1, n + 1) for v in range(1, n + 1)]
random.shuffle(edges)
m = len(edges)
print(n, m)
print("\n".join(f"{u} {v} {w}" for u, v, w in edges))
