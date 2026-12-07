import random

random.seed(7120009)
n, m = 200000, 200000
perm = list(range(1, n + 1))
random.shuffle(perm)
t = [random.randint(1, 10**9) for _ in range(n)]
edges = []
# 긴 사슬 하나(깊은 위상 순서)와 무작위 앞→뒤 간선
for i in range(0, n - 1, 2):
    edges.append((perm[i], perm[i + 1]))
while len(edges) < m:
    i = random.randrange(n - 1)
    j = random.randint(i + 1, min(n - 1, i + 1000))
    edges.append((perm[i], perm[j]))
random.shuffle(edges)
print(n, m)
print(" ".join(map(str, t)))
print("\n".join(f"{a} {b}" for a, b in edges))
