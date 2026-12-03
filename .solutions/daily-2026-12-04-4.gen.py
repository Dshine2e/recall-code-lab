import random

random.seed(4120426)
N = 200000
print(N)
print(" ".join(str(random.randint(1, 10**9)) for _ in range(N)))
edges = []
for v in range(2, N + 1):
    # 앞쪽은 긴 사슬, 뒤쪽은 무작위 부모로 깊이가 큰 트리
    u = v - 1 if v <= N // 2 else random.randint(1, v - 1)
    edges.append((u, v) if random.random() < 0.5 else (v, u))
random.shuffle(edges)
print("\n".join(f"{a} {b}" for a, b in edges))
