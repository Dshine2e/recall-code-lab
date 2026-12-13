import random

random.seed(202612138)
n = m = 200000
# 폭이 좁은 층을 이어 붙여 최단 경로가 길고 여러 갈래가 생기게 한다
edges = set()
layers = []
v = 1
while v <= n:
    w = random.choice([1, 1, 2, 3])
    layer = list(range(v, min(n, v + w - 1) + 1))
    layers.append(layer)
    v += w
for a, b in zip(layers, layers[1:]):
    for x in b:
        edges.add((random.choice(a), x))
    for x in a:
        edges.add((x, random.choice(b)))
while len(edges) < m:
    x = random.randint(1, n)
    y = random.randint(1, n)
    if x != y and (x, y) not in edges and (y, x) not in edges:
        edges.add((x, y))
edges = list(edges)[:m]
random.shuffle(edges)
s, t = layers[0][0], layers[-1][0]
print(n, len(edges), s, t)
print("\n".join(f"{x} {y}" for x, y in edges))
