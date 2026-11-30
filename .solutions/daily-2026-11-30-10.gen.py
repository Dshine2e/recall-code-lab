import random
random.seed(20261130010)
n, q = 100000, 100000
perm = list(range(1, n + 1))
random.shuffle(perm)
edges = []
for i in range(1, n):
    # 앞 절반은 긴 사슬, 뒤 절반은 아무 앞 정점에 매단다
    par = i - 1 if i < n // 2 else random.randint(0, i - 1)
    edges.append((perm[par], perm[i], random.randint(1, 10**9)))
random.shuffle(edges)
lines = [str(n)] + [f"{a} {b} {w}" for a, b, w in edges] + [str(q)]
for _ in range(q):
    u, v = random.sample(range(1, n + 1), 2)
    lines.append(f"{u} {v}")
print("\n".join(lines))
