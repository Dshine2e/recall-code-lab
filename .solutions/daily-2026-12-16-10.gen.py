import random

random.seed(2026121610)
n, m = 100000, 200000
edges = []
# 긴 사슬로 큰 시각이 쌓이게 하고 나머지는 무작위 항로
for i in range(1, n):
    edges.append((i, i + 1, random.randint(0, 10**9), random.randint(1, 10**9), random.randint(1, 10**9)))
while len(edges) < m:
    u, v = random.randint(1, n), random.randint(1, n)
    if u != v:
        edges.append((u, v, random.randint(0, 10**9), random.randint(1, 10**9), random.randint(1, 10**9)))
random.shuffle(edges)
print(n, m)
print("\n".join(f"{u} {v} {s} {p} {d}" for u, v, s, p, d in edges))
