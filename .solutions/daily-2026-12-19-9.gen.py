import random
random.seed(2026121909)
n = 200000
# 1~100000 은 한 줄 사슬, 나머지는 1번에 매달린 별 모양. 무게는 모두 0 이라
# 모든 경로가 최대가 되어 경로 수가 N(N+1)/2 로 가장 커진다.
edges = []
for v in range(2, 100001):
    edges.append((v - 1, v))
for v in range(100001, n + 1):
    edges.append((1, v))
random.shuffle(edges)
edges = [(u, v) if random.random() < 0.5 else (v, u) for u, v in edges]
print(n)
print(" ".join("0" for _ in range(n)))
print("\n".join(f"{u} {v}" for u, v in edges))
