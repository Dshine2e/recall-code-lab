import random
random.seed(202612188)
n, m = 200000, 200000
# 이분 그래프: 홀수 번호와 짝수 번호 사이에만 간선, 작은 무리를 많이 만든다
edges = []
for i in range(1, 60001, 2):
    edges.append((i, i + 1))
while len(edges) < m:
    u = random.randrange(1, n + 1, 2)
    v = random.randrange(2, n + 1, 2)
    if random.random() < 0.5:
        u, v = v, u
    edges.append((u, v))
print(n, m)
print("\n".join(f"{u} {v}" for u, v in edges))
