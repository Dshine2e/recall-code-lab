import random

random.seed(10120612)
n = m = 200000
k = 3
edges = []
# 마을 v 를 앞쪽 마을과 잇는 도로: 네 번에 한 번은 이미 놓인 도로, 나머지는 큰 비용 후보
for v in range(2, n + 1):
    if v % 4 == 0:
        edges.append((v - 1, v, 0))
    else:
        u = random.randint(max(1, v - 50), v - 1)
        edges.append((u, v, random.randint(900000000, 1000000000)))
while len(edges) < m:
    u = random.randint(1, n)
    v = random.randint(1, n)
    if u != v:
        edges.append((u, v, random.randint(1, 1000000000)))
random.shuffle(edges)
print(n, m, k)
print("\n".join(f"{u} {v} {c}" for u, v, c in edges))
