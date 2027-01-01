import random

random.seed(2027010209)
n = 200
edges = []
for u in range(1, n + 1):
    for v in range(1, n + 1):
        if u != v and random.random() < 0.7:
            edges.append((u, v, random.choice([random.randint(1, 10), random.randint(999000, 1000000)])))
while len(edges) < 40000:
    u = random.randint(1, n)
    v = random.randint(1, n)
    if u != v:
        edges.append((u, v, random.randint(1, 1000000)))
random.shuffle(edges)
print(n, len(edges))
print('\n'.join(f"{u} {v} {w}" for u, v, w in edges))
