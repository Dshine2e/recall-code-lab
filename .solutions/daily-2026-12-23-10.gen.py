# N = Q = 100,000. 긴 줄기에 짧은 가지가 붙은 깊은 트리로 만들어 조상 표를 끝까지 쓰게 하고, 간선 가중치는 최댓값 근처로
import random

random.seed(2026122310)
N = Q = 100000
perm = list(range(2, N + 1))
random.shuffle(perm)
nodes = [1] + perm
edges = []
for i in range(1, N):
    if i < N // 2:
        parent = nodes[i - 1]
    else:
        parent = nodes[random.randint(max(0, i - 50), i - 1)]
    edges.append((parent, nodes[i], random.randint(999000, 1000000)))
random.shuffle(edges)
lines = [str(N)]
lines += [f"{u} {v} {w}" if random.random() < 0.5 else f"{v} {u} {w}" for u, v, w in edges]
lines.append(str(Q))
for _ in range(Q):
    lines.append(" ".join(str(random.randint(1, N)) for _ in range(3)))
print("\n".join(lines))
