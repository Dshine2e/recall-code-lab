import random
random.seed(2026122606)
n, m = 200000, 200000
# 긴 사슬 하나(재귀 깊이 시험) + 무작위 이분 그래프 간선
edges = [(i, i + 1) for i in range(1, 100000)]
while len(edges) < m:
    u = random.randrange(100001, n + 1, 2)
    v = random.randrange(100002, n + 1, 2)
    edges.append((u, v))
random.shuffle(edges)
print(n, m)
print("\n".join(f"{u} {v}" for u, v in edges))
