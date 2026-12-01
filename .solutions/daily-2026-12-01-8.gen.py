import random
random.seed(2026120108)
n, m, k = 200000, 200000, 1000
edges = set()
# 긴 경로 뼈대 + 무작위 간선, 소방서는 뒤섞인 순서로
perm = list(range(1, n + 1))
random.shuffle(perm)
for i in range(n - 1000):
    a, b = perm[i], perm[i + 1]
    edges.add((min(a, b), max(a, b)))
while len(edges) < m:
    a, b = random.randint(1, n), random.randint(1, n)
    if a != b:
        edges.add((min(a, b), max(a, b)))
edges = list(edges)
random.shuffle(edges)
st = random.sample(range(1, n + 1), k)
out = [f"{n} {m} {k}"]
out += [f"{a} {b}" for a, b in edges]
out.append(" ".join(map(str, st)))
print("\n".join(out))
