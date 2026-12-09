import random

random.seed(202612098)
n, q = 200000, 200000
print(n, q)
perm = list(range(2, n + 1))
random.shuffle(perm)
order = [1] + perm
edges = []
# 앞쪽 절반은 긴 사슬(깊은 트리), 나머지는 무작위 부모
for i in range(1, n):
    if i < n // 2:
        p = order[i - 1]
    else:
        p = order[random.randint(0, i - 1)]
    edges.append((p, order[i]) if random.random() < 0.5 else (order[i], p))
random.shuffle(edges)
print("\n".join(f"{a} {b}" for a, b in edges))
lines = []
for _ in range(q):
    u = random.randint(1, n)
    v = random.randint(1, n)
    while v == u:
        v = random.randint(1, n)
    lines.append(f"{u} {v}")
print("\n".join(lines))
