# 최대 크기: 마을 100,000 개, 길 200,000 개. 긴 사슬로 이어 거리 합이 int 를 넘게 하고, 가파른 지름길을 섞는다
import random
random.seed(10272026)
n, m = 100000, 200000
edges = []
for i in range(1, n):
    edges.append((i, i + 1, random.randint(900000000, 1000000000), random.randint(0, 500000000)))
while len(edges) < m:
    u = random.randint(1, n)
    v = random.randint(1, n)
    if u == v:
        continue
    edges.append((u, v, random.randint(1, 1000000000), random.randint(0, 1000000000)))
random.shuffle(edges)
print(n, m)
print('\n'.join('%d %d %d %d' % e for e in edges))
