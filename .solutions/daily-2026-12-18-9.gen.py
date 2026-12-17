import random
random.seed(202612189)
n, m = 200000, 200000
edges = []
# 앞쪽 절반: 번호가 커지는 쪽으로만 가는 긴 사슬(승패가 정해짐)
for v in range(1, 100000):
    edges.append((v, v + 1))
# 맨 뒤 1000칸: 빠져나갈 곳이 없는 고리 블록(비김이 생김)
blk = 199001
for v in range(blk, n):
    edges.append((v, v + 1))
edges.append((n, blk))
# 나머지: 고리가 섞인 무작위 간선, 고리 블록에서는 블록 안으로만
while len(edges) < m:
    u = random.randint(1, n)
    v = random.randint(1, n)
    if u == v:
        continue
    if u >= blk and v < blk:
        continue
    if u > 100000 or v > u:
        edges.append((u, v))
random.shuffle(edges)
print(n, m)
print("\n".join(f"{u} {v}" for u, v in edges))
