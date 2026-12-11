import random

random.seed(9)
N, M, Q = 150, 5000, 300
edges = []
# 긴 한 줄 길로 연결을 보장하고(거리 합이 커지도록 큰 가중치) 나머지는 무작위
for i in range(1, N):
    edges.append((i, i + 1, 1000000))
while len(edges) < M:
    a, b = random.randint(1, N), random.randint(1, N)
    if a != b:
        edges.append((a, b, random.randint(500000, 1000000)))
print(N, M)
for a, b, w in edges:
    print(a, b, w)
print(Q)
for _ in range(Q):
    a, b = random.randint(1, N), random.randint(1, N)
    while a == b:
        b = random.randint(1, N)
    print(a, b, random.randint(1, 1000000))
