import random

random.seed(20261202)
N, M = 200000, 200000
LAYERS, WIDTH = 1000, 200
# 1번 역은 첫 층, N번 역은 마지막 층에 두고 이웃한 층끼리만 잇는다
order = list(range(2, N))
random.shuffle(order)
order = [1] + order + [N]
layer = [order[i * WIDTH:(i + 1) * WIDTH] for i in range(LAYERS)]
edges = []
for i in range(LAYERS - 1):
    a, b = layer[i], layer[i + 1]
    for j in range(WIDTH):
        edges.append((a[j], b[j]))
while len(edges) < M:
    i = random.randrange(LAYERS - 1)
    edges.append((random.choice(layer[i]), random.choice(layer[i + 1])))
random.shuffle(edges)
out = [f"{N} {M}"]
out += [f"{a} {b}" if random.random() < 0.5 else f"{b} {a}" for a, b in edges]
print("\n".join(out))
