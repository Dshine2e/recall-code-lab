import random
random.seed(2026113006)
n, m = 200000, 200000
cost = [random.randint(1, 10**9) for _ in range(n)]
# 긴 사슬 하나(깊은 탐색)와 작은 무리 여러 개, 중복 간선과 자기 자신 간선 섞기
edges = []
for v in range(1, 100000):
    edges.append((v, v + 1))
while len(edges) < m:
    a = random.randint(100001, n)
    b = a if random.random() < 0.01 else random.randint(max(100001, a - 3), min(n, a + 3))
    edges.append((a, b))
random.shuffle(edges)
out = [f"{n} {m}", " ".join(map(str, cost))]
out += [f"{a} {b}" for a, b in edges]
print("\n".join(out))
