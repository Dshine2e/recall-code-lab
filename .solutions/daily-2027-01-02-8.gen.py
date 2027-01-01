import random

random.seed(2027010208)
# layered graph: many shortest paths (count exceeds MOD), plus an isolated part
n = 200000
layers = 200
width = 450
edges = set()
def vid(l, i):
    return 2 + l * width + i
nodes_used = 2 + layers * width  # vertices 1..(nodes_used-1)
for i in range(width):
    edges.add((1, vid(0, i)))
for l in range(layers - 1):
    for i in range(width):
        edges.add((vid(l, i), vid(l + 1, i)))
        edges.add((vid(l, i), vid(l + 1, (i + 1) % width)))
target = nodes_used
for i in range(width):
    edges.add((vid(layers - 1, i), target))
while len(edges) < 200000:
    u = random.randint(target + 1, n)
    v = random.randint(target + 1, n)
    if u != v:
        edges.add((min(u, v), max(u, v)))
edges = list(edges)
random.shuffle(edges)
print(n, len(edges), 1, target)
print('\n'.join(f"{u} {v}" if random.random() < 0.5 else f"{v} {u}" for u, v in edges))
