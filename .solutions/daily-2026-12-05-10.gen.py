import random

random.seed(10120526)
N = 100000
M = 200000
edges = []
# 앞쪽: 층마다 두 갈래인 사다리 → 같은 길이 경로가 2^k 개라 나머지 연산이 필요
layers = 40000
for i in range(1, layers):
    w = random.randint(1, 3)
    edges.append((i, i + 1, w))
    edges.append((i, i + 1, w))
# 뒤쪽: 무작위 간선과 경로 보장용 사슬
for v in range(layers, N):
    edges.append((v, v + 1, random.randint(1, 1000000000)))
while len(edges) < M:
    a = random.randint(1, N)
    b = random.randint(1, N)
    if a != b:
        edges.append((a, b, random.randint(1, 1000000000)))
random.shuffle(edges)
print(N, M)
print("\n".join(f"{a} {b} {w}" if random.random() < 0.5 else f"{b} {a} {w}" for a, b, w in edges))
